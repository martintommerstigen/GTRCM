use std::net::{UdpSocket, SocketAddr};
use std::sync::{mpsc, Arc, Mutex};
use std::thread;
use std::collections::HashSet;
use std::time::Duration;

use relational_core2::perturbation::Perturbation;

#[cfg(unix)]
use std::os::fd::FromRawFd;

pub struct UdpListener {
    rx: mpsc::Receiver<Perturbation>,
}

impl UdpListener {

    pub fn new() -> Self {

        let (to_core, rx) = mpsc::channel::<Perturbation>();
        let (_tx, from_core) = mpsc::channel::<Perturbation>();

        Self::spawn_network(to_core, from_core);

        Self { rx }
    }

    pub fn read_packets(&self) -> Vec<Perturbation> {

        let mut out = Vec::new();

        while let Ok(p) = self.rx.try_recv() {
            out.push(p);
        }

        out
    }

    fn spawn_network(
        to_core: mpsc::Sender<Perturbation>,
        from_core: mpsc::Receiver<Perturbation>,
    ) {

        // =========================================
        // 🔥 REUSE SOCKET (KRITISK)
        // =========================================
        #[cfg(unix)]
        let socket = unsafe {
            use libc::*;

            let fd = socket(AF_INET, SOCK_DGRAM, 0);
            if fd < 0 {
                panic!("socket failed");
            }

            let opt: i32 = 1;

            setsockopt(fd, SOL_SOCKET, SO_REUSEADDR,
                &opt as *const _ as *const _, std::mem::size_of_val(&opt) as u32);

            setsockopt(fd, SOL_SOCKET, SO_REUSEPORT,
                &opt as *const _ as *const _, std::mem::size_of_val(&opt) as u32);

            let addr = sockaddr_in {
                sin_family: AF_INET as u16,
                sin_port: 52550u16.to_be(),
                sin_addr: in_addr { s_addr: INADDR_ANY },
                sin_zero: [0; 8],
            };

            let res = bind(
                fd,
                &addr as *const _ as *const sockaddr,
                std::mem::size_of_val(&addr) as u32,
            );

            if res < 0 {
                panic!("bind failed");
            }

            UdpSocket::from_raw_fd(fd)
        };

        socket.set_nonblocking(true).unwrap();

        println!("🌐 HUGIN FIELD (PERTURBATION MODE + REUSE)");

        let peers = Arc::new(Mutex::new(HashSet::<SocketAddr>::new()));

        // 🔥 bootstrap
        {
            let mut p = peers.lock().unwrap();
            p.insert("192.168.68.51:52550".parse().unwrap());
        }

        let sock_in = socket.try_clone().unwrap();
        let sock_out = socket;

        let peers_in = peers.clone();

        // =========================================
        // INCOMING
        // =========================================
        thread::spawn(move || {

            let mut buf = [0u8; 1024];

            loop {

                if let Ok((len, src)) = sock_in.recv_from(&mut buf) {

                    {
                        let mut p = peers_in.lock().unwrap();
                        p.insert(src);
                    }

                    println!("RX {} bytes from {}", len, src);

                    if len >= 36 {
                        if let Some(packet) = Perturbation::from_bytes(&buf[..36]) {
                            let _ = to_core.send(packet);
                        }
                    }
                }
            }
        });

        let peers_out = peers.clone();

        // =========================================
        // OUTGOING + HOLE PUNCH
        // =========================================
        thread::spawn(move || {

            loop {

                {
                    let peers = peers_out.lock().unwrap();

                    // 🔥 NAT KEEPALIVE
                    for peer in peers.iter() {
                        let _ = sock_out.send_to(&[0u8; 1], peer);
                    }
                }

                // (Hugin sender ikke aktivt enda)
                let _ = &from_core;

                thread::sleep(Duration::from_millis(50));
            }
        });
    }
}