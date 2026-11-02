//! Explicit SKIN transport: authenticated proposals only, never remote Core writes.
//! HMAC group key confirms possession of shared lab secret; sender's claimed
//! name/node ID is NOT authenticated independently. There is no encryption.
//! Both endpoints must be on an explicit private IPv4 LAN address.
use crate::hash::{hash,hex};
use crate::inbox;
use crate::world::World;
use std::fs;
use std::io::{Read,Write};
use std::net::{Ipv4Addr,SocketAddrV4,TcpListener,TcpStream};
use std::path::Path;
use std::thread;
use std::time::{Duration,Instant};
const VERSION:&str="RW0S1";
const MAX_FRAME:usize=512;
pub(crate) fn hmac(key:&[u8],data:&[u8])->String{
    let mut padded=[0u8;64];
    if key.len()>64{padded[..32].copy_from_slice(&hash(key));}
    else{padded[..key.len()].copy_from_slice(key);}
    let mut inner=[0x36u8;64];let mut outer=[0x5cu8;64];
    for i in 0..64{inner[i]^=padded[i];outer[i]^=padded[i];}
    let mut a=inner.to_vec();a.extend_from_slice(data);
    let b=hash(&a);let mut c=outer.to_vec();c.extend_from_slice(&b);
    hex(&hash(&c))
}
fn token(s:&str)->bool{
    !s.is_empty()&&s.len()<=48&&s.bytes().all(|b|b.is_ascii_alphanumeric()||b==b'_')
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
pub fn create_packet_with_key(key:&[u8],source:&str,target:&str,channel:&str,
                     value:i32,nonce:&str)->Result<String,String>{
    let _=World::offer_record(source,target,channel,value,nonce)?;
    if ![source,target,channel,nonce].iter().all(|x|token(x)){return Err("bad tokens".into())}
    let body=format!("{VERSION};{source};{target};{channel};{value};{nonce}");
    let auth=hmac(key,body.as_bytes());
    Ok(format!("{body};{auth}"))
}
pub fn create_packet(keyfile:&Path,source:&str,target:&str,channel:&str,
                     value:i32,nonce:&str)->Result<String,String>{
    create_packet_with_key(&secret(keyfile)?,source,target,channel,value,nonce)
}
pub fn client(address:&str,port:u16,keyfile:&Path,source:&str,target:&str,
              channel:&str,value:i32,nonce:&str)->Result<String,String>{
    let addr=SocketAddrV4::new(parse_ipv4(address)?,port);
    let packet=create_packet(keyfile,source,target,channel,value,nonce)?;
    let mut stream=TcpStream::connect_timeout(&addr.into(),Duration::from_secs(3))
                       .map_err(|e|e.to_string())?;
    stream.set_write_timeout(Some(Duration::from_secs(3))).map_err(|e|e.to_string())?;
    put(&mut stream,&packet)?;
    let answer=recv_frame(&mut stream)?;
    let (body,sig)=answer.rsplit_once(';').ok_or("invalid response envelope")?;
    let expected=hmac(&secret(keyfile)?,body.as_bytes());
    if sig!=expected{return Err("response authentication failed".into())}
    let mut fields=body.splitn(3,';');
    if fields.next()!=Some("RW0S1R")||fields.next()!=Some(nonce){
        return Err("response not bound to this request".into())
    }
    Ok(fields.next().unwrap_or("invalid").to_string())
}
/// Only parse and authenticate a proposal. This NEVER imports a Core journal.
pub fn verify_request(key:&[u8],raw:&str)->Result<String,String>{
    let items:Vec<&str>=raw.split(';').collect();
    if items.len()!=7||items[0]!=VERSION{return Err("wire protocol denied".into())}
    let signed=items[..6].join(";");
    let expected=hmac(key,signed.as_bytes());
    if items[6].len()!=64||!items[6].bytes().all(|b|b.is_ascii_hexdigit())
       ||expected!=items[6] {return Err("invalid group authentication".into())}
    let amount=items[4].parse::<i32>().map_err(|_|"malformed telemetry")?;
    World::offer_record(items[1],items[2],items[3],amount,items[5])
}
fn handle(raw:&str,inbox_home:&Path,key:&[u8])->Result<String,String>{
    // SKIN can write an untrusted spool file but does not even load Core.
    verify_request(key,raw)?;
    inbox::spool(inbox_home,raw)
}
pub fn serve(inbox_home:&Path,ip:&str,port:u16,keyfile:&Path,
             lifetime_seconds:u64,max_requests:u32)->Result<(),String>{
    if lifetime_seconds==0||lifetime_seconds>180||max_requests==0||max_requests>100{
        return Err("listener bounds exceeded".into())
    }
    let bind=SocketAddrV4::new(parse_ipv4(ip)?,port);
    let key=secret(keyfile)?;
    let socket=TcpListener::bind(bind).map_err(|e|e.to_string())?;
    socket.set_nonblocking(true).map_err(|e|e.to_string())?;
    println!("LAB_SKIN_LISTENING ip={ip} port={port} ttl={lifetime_seconds}s");
    let start=Instant::now();let mut handled=0;
    while start.elapsed()<Duration::from_secs(lifetime_seconds)&&handled<max_requests{
        match socket.accept(){
            Ok((mut stream,_peer))=>{
                handled+=1;
                let raw=recv_frame(&mut stream);
                let nonce=raw.as_ref().ok().and_then(|s|s.split(';').nth(5))
                    .filter(|s|token(s)).unwrap_or("invalid").to_string();
                let response=match raw{
                    Ok(request)=>match handle(&request,inbox_home,&key){
                        Ok(s)=>s,
                        Err(e)=>format!("REFUSED;{}",e.replace(';',"_").replace('\n',"_")),
                    },
                    Err(e)=>format!("REFUSED;{}",e.replace(';',"_")),
                };
                let body=format!("RW0S1R;{nonce};{response}");
                let signed=hmac(&key,body.as_bytes());
                let _=put(&mut stream,&format!("{body};{signed}"));
                println!("SKIN_REQUEST {}",response.split(';').next().unwrap_or("REFUSED"));
            }
            Err(e) if e.kind()==std::io::ErrorKind::WouldBlock=>{
                thread::sleep(Duration::from_millis(30))
            }
            Err(e)=>return Err(format!("listener failed: {e}"))
        }
    }
    println!("LAB_SKIN_STOPPED handled={handled}");
    Ok(())
}
#[cfg(test)]mod tests{
use super::*;
#[test]fn official_hmac_vector(){
 let bytes=[0x0bu8;20];
 assert_eq!(hmac(&bytes,b"Hi There"),"b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7");
}
#[test]fn no_public_bind(){assert!(parse_ipv4("0.0.0.0").is_err());assert!(parse_ipv4("8.8.8.8").is_err());
 assert!(parse_ipv4("192.168.68.58").is_ok());}
#[test]fn no_wire_shell_injection(){assert!(!token("bad;echo"));}
}