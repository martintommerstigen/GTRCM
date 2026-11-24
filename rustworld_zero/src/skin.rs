//! RustWorld Zero R61 Skin: world-bound UNTRUSTED proposals only.
//!
//! On-wire RW0S2 authenticates possession of a LAB group key and binds a
//! request to a specific *public genesis journal hash*. It does NOT attest
//! the physical origin or truth of the source claim, and provides no
//! encryption, individual identity, or security against an attacker with
//! local Core privileges. Core alone can promote data to a world event.
//!
//! Every network-provided physical source is normalized to "unverified"
//! before journal append. "noaa" in a network packet is ONLY a claim.
use crate::hash::{hash,hex};
use crate::inbox;
use crate::world::World;
use std::fs;
use std::io::{Read,Write};
use std::net::{Ipv4Addr,SocketAddrV4,TcpListener,TcpStream};
use std::path::Path;
use std::thread;
use std::time::{Duration,Instant};

pub const VERSION:&str="RW0S2";
const REPLY_VERSION:&str="RW0S2R";
const MAX_FRAME:usize=512;
fn hmac(key:&[u8],data:&[u8])->String{
    let mut padded=[0u8;64];
    if key.len()>64{padded[..32].copy_from_slice(&hash(key));}
    else{padded[..key.len()].copy_from_slice(key);}
    let mut inner=[0x36u8;64];let mut outer=[0x5cu8;64];
    for i in 0..64{inner[i]^=padded[i];outer[i]^=padded[i];}
    let mut a=inner.to_vec();a.extend_from_slice(data);
    let b=hash(&a);let mut c=outer.to_vec();c.extend_from_slice(&b);
    hex(&hash(&c))
}
fn authentic(expected:&str,provided:&str)->bool{
    if expected.len()!=64||provided.len()!=64{return false}
    // Constant traversal length avoids simple early-exit timing leaks,
    // though a hand-rolled comparison is NOT audited constant-time crypto.
    let mut diff=0u8;
    for (a,b) in expected.bytes().zip(provided.bytes()){diff|=a^b;}
    diff==0
}
fn token(s:&str)->bool{
    !s.is_empty()&&s.len()<=48&&s.bytes().all(|b|b.is_ascii_alphanumeric()||b==b'_')
}
pub fn world_id_ok(s:&str)->bool{
    s.len()==64&&s.bytes().all(|b|b.is_ascii_digit()||(b'a'..=b'f').contains(&b))
}
pub fn secret(file:&Path)->Result<[u8;32],String>{
    let raw=fs::read_to_string(file).map_err(|e|e.to_string())?;
    let bytes=crate::hash::unhex(raw.trim())?;
    let key:[u8;32]=bytes.try_into().map_err(|_|"lab key requires exactly 32 bytes")?;
    Ok(key)
}
fn recv_frame(stream:&mut TcpStream)->Result<String,String>{
    stream.set_read_timeout(Some(Duration::from_secs(4))).map_err(|e|e.to_string())?;
    let mut buf=Vec::new();let mut b=[0u8;1];
    loop {
        if buf.len()>=MAX_FRAME{return Err("frame too long".into())}
        if stream.read(&mut b).map_err(|e|e.to_string())?==0{return Err("truncated frame".into())}
        if b[0]==b'\n'{break;}buf.push(b[0]);
    }
    String::from_utf8(buf).map_err(|_|"wire encoding must be UTF-8".into())
}
fn put(stream:&mut TcpStream,msg:&str)->Result<(),String>{
    if msg.len()>=MAX_FRAME||msg.contains('\n'){return Err("unsafe response frame".into())}
    stream.write_all(format!("{msg}\n").as_bytes()).map_err(|e|e.to_string())
}
fn parse_ipv4(ip:&str)->Result<Ipv4Addr,String>{
    let a:Ipv4Addr=ip.parse().map_err(|_|"invalid IPv4")?;
    if !a.is_private(){return Err("private IPv4 LAN required".into())}
    Ok(a)
}
pub fn create_packet_with_key(key:&[u8],recipient:&str,claim:&str,target:&str,
                     channel:&str,value:i32,nonce:&str)->Result<String,String>{
    if !world_id_ok(recipient){return Err("invalid world recipient binding".into())}
    for field in [claim,target,channel,nonce]{
        if !token(field){return Err("bad wire token".into())}
    }
    if !(-1000..=1000).contains(&value){return Err("telemetry outside agreed range".into())}
    // No reference to Core journal, and no elevation of claimed sources.
    let _=World::offer_record("unverified",target,channel,value,nonce)?;
    let body=format!("{VERSION};{recipient};{claim};{target};{channel};{value};{nonce}");
    let auth=hmac(key,body.as_bytes());
    Ok(format!("{body};{auth}"))
}
pub fn create_packet(keyfile:&Path,recipient:&str,claim:&str,target:&str,
                     channel:&str,value:i32,nonce:&str)->Result<String,String>{
    create_packet_with_key(&secret(keyfile)?,recipient,claim,target,channel,value,nonce)
}
/// Convert even a valid HMAC packet into a NON-AUTHORITATIVE Core offer.
/// A forged source=noaa claim never becomes Core source=noaa.
pub fn verify_request(key:&[u8],recipient:&str,raw:&str)->Result<String,String>{
    if raw.len()>=MAX_FRAME||raw.contains('\n'){return Err("bad frame size".into())}
    if !world_id_ok(recipient){return Err("invalid local genesis binding".into())}
    let items:Vec<&str>=raw.split(';').collect();
    if items.len()!=8||items[0]!=VERSION{return Err("legacy/unknown wire protocol denied".into())}
    if items[1]!=recipient{return Err("wrong recipient world: refuse cross-world replay".into())}
    let signed=items[..7].join(";");
    let expected=hmac(key,signed.as_bytes());
    if !authentic(&expected,items[7]){return Err("invalid group authentication".into())}
    if ![items[2],items[3],items[4],items[6]].iter().all(|x|token(x)){
        return Err("invalid wire claims".into())
    }
    let amount=items[5].parse::<i32>().map_err(|_|"invalid numeric telemetry")?;
    World::offer_record("unverified",items[3],items[4],amount,items[6])
}
pub fn client(address:&str,port:u16,keyfile:&Path,recipient:&str,claim:&str,
              target:&str,channel:&str,value:i32,nonce:&str)->Result<String,String>{
    let addr=SocketAddrV4::new(parse_ipv4(address)?,port);
    let key=secret(keyfile)?;
    let packet=create_packet_with_key(&key,recipient,claim,target,channel,value,nonce)?;
    let mut stream=TcpStream::connect_timeout(&addr.into(),Duration::from_secs(3))
                       .map_err(|e|e.to_string())?;
    stream.set_write_timeout(Some(Duration::from_secs(3))).map_err(|e|e.to_string())?;
    put(&mut stream,&packet)?;
    let answer=recv_frame(&mut stream)?;
    let (body,sig)=answer.rsplit_once(';').ok_or("invalid response envelope")?;
    if !authentic(&hmac(&key,body.as_bytes()),sig){
        return Err("response authentication failed".into())
    }
    let mut fields=body.splitn(3,';');
    if fields.next()!=Some(REPLY_VERSION)||fields.next()!=Some(nonce){
        return Err("response not bound to this request".into())
    }
    Ok(fields.next().unwrap_or("invalid").to_string())
}
fn handle(raw:&str,inbox_home:&Path,key:&[u8],recipient:&str)->Result<String,String>{
    verify_request(key,recipient,raw)?;
    inbox::spool(inbox_home,raw)
}
pub fn serve(inbox_home:&Path,ip:&str,port:u16,keyfile:&Path,recipient:&str,
             lifetime_seconds:u64,max_requests:u32)->Result<(),String>{
    if lifetime_seconds==0||lifetime_seconds>180||max_requests==0||max_requests>100{
        return Err("listener bounds exceeded".into())
    }
    if !world_id_ok(recipient){return Err("invalid listener genesis binding".into())}
    let bind=SocketAddrV4::new(parse_ipv4(ip)?,port);
    let key=secret(keyfile)?;
    let socket=TcpListener::bind(bind).map_err(|e|e.to_string())?;
    socket.set_nonblocking(true).map_err(|e|e.to_string())?;
    println!("R61_LAB_SKIN_LISTENING ip={ip} port={port} world={recipient} ttl={lifetime_seconds}s");
    let start=Instant::now();let mut handled=0;
    while start.elapsed()<Duration::from_secs(lifetime_seconds)&&handled<max_requests{
        match socket.accept(){
            Ok((mut stream,_peer))=>{
                handled+=1;
                let raw=recv_frame(&mut stream);
                let nonce=raw.as_ref().ok().and_then(|s|s.split(';').nth(6))
                    .filter(|s|token(s)).unwrap_or("invalid").to_string();
                let response=match raw{
                    Ok(request)=>match handle(&request,inbox_home,&key,recipient){
                        Ok(s)=>s,
                        Err(e)=>format!("REFUSED;{}",e.replace(';',"_").replace('\n',"_")),
                    },
                    Err(e)=>format!("REFUSED;{}",e.replace(';',"_")),
                };
                let body=format!("{REPLY_VERSION};{nonce};{response}");
                let signed=hmac(&key,body.as_bytes());
                let _=put(&mut stream,&format!("{body};{signed}"));
                println!("R61_SKIN_REQUEST {}",response.split(';').next().unwrap_or("REFUSED"));
            }
            Err(e) if e.kind()==std::io::ErrorKind::WouldBlock=>{
                thread::sleep(Duration::from_millis(30))
            }
            Err(e)=>return Err(format!("listener failed: {e}"))
        }
    }
    println!("R61_LAB_SKIN_STOPPED handled={handled}");
    Ok(())
}
#[cfg(test)]mod tests{
use super::*;
fn recipient()->String{"a".repeat(64)}
#[test]fn official_hmac_vector(){
 let bytes=[0x0bu8;20];
 assert_eq!(hmac(&bytes,b"Hi There"),"b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7");
}
#[test]fn no_public_bind(){
 assert!(parse_ipv4("0.0.0.0").is_err());
 assert!(parse_ipv4("8.8.8.8").is_err());
 assert!(parse_ipv4("192.168.68.58").is_ok());
}
#[test]fn no_wire_shell_injection(){
 assert!(!token("bad;echo"));
 assert!(!world_id_ok("unbound-world"));
}
#[test]fn valid_signature_never_attests_claimed_physical_source(){
 let key=[3u8;32];let id=recipient();
 let signed=create_packet_with_key(&key,&id,"noaa","spire_1","geomagnetic",650,"s1").unwrap();
 let event=verify_request(&key,&id,&signed).unwrap();
 assert_eq!(event,"O;unverified;spire_1;geomagnetic;650;s1");
 assert!(!event.contains(";noaa;"));
}
#[test]fn old_protocol_and_wrong_world_rejected(){
 let key=[3u8;32];let id=recipient();let other="b".repeat(64);
 let signed=create_packet_with_key(&key,&id,"noaa","spire_1","geomagnetic",650,"s1").unwrap();
 assert!(verify_request(&key,&other,&signed).is_err());
 let downgraded=signed.replacen(VERSION,"RW0S1",1);
 assert!(verify_request(&key,&id,&downgraded).is_err());
}
#[test]fn changed_recipient_even_with_stale_mac_denied(){
 let key=[3u8;32];let id=recipient();let other="b".repeat(64);
 let signed=create_packet_with_key(&key,&id,"noaa","spire_1","geomagnetic",250,"x").unwrap();
 let replaced=signed.replace(&id,&other);
 assert!(verify_request(&key,&other,&replaced).is_err());
}
}