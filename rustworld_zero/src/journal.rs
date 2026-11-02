//! Append-only, hash-linked local journal. Fail closed on torn writes or edits.
//! SHA-256 proves accidental corruption/tampering relative to the trusted
//! head, but a malicious writer can recompute the whole chain. NOT a signature.
use crate::hash::{hash,hex,unhex};
use crate::world::World;
use std::fs::{self,File,OpenOptions};
use std::io::{Read,Write};
use std::path::{Path,PathBuf};
use std::os::fd::AsRawFd;
unsafe extern "C" {fn flock(fd:i32,operation:i32)->i32;}
const MAX_EVENTS:u64=100_000;
const MAX_BYTES:u64=24_000_000;
const ZERO:&str="0000000000000000000000000000000000000000000000000000000000000000";
#[derive(Debug)]
pub struct Journal{
    home:PathBuf,pub world:World,pub head:String,pub count:u64,
}
pub struct SingleWriter{_lock:File}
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
        let mut j=Self{home:home.to_owned(),world:World::empty(),head:ZERO.to_string(),count:0};
        // Atomically create an empty new file; never truncate existing data.
        OpenOptions::new().write(true).create_new(true).open(home.join("events.rw0"))
          .map_err(|e|e.to_string())?.sync_all().map_err(|e|e.to_string())?;
        j.append(genesis)?;
        Ok(j)
    }
    pub fn open(home:&Path)->Result<Self,String>{
        let path=home.join("events.rw0");
        let meta=fs::metadata(&path).map_err(|e|format!("world absent: {e}"))?;
        if meta.len()>MAX_BYTES{return Err("journal size bound exceeded".into())}
        let mut f=File::open(&path).map_err(|e|e.to_string())?;
        let mut data=String::new();f.read_to_string(&mut data).map_err(|e|e.to_string())?;
        if data.is_empty()||!data.ends_with('\n'){
            return Err("empty or torn journal; no automatic repair".into())
        }
        let mut world=World::empty();let mut head=ZERO.to_string();let mut count=0;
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
            head=v[3].to_string();
        }
        if world.nodes.is_empty()||world.event_index!=count{return Err("world reconstruction failure".into())}
        Ok(Self{home:home.to_owned(),world,head,count})
    }
    pub fn append(&mut self,body:&str)->Result<(),String>{
        if self.count>=MAX_EVENTS{return Err("event count limit".into())}
        // Check entire prospective transition BEFORE recording.
        let mut candidate=self.world.clone();
        candidate.apply(body)?;
        let seq=self.count+1;let payload=hex(body.as_bytes());
        let digest=digest(seq,&self.head,&payload);
        let record=format!("{seq}\t{}\t{payload}\t{digest}\n",self.head);
        let path=self.home.join("events.rw0");
        let mut file=OpenOptions::new().append(true).open(&path).map_err(|e|e.to_string())?;
        file.write_all(record.as_bytes()).map_err(|e|e.to_string())?;
        file.sync_all().map_err(|e|e.to_string())?;
        self.world=candidate;self.head=digest;self.count=seq;
        Ok(())
    }
    pub fn checked_replay(&self)->Result<(),String>{
        let recovered=Self::open(&self.home)?;
        if recovered.head!=self.head||recovered.count!=self.count||
            recovered.world.summary()!=self.world.summary(){
                return Err("replayed world differs from current process".into())
            }
        Ok(())
    }
}
#[cfg(test)] mod tests{
use super::*;use crate::world::World;
use std::time::{SystemTime,UNIX_EPOCH};
fn temp()->PathBuf{
let mut d=std::env::temp_dir();
d.push(format!("rustworld0_{}_{}",std::process::id(),
 SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos()));d}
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
}