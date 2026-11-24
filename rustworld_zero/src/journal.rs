//! Append-only, hash-linked local journal. Fail closed on torn writes or edits.
//! SHA-256 proves accidental corruption/tampering relative to the trusted
//! head, but a malicious writer can recompute the whole chain. NOT a signature.
use crate::hash::{hash,hex,unhex};
use crate::world::World;
use std::fs::{self,File,OpenOptions};
use std::io::{Read,Write,Seek,SeekFrom};
use std::path::{Path,PathBuf};
use std::time::{SystemTime,UNIX_EPOCH};
use std::os::fd::AsRawFd;
unsafe extern "C" {fn flock(fd:i32,operation:i32)->i32;}
const MAX_EVENTS:u64=100_000;
const MAX_BYTES:u64=24_000_000;
const ZERO:&str="0000000000000000000000000000000000000000000000000000000000000000";
#[derive(Debug)]
pub struct Journal{
    home:PathBuf,pub world:World,pub head:String,pub count:u64,
    /// Verified byte position: append/refresh never trusts unverified tails.
    offset:u64,
    /// Stable recipient for this lineage branch. Root = genesis hash;
    /// after F, equals that fork event's full previous-history-bound hash.
    recipient:String,
}
pub struct SingleWriter{_lock:File}
pub struct SingleReader{_lock:File}
/// Shared kernel lease: a read-only observatory or audit cannot snapshot
/// partially appended Core bytes. Writer uses LOCK_EX, reader LOCK_SH.
pub fn reader(home:&Path)->Result<SingleReader,String>{
    if !home.join("events.rw0").exists(){return Err("world journal absent".into())}
    let file=OpenOptions::new().read(true).write(true).create(true)
        .open(home.join(".writer.lock")).map_err(|e|e.to_string())?;
    let rc=unsafe{flock(file.as_raw_fd(),1)};
    if rc!=0{return Err("could not acquire shared journal read lease".into())}
    Ok(SingleReader{_lock:file})
}
pub fn writer(home:&Path)->Result<SingleWriter,String>{
    fs::create_dir_all(home).map_err(|e|e.to_string())?;
    let path=home.join(".writer.lock");
    let f=OpenOptions::new().write(true).create(true).open(&path)
      .map_err(|e|e.to_string())?;
    // Both Linux and macOS: LOCK_EX (2) | LOCK_NB (4). Kernel releases
    // automatically on process exit, including crashes; no stale lock file.
    let rc=unsafe{flock(f.as_raw_fd(),2|4)};
    if rc!=0{return Err("another writer owns this world; fail closed".into())}
    Ok(SingleWriter{_lock:f})
}
fn digest(seq:u64,previous:&str,payload:&str)->String{
    hex(&hash(format!("RustWorldZero:v1:{seq}:{previous}:{payload}").as_bytes()))
}
impl Journal{
    pub fn new(home:&Path,genesis:&str)->Result<Self,String>{
        if home.join("events.rw0").exists(){return Err("journal already exists".into())}
        fs::create_dir_all(home).map_err(|e|e.to_string())?;
        let mut j=Self{home:home.to_owned(),world:World::empty(),head:ZERO.to_string(),count:0,offset:0,recipient:ZERO.to_string()};
        // Atomically create an empty new file; never truncate existing data.
        OpenOptions::new().write(true).create_new(true).open(home.join("events.rw0"))
          .map_err(|e|e.to_string())?.sync_all().map_err(|e|e.to_string())?;
        j.append(genesis)?;
        Ok(j)
    }
    /// Validate a complete continuation in a temporary state BEFORE committing
    /// anything to the live process. The bytes are already durable on disk.
    fn ingest_suffix(&mut self,bytes:&[u8])->Result<(),String>{
        if bytes.is_empty(){return Ok(())}
        if !bytes.ends_with(b"\n"){return Err("torn journal tail; manual repair required".into())}
        let data=std::str::from_utf8(bytes).map_err(|e|e.to_string())?;
        let mut world=self.world.clone();
        let mut head=self.head.clone();
        let mut count=self.count;
        let mut recipient=self.recipient.clone();
        for line in data.lines(){
            count+=1;
            if count>MAX_EVENTS{return Err("event count limit".into())}
            let v:Vec<&str>=line.split('\t').collect();
            if v.len()!=4{return Err(format!("malformed journal line {count}"))}
            let seq=v[0].parse::<u64>().map_err(|_|"noninteger sequence")?;
            if seq!=count||v[1]!=head||v[3].len()!=64||
                !v[3].bytes().all(|b|b.is_ascii_hexdigit()){
                return Err(format!("integrity/sequence failure at {count}"))
            }
            let calculated=digest(seq,v[1],v[2]);
            if calculated!=v[3]{return Err(format!("hash failure at {count}"))}
            let body=String::from_utf8(unhex(v[2])?).map_err(|e|e.to_string())?;
            world.apply(&body).map_err(|e|format!("invalid event {count}: {e}"))?;
            if seq==1 || body.starts_with("F;"){recipient=calculated.clone();}
            head=v[3].to_string();
        }
        if world.event_index!=count || self.offset+bytes.len() as u64>MAX_BYTES {
            return Err("world counter/size mismatch".into())
        }
        self.world=world;self.head=head;self.count=count;
        self.recipient=recipient;
        self.offset+=bytes.len() as u64;
        Ok(())
    }
    pub fn open(home:&Path)->Result<Self,String>{
        let path=home.join("events.rw0");
        let metadata=fs::metadata(&path).map_err(|e|format!("world absent: {e}"))?;
        if metadata.len()>MAX_BYTES{return Err("journal size bound exceeded".into())}
        let mut file=File::open(&path).map_err(|e|e.to_string())?;
        let mut data=Vec::new();file.read_to_end(&mut data).map_err(|e|e.to_string())?;
        if data.is_empty(){return Err("empty world journal".into())}
        let mut j=Self{home:home.to_owned(),world:World::empty(),
                       head:ZERO.to_string(),count:0,offset:0,recipient:ZERO.to_string()};
        j.ingest_suffix(&data)?;
        if j.world.nodes.is_empty() || j.count==0{return Err("missing valid genesis".into())}
        Ok(j)
    }
    /// Called by a writer that HOLDS the kernel lock. This validates only
    /// unseen bytes: O(new events) instead of replaying all history each tick.
    pub fn refresh(&mut self)->Result<(),String>{
        let path=self.home.join("events.rw0");
        let mut file=File::open(&path).map_err(|e|e.to_string())?;
        let size=file.metadata().map_err(|e|e.to_string())?.len();
        if size<self.offset{return Err("journal shrank: refuse continuation".into())}
        if size>MAX_BYTES{return Err("journal size limit".into())}
        file.seek(SeekFrom::Start(self.offset)).map_err(|e|e.to_string())?;
        let mut extra=Vec::new();file.read_to_end(&mut extra).map_err(|e|e.to_string())?;
        if self.offset+extra.len() as u64!=size{
            return Err("concurrent journal change during refresh".into())
        }
        self.ingest_suffix(&extra)
    }
    pub fn append(&mut self,body:&str)->Result<(),String>{
        if self.count>=MAX_EVENTS{return Err("event count limit".into())}
        // A complete, valid transition must be constructed before disk write.
        let mut candidate=self.world.clone();
        candidate.apply(body)?;
        let seq=self.count+1;let payload=hex(body.as_bytes());
        let new_head=digest(seq,&self.head,&payload);
        let record=format!("{seq}\t{}\t{payload}\t{new_head}\n",self.head);
        if self.offset+record.len() as u64>MAX_BYTES{return Err("journal size limit".into())}
        let path=self.home.join("events.rw0");
        let mut file=OpenOptions::new().append(true).open(&path).map_err(|e|e.to_string())?;
        if file.metadata().map_err(|e|e.to_string())?.len()!=self.offset{
            return Err("unseen file bytes: refresh and validate under lock".into())
        }
        file.write_all(record.as_bytes()).map_err(|e|e.to_string())?;
        file.sync_all().map_err(|e|e.to_string())?;
        if seq==1 || body.starts_with("F;"){self.recipient=new_head.clone();}
        self.world=candidate;self.head=new_head;self.count=seq;
        self.offset+=record.len() as u64;
        Ok(())
    }
    /// Explicit manual recovery ONLY from an incomplete final line; all earlier
    /// full lines must independently replay correctly. Archive exact original
    /// bytes before truncating; never auto-recover or discard a complete event.
    /// Caller MUST hold writer() lock.
    pub fn recover_torn_tail(home:&Path)->Result<String,String>{
        let path=home.join("events.rw0");
        let original=fs::read(&path).map_err(|e|e.to_string())?;
        if original.is_empty()||original.ends_with(b"\n"){
            return Err("not a torn tail: refuse destructive repair".into())
        }
        let end=original.iter().rposition(|&b|b==b'\n')
            .ok_or("no complete first event; refuse repair")?+1;
        let mut verification=Self{home:home.to_owned(),world:World::empty(),
                    head:ZERO.to_string(),count:0,offset:0,recipient:ZERO.to_string()};
        verification.ingest_suffix(&original[..end])?;
        if verification.world.nodes.is_empty(){return Err("invalid genesis".into())}
        let nanos=SystemTime::now().duration_since(UNIX_EPOCH)
             .map_err(|e|e.to_string())?.as_nanos();
        let backup=home.join(format!("events.rw0.torn_backup_{}_{}.bin",
                                    std::process::id(),nanos));
        let mut archive=OpenOptions::new().write(true).create_new(true).open(&backup)
             .map_err(|e|e.to_string())?;
        archive.write_all(&original).map_err(|e|e.to_string())?;
        archive.sync_all().map_err(|e|e.to_string())?;
        // A durable backup needs the parent directory entry on disk as well.
        // If directory sync is unsupported, FAIL without truncating the source.
        File::open(home).and_then(|directory|directory.sync_all())
            .map_err(|e|format!("backup directory sync failed; no truncation: {e}"))?;
        // Archive verified, so only now truncate the irreparably incomplete
        // tail. The original's valid prefix is preserved byte-for-byte.
        let file=OpenOptions::new().write(true).open(&path).map_err(|e|e.to_string())?;
        file.set_len(end as u64).map_err(|e|e.to_string())?;
        file.sync_all().map_err(|e|e.to_string())?;
        Self::open(home)?; // verify after truncation
        Ok(format!("ARCHIVED_TORN_TAIL {} bytes removed={}; backup={}",
                   verification.count,original.len()-end,backup.display()))
    }
    /// Stable recipient identifier derived from the first, validated genesis
    /// journal record. This is a public world discriminator, NOT an identity
    /// secret or guarantee that the world was created by a particular entity.
    /// Recipient identity changes only at a deliberate, journaled G3 fork.
    /// It is not a secret and cannot distinguish unannounced file clones.
    pub fn recipient_id(&self)->String{self.recipient.clone()}
    pub fn genesis_head(&self)->Result<String,String>{
        let raw=fs::read(self.home.join("events.rw0")).map_err(|e|e.to_string())?;
        let line=raw.split(|b|*b==b'\n').next().ok_or("missing genesis line")?;
        let text=std::str::from_utf8(line).map_err(|e|e.to_string())?;
        let parts=text.split('\t').collect::<Vec<_>>();
        if parts.len()!=4 || parts[0]!="1" || parts[1]!=ZERO
            || digest(1,ZERO,parts[2])!=parts[3]{
            return Err("invalid first genesis record".into())
        }
        let genesis=String::from_utf8(unhex(parts[2])?).map_err(|e|e.to_string())?;
        let mut independent=World::empty();
        independent.apply(&genesis)?;
        if independent.event_index!=1 || independent.nodes.len()!=4{
            return Err("not an original four-anchor genesis event".into())
        }
        Ok(parts[3].to_string())
    }
    pub fn checked_replay(&self)->Result<(),String>{
        let recovered=Self::open(&self.home)?;
        if recovered.head!=self.head||recovered.count!=self.count||
            recovered.recipient!=self.recipient||
            recovered.world.summary()!=self.world.summary(){
                return Err("replayed world differs from current process".into())
            }
        Ok(())
    }
}
#[cfg(test)] mod tests{
use super::*;use crate::world::World;
use std::time::{SystemTime,UNIX_EPOCH};
use std::sync::atomic::{AtomicU64,Ordering};
static TEST_NONCE:AtomicU64=AtomicU64::new(0);
fn temp()->PathBuf{
let mut d=std::env::temp_dir();
d.push(format!("rustworld0_{}_{}_{}",std::process::id(),
 SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos(),TEST_NONCE.fetch_add(1,Ordering::Relaxed)));d}
