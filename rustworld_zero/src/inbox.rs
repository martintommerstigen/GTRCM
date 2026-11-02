//! RustWorld Zero R60: SKIN inbox is NOT the Core journal.
//! A separate Core executor decides if a signed, untrusted proposal becomes
//! a journal event. HMAC authenticates a shared LAB key, NOT a physical source.
//! This filesystem boundary is a process/API split, NOT an OS security sandbox.
use crate::hash::{hash,hex};
use crate::journal::Journal;
use crate::skin;
use std::fs::{self,File,OpenOptions};
use std::io::Write;
use std::os::unix::fs::{OpenOptionsExt,PermissionsExt,DirBuilderExt};
use std::path::{Path,PathBuf};

const MAX_PENDING:usize=64;
const MAX_PACKET:usize=512;
fn folder(home:&Path,name:&str)->PathBuf{home.join(name)}
fn ensure_dir(path:&Path)->Result<(),String>{
    // NEVER chmod an existing arbitrary directory, which could change a
    // user's home directory or even system root if a CLI path is wrong.
    if !path.exists(){
        let mut create=fs::DirBuilder::new();
        create.mode(0o700);
        create.create(path).map_err(|e|e.to_string())?;
    }
    let meta=fs::symlink_metadata(path).map_err(|e|e.to_string())?;
    if !meta.file_type().is_dir(){return Err("inbox path is not a directory".into())}
    if meta.permissions().mode()&0o077!=0{
        return Err("mailbox directory must already be private (0700)".into())
    }
    Ok(())
}
fn checked_name(s:&str)->bool{
    let bytes=s.as_bytes();
    bytes.len()==70&&bytes.ends_with(b".offer")&&bytes[..64].iter().all(|b|b.is_ascii_hexdigit())
}
fn fsync_dir(path:&Path)->Result<(),String>{
    File::open(path).and_then(|f|f.sync_all()).map_err(|e|e.to_string())
}
fn list(path:&Path)->Result<Vec<PathBuf>,String>{
    if !path.exists(){return Ok(Vec::new())}
    let mut files=Vec::new();
    for item in fs::read_dir(path).map_err(|e|e.to_string())?{
        let entry=item.map_err(|e|e.to_string())?;
        let name=entry.file_name();
        let name=name.to_string_lossy();
        if !checked_name(&name){return Err("unrecognized inbox filename: fail closed".into())}
        let metadata=fs::symlink_metadata(entry.path()).map_err(|e|e.to_string())?;
        if !metadata.file_type().is_file(){return Err("non-regular inbox entry: fail closed".into())}
        files.push(entry.path());
    }
    files.sort();Ok(files)
}
/// Called by a standalone SKIN service. No direct Core state and no Journal API.
pub fn spool(inbox:&Path,signed_request:&str)->Result<String,String>{
    if signed_request.len()>=MAX_PACKET||signed_request.contains('\n'){
        return Err("oversized or multiline request".into())
    }
    ensure_dir(inbox)?;
    let pending=folder(inbox,"pending");
    let completed=folder(inbox,"completed");
    let staging=folder(inbox,"staging");
    ensure_dir(&pending)?;ensure_dir(&completed)?;ensure_dir(&staging)?;
    let file_name=format!("{}.offer",hex(&hash(signed_request.as_bytes())));
    let path=pending.join(&file_name);
    if completed.join(&file_name).exists()||path.exists(){
        return Err("duplicate request; do not replay".into())
    }
    if list(&pending)?.len()>=MAX_PENDING{return Err("inbox capacity reached".into())}
    // The Core must NEVER see a partially written message. Create a
    // same-filesystem staging file, sync it, then atomically rename into
    // the visible pending queue. The deterministic staging name prevents
    // simultaneous writes of the same request.
    let stage=staging.join(format!("{}.tmp",&file_name[..64]));
    let mut f=OpenOptions::new().write(true).create_new(true).mode(0o600)
        .open(&stage).map_err(|e|e.to_string())?;
    f.write_all(signed_request.as_bytes()).map_err(|e|e.to_string())?;
    f.sync_all().map_err(|e|e.to_string())?;
    fsync_dir(&staging)?;
    fs::rename(&stage,&path).map_err(|e|e.to_string())?;
    fsync_dir(&pending)?;fsync_dir(&staging)?;
    Ok(format!("SPOOLED_UNTRUSTED;{}", &file_name[..64]))
}
#[derive(Debug,Default,Clone,PartialEq,Eq)]
pub struct IngestReport{pub accepted:u32,pub refused:u32,pub moved:u32}
/// Called only from the LOCAL Core executor while holding the OS writer lock.
/// Each packet is authenticated AGAIN and translated into a restricted offer.
/// The authenticated source *label* remains untrusted physical provenance.
pub fn ingest(j:&mut Journal,inbox:&Path,key:&[u8])->Result<IngestReport,String>{
    ensure_dir(inbox)?;
    let pending=folder(inbox,"pending");let completed=folder(inbox,"completed");
    ensure_dir(&pending)?;ensure_dir(&completed)?;
    let messages=list(&pending)?;
    let recipient=j.recipient_id(); // active lineage recipient, verified by Core replay
    let mut out=IngestReport::default();
    for path in messages{
        let name=path.file_name().ok_or("unnamed inbox entry")?;
        let target=completed.join(name);
        if target.exists(){return Err("ambiguous already-completed inbox entry".into())}
        let bytes=fs::read(&path).map_err(|e|e.to_string())?;
        if bytes.len()>=MAX_PACKET{
            return Err("invalid oversized mailbox packet; manual quarantine".into())
        }
        let raw=std::str::from_utf8(&bytes).map_err(|_|"non-UTF8 mailbox packet")?;
        let expected=format!("{}.offer",hex(&hash(&bytes)));
        if name.to_string_lossy()!=expected{
            return Err("inbox content hash/name mismatch; fail closed".into())
        }
        let decision=skin::verify_request(key,&recipient,raw).and_then(|event|{
            // A semantic rejection belongs to Core policy and can be
            // archived as refused. A storage failure must STOP ingestion
            // without moving the envelope out of the pending queue.
            let mut candidate=j.world.clone();
            match candidate.apply(&event){
                Ok(())=>{
                    j.append(&event).map_err(|e|format!("PERSISTENCE_FAILURE:{e}"))
                }
                Err(e)=>Err(format!("POLICY_REFUSAL:{e}")),
            }
        });
        match decision{
            Ok(())=>out.accepted+=1,
            Err(reason)=>{
                if reason.starts_with("PERSISTENCE_FAILURE:"){return Err(reason)}
                out.refused+=1;
            }
        }
        // A prevalidated, fully journaled proposal can be marked completed.
        // Crash after journal append but before rename => duplicated nonce
        // prevents second append, so the next pass can safely mark completed.
        fs::rename(&path,&target).map_err(|e|e.to_string())?;
        fsync_dir(&pending)?;fsync_dir(&completed)?;
        out.moved+=1;
    }
    Ok(out)
}
#[cfg(test)]mod tests{
use super::*;
use crate::world::World;
use crate::journal::{writer,Journal};
use std::time::{SystemTime,UNIX_EPOCH};
use std::sync::atomic::{AtomicU64,Ordering};
static TEST_NONCE:AtomicU64=AtomicU64::new(0);
fn temp()->PathBuf{
    std::env::temp_dir().join(format!("rw0inbox_{}_{}_{}",
        std::process::id(),SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos(),TEST_NONCE.fetch_add(1,Ordering::Relaxed)))
}
#[test]fn skin_spool_does_not_write_any_core_event(){
    let base=temp();let world=base.join("world");let inbox=base.join("only_inbox");
    let _lock=writer(&world).unwrap();
    let j=Journal::new(&world,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let hash=j.head.clone();let events=j.count;let origin=j.genesis_head().unwrap();drop(j);
    let key=[3u8;32];
    let frame=skin::create_packet_with_key(&key,&origin,"noaa","spire_1","geomagnetic",230,"inboxTest1").unwrap();
    assert!(spool(&inbox,&frame).unwrap().starts_with("SPOOLED_UNTRUSTED"));
    let j=Journal::open(&world).unwrap();
    assert_eq!(events,j.count);assert_eq!(hash,j.head);
    assert_eq!(list(&inbox.join("pending")).unwrap().len(),1);
    drop(j);
    let mut j=Journal::open(&world).unwrap();
    let report=ingest(&mut j,&inbox,&key).unwrap();
    assert_eq!(report,IngestReport{accepted:1,refused:0,moved:1});
    assert_eq!(j.count,2);assert_eq!(j.world.external_field,0);
    j.append("T").unwrap();assert_eq!(j.world.external_field,0);
    assert_eq!(j.world.nodes[2].declines,1);
    assert_eq!(j.world.nodes[2].accepts,0);
    assert_eq!(list(&inbox.join("completed")).unwrap().len(),1);
    fs::remove_dir_all(base).unwrap();
}
#[test]fn forged_authentication_never_reaches_core(){
    let base=temp();let world=base.join("world");let inbox=base.join("inbox");
    let _lock=writer(&world).unwrap();
    let mut j=Journal::new(&world,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let legitimate=skin::create_packet_with_key(&[3u8;32],&j.genesis_head().unwrap(),"noaa","spire_1","geomagnetic",230,"forgedNonce").unwrap();
    let forged=legitimate.replace(";230;",";231;");
    spool(&inbox,&forged).unwrap();
    let report=ingest(&mut j,&inbox,&[3u8;32]).unwrap();
    assert_eq!(report.accepted,0);assert_eq!(report.refused,1);
    assert_eq!(j.count,1);
    j.append("T").unwrap();assert_eq!(j.world.external_field,0);
    fs::remove_dir_all(base).unwrap();
}
#[test]fn crashed_after_commit_before_rename_cannot_duplicate_event(){
    let base=temp();let world=base.join("world");let inbox=base.join("inbox");
    let _lock=writer(&world).unwrap();
    let mut j=Journal::new(&world,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let key=[3u8;32];
    let msg=skin::create_packet_with_key(&key,&j.genesis_head().unwrap(),"noaa","spire_1","geomagnetic",230,"repeatA1").unwrap();
    spool(&inbox,&msg).unwrap();
    let event=skin::verify_request(&key,&j.genesis_head().unwrap(),&msg).unwrap();
    j.append(&event).unwrap(); // mimic crash right before mailbox ACK rename
    let count=j.count;
    let report=ingest(&mut j,&inbox,&key).unwrap();
    assert_eq!(report.accepted,0);assert_eq!(report.refused,1);
    assert_eq!(j.count,count);
    assert_eq!(list(&inbox.join("completed")).unwrap().len(),1);
    fs::remove_dir_all(base).unwrap();
}
#[test]fn corrupted_staging_file_never_visible_to_core(){
    let base=temp();let world=base.join("world");let inbox=base.join("inbox");
    let _lock=writer(&world).unwrap();
    let mut j=Journal::new(&world,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let key=[3u8;32];
    let stage=inbox.join("staging");
    ensure_dir(&inbox).unwrap();ensure_dir(&stage).unwrap();
    fs::write(stage.join("partial.tmp"),b"partial unsigned data").unwrap();
    let report=ingest(&mut j,&inbox,&key).unwrap();
    assert_eq!(report,IngestReport::default());
    assert_eq!(j.count,1);
    fs::remove_dir_all(base).unwrap();
}
#[test]fn never_repermission_preexisting_shared_directory(){
    let base=temp();fs::create_dir(&base).unwrap();
    fs::set_permissions(&base,fs::Permissions::from_mode(0o755)).unwrap();
    let before=fs::metadata(&base).unwrap().permissions().mode()&0o777;
    assert!(spool(&base,"none").is_err());
    let after=fs::metadata(&base).unwrap().permissions().mode()&0o777;
    assert_eq!(before,after);
    fs::remove_dir_all(base).unwrap();
}
#[test]fn corrupt_mailbox_does_not_change_core(){
    let base=temp();let world=base.join("world");let inbox=base.join("inbox");
    let _lock=writer(&world).unwrap();
    let mut j=Journal::new(&world,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let key=[3u8;32];
    let msg=skin::create_packet_with_key(&key,&j.genesis_head().unwrap(),"noaa","spire_1","geomagnetic",230,"e1").unwrap();
    spool(&inbox,&msg).unwrap();
    let file=list(&inbox.join("pending")).unwrap().pop().unwrap();
    fs::write(&file,b"corrupted").unwrap();
    assert!(ingest(&mut j,&inbox,&key).is_err());
    assert_eq!(j.count,1);
    fs::remove_dir_all(base).unwrap();
}

