use std::net::{UdpSocket, SocketAddr};
use std::sync::{mpsc, Arc, Mutex};
use std::thread;
use std::collections::HashSet;
use std::time::{Duration, Instant};

use crate::types::RfpPacket;

#[cfg(unix)]
use std::os::fd::FromRawFd;

pub struct Network;

impl Network {

    pub fn spawn(
        port: u16,
        to_core: mpsc::Sender<(RfpPacket, SocketAddr)>,
        from_core: mpsc::Receiver<(RfpPacket, Vec<SocketAddr>)>,
    ) {

        #[cfg(unix)]
        let socket = unsafe {
            use libc::*;

            let fd = socket(AF_INET, SOCK_DGRAM, 0);
            if fd < 0 { panic!("socket failed"); }

            let opt: i32 = 1;

            setsockopt(fd, SOL_SOCKET, SO_REUSEADDR,
                &opt as *const _ as *const _, std::mem::size_of_val(&opt) as u32);

            setsockopt(fd, SOL_SOCKET, SO_REUSEPORT,
                &opt as *const _ as *const _, std::mem::size_of_val(&opt) as u32);

            #[cfg(target_os = "linux")]
            let addr = sockaddr_in {
                sin_family: AF_INET as u16,
                sin_port: port.to_be(),
                sin_addr: in_addr { s_addr: INADDR_ANY },
                sin_zero: [0; 8],
            };

            #[cfg(target_os = "macos")]
            let addr = sockaddr_in {
                sin_len: std::mem::size_of::<sockaddr_in>() as u8,
                sin_family: AF_INET as u8,
                sin_port: port.to_be(),
                sin_addr: in_addr { s_addr: INADDR_ANY },
                sin_zero: [0; 8],
            };

            if bind(
                fd,
                &addr as *const _ as *const sockaddr,
                std::mem::size_of_val(&addr) as u32,
            ) < 0 {
                panic!("bind failed");
            }

            UdpSocket::from_raw_fd(fd)
        };

        socket.set_nonblocking(true).unwrap();
        let sock_in = socket.try_clone().unwrap();

        println!("RustRoom listening on {}", port);

        // 🔥 hvem finnes i rommet
        let peers: Arc<Mutex<HashSet<SocketAddr>>> =
            Arc::new(Mutex::new(HashSet::new()));

        let peers_in = peers.clone();

        // ----------------------------
        // INCOMING
        // ----------------------------

        thread::spawn(move || {

            let mut buf = [0u8; 32];

            loop {
                if let Ok((len, src)) = sock_in.recv_from(&mut buf) {

                    peers_in.lock().unwrap().insert(src);

                    if len >= 12 {
                        let packet = RfpPacket {
                            frequency: f32::from_le_bytes(buf[0..4].try_into().unwrap()),
                            phase: f32::from_le_bytes(buf[4..8].try_into().unwrap()),
                            amplitude: f32::from_le_bytes(buf[8..12].try_into().unwrap()),
                        };

                        let _ = to_core.send((packet, src));
                    }
                }
            }
        });

        // ----------------------------
        // NAT PUNCH LOOP
        // ----------------------------

        let socket_punch = socket.try_clone().unwrap();
        let peers_punch = peers.clone();

        thread::spawn(move || {

            let mut last = Instant::now();

            loop {
                if last.elapsed() > Duration::from_secs(2) {

                    let peers = peers_punch.lock().unwrap().clone();

                    for p in peers {
                        // 🔥 tom pakke = "jeg er her"
                        let _ = socket_punch.send_to(&[0u8; 1], p);
                    }

                    last = Instant::now();
                }

                std::thread::sleep(Duration::from_millis(100));
            }
        });

        // ----------------------------
        // OUTGOING
        // ----------------------------

        let peers_out = peers.clone();

        thread::spawn(move || {

            while let Ok((packet, targets)) = from_core.recv() {

                let mut buf = [0u8; 12];

                buf[0..4].copy_from_slice(&packet.frequency.to_le_bytes());
                buf[4..8].copy_from_slice(&packet.phase.to_le_bytes());
                buf[8..12].copy_from_slice(&packet.amplitude.to_le_bytes());

                if targets.is_empty() {

                    // 🔥 eksponering i rommet
                    let peers = peers_out.lock().unwrap().clone();

                    for p in peers {
                        let _ = socket.send_to(&buf, p);
                    }

                } else {

                    // 🔥 direkte relasjon
                    for t in targets {
                        let _ = socket.send_to(&buf, t);
                    }
                }
            }
        });
    }
}