#[test]fn persistent_recovery_and_tamper(){
 let d=temp();let _lock=writer(&d).unwrap();
 let mut j=Journal::new(&d,&World::initial_record(&[1,2,3,4])).unwrap();
 j.append("O;noaa;spire_1;geomagnetic;450;abc").unwrap();
 j.append("T").unwrap();
 let prior=j.world.summary();
 j.checked_replay().unwrap();drop(j);
 let again=Journal::open(&d).unwrap();assert_eq!(prior,again.world.summary());
 let path=d.join("events.rw0");
 let raw=fs::read_to_string(&path).unwrap();
 let forged=raw.replace("543b3", "56789"); // if absent, corrupt first digest instead
 let changed=if forged==raw {raw.replacen("000000000000", "111111111111",1)} else {forged};
 fs::write(&path,changed).unwrap();
 assert!(Journal::open(&d).is_err());
 fs::remove_dir_all(d).unwrap();
}
#[test]fn shared_observers_block_concurrent_core_writing(){
 let d=temp();let _lock=writer(&d).unwrap();
 let j=Journal::new(&d,&World::initial_record_v3(&[1,2,3,4])).unwrap();
 drop(j);drop(_lock);
 let first=reader(&d).unwrap();
 let second=reader(&d).unwrap();
 assert!(writer(&d).is_err());
 let j=Journal::open(&d).unwrap();j.checked_replay().unwrap();
 drop(second);drop(first);
 assert!(writer(&d).is_ok());
 fs::remove_dir_all(d).unwrap();
}
#[test]fn second_writer_is_denied(){
let d=temp();let a=writer(&d).unwrap();assert!(writer(&d).is_err());drop(a);
assert!(writer(&d).is_ok());fs::remove_dir_all(d).unwrap();
}
#[test]fn no_partial_persistence_on_invalid_command(){
let d=temp();let _lk=writer(&d).unwrap();
let mut j=Journal::new(&d,&World::initial_record(&[1,2,3,4])).unwrap();
let old=fs::read(d.join("events.rw0")).unwrap();assert!(j.append("X;bad").is_err());
assert_eq!(old,fs::read(d.join("events.rw0")).unwrap());
fs::remove_dir_all(d).unwrap();
}
#[test]fn refresh_only_new_events_and_no_stale_append(){
 let d=temp();let _lk=writer(&d).unwrap();
 let mut persistent=Journal::new(&d,&World::initial_record_v2(&[1,2,3,4])).unwrap();
 let mut other=Journal::open(&d).unwrap();
 persistent.append("T").unwrap();
 assert!(other.append("T").is_err());
 other.refresh().unwrap();
 other.append("O;noaa;spire_3;geomagnetic;230;delta1").err(); // no spire yet
 other.append("O;noaa;spire_2;geomagnetic;230;delta2").unwrap();
 persistent.refresh().unwrap();
 assert_eq!(persistent.count,other.count);
 assert_eq!(persistent.head,other.head);
 persistent.append("T").unwrap();
 persistent.checked_replay().unwrap();
 fs::remove_dir_all(d).unwrap();
}
#[test]fn torn_tail_never_auto_repaired_but_manual_backup_recovers(){
 let d=temp();let _lk=writer(&d).unwrap();
 let mut j=Journal::new(&d,&World::initial_record(&[1,2,3,4])).unwrap();
 j.append("T").unwrap();drop(j);
 let path=d.join("events.rw0");
 let mut f=OpenOptions::new().append(true).open(&path).unwrap();
 f.write_all(b"3\\tABORTED").unwrap();f.sync_all().unwrap();drop(f);
 assert!(Journal::open(&d).is_err());
 let message=Journal::recover_torn_tail(&d).unwrap();
 assert!(message.contains("ARCHIVED_TORN_TAIL"));
 let recovered=Journal::open(&d).unwrap();
 assert_eq!(recovered.count,2);
 assert!(fs::read_dir(&d).unwrap().any(|v|v.unwrap().file_name().to_string_lossy().contains("torn_backup")));
 assert!(Journal::recover_torn_tail(&d).is_err());
 fs::remove_dir_all(d).unwrap();
}
#[test]fn full_corruption_cannot_be_repaired_by_tail_truncation(){
 let d=temp();let _lk=writer(&d).unwrap();
 let mut j=Journal::new(&d,&World::initial_record(&[1,2,3,4])).unwrap();
 j.append("T").unwrap();drop(j);
 let path=d.join("events.rw0");let original=fs::read(&path).unwrap();
 let mut bytes=original.clone();bytes[2]=b'X';bytes.extend_from_slice(b"torn");
 fs::write(&path,bytes).unwrap();
 assert!(Journal::recover_torn_tail(&d).is_err());
 assert_eq!(fs::read(&path).unwrap().last().copied(),Some(b'n'));
 fs::remove_dir_all(d).unwrap();
}