#[test]fn forked_recipient_refuses_parent_packet_and_accepts_new_lineage(){
    let base=temp();let parent_home=base.join("parent");let child_home=base.join("child");
    let inbox=base.join("inbox");let key=[3u8;32];
    let _p=writer(&parent_home).unwrap();let _c=writer(&child_home).unwrap();
    let parent=Journal::new(&parent_home,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let mut child=Journal::new(&child_home,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    assert_eq!(parent.recipient_id(),child.recipient_id());
    child.append("F;1234567890abcdef1234567890abcdef").unwrap();
    let branch=child.recipient_id();
    assert_ne!(branch,parent.recipient_id());
    assert_eq!(child.genesis_head().unwrap(),parent.genesis_head().unwrap());
    let old=skin::create_packet_with_key(&key,&parent.recipient_id(),
        "noaa","spire_1","geomagnetic",430,"parentOnly").unwrap();
    spool(&inbox,&old).unwrap();
    let report=ingest(&mut child,&inbox,&key).unwrap();
    assert_eq!(report.refused,1);assert_eq!(report.accepted,0);
    assert_eq!(child.count,2);
    let new=skin::create_packet_with_key(&key,&branch,
        "noaa","spire_1","geomagnetic",430,"newBranchOnly").unwrap();
    spool(&inbox,&new).unwrap();
    let report=ingest(&mut child,&inbox,&key).unwrap();
    assert_eq!(report.accepted,1);
    child.append("T").unwrap();
    assert_eq!(child.world.external_field,0);
    assert!(child.world.nodes[2].declines>0);
    child.checked_replay().unwrap();
    fs::remove_dir_all(base).unwrap();
}
#[test]fn cross_world_signed_proposal_cannot_enter_unrelated_core(){
    let base=temp();let world_a=base.join("world_a");let world_b=base.join("world_b");
    let inbox=base.join("inbox");
    let lock_a=writer(&world_a).unwrap();let _lock_b=writer(&world_b).unwrap();
    let a=Journal::new(&world_a,&World::initial_record_v3(&[1,2,3,4])).unwrap();
    let mut b=Journal::new(&world_b,&World::initial_record_v3(&[11,12,13,14])).unwrap();
    let key=[3u8;32];
    let frame=skin::create_packet_with_key(&key,&a.genesis_head().unwrap(),"noaa",
        "spire_1","geomagnetic",230,"wrongWorld").unwrap();
    spool(&inbox,&frame).unwrap();
    let report=ingest(&mut b,&inbox,&key).unwrap();
    assert_eq!(report.accepted,0);
    assert_eq!(report.refused,1);
    assert_eq!(b.count,1);
    b.append("T").unwrap();assert_eq!(b.world.external_field,0);
    drop(lock_a);fs::remove_dir_all(base).unwrap();
}

}