#[test]fn explicit_fork_changes_recipient_without_changing_ancestry(){
 let d=temp();let _lock=writer(&d).unwrap();
 let mut j=Journal::new(&d,&World::initial_record_v3(&[1,2,3,4])).unwrap();
 let origin=j.genesis_head().unwrap();
 assert_eq!(j.recipient_id(),origin);
 j.append("T").unwrap();assert_eq!(j.recipient_id(),origin);
 j.append("F;0123456789abcdef0123456789abcdef").unwrap();
 let forked=j.recipient_id();assert_ne!(forked,origin);
 assert_eq!(j.genesis_head().unwrap(),origin);
 j.append("T").unwrap();assert_eq!(j.recipient_id(),forked);
 j.checked_replay().unwrap();
 assert_eq!(Journal::open(&d).unwrap().recipient_id(),forked);
 fs::remove_dir_all(d).unwrap();
}
#[test]fn world_binding_survives_future_events_and_rejects_genesis_tampering(){
 let d=temp();let _lock=writer(&d).unwrap();
 let mut j=Journal::new(&d,&World::initial_record_v3(&[7,8,9,10])).unwrap();
 let origin=j.genesis_head().unwrap();
 for _ in 0..7{j.append("T").unwrap();}
 assert_eq!(j.genesis_head().unwrap(),origin);
 assert_eq!(Journal::open(&d).unwrap().genesis_head().unwrap(),origin);
 let other=temp();let _otherlock=writer(&other).unwrap();
 let stranger=Journal::new(&other,&World::initial_record_v3(&[7,8,9,11])).unwrap();
 assert_ne!(stranger.genesis_head().unwrap(),origin);
 fs::remove_dir_all(d).unwrap();fs::remove_dir_all(other).unwrap();
}

}