use std::net::UdpSocket;
use std::f32::consts::TAU;

use crate::packet::RfpPacketV4;

#[cfg(unix)]
use std::os::fd::FromRawFd;

pub struct Emitter {
    socket: UdpSocket,
    target: String,
}

impl Emitter {

    pub fn new(port: u16, target: &str) -> Self {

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
                sin_port: port.to_be(),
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

        socket.set_broadcast(true).ok();

        println!("Emitter on shared port {}", port);

        Self {
            socket,
            target: target.to_string(),
        }
    }

    pub fn emit(&self, t: f32) {

        for i in 0..200 {

            let is_micro = i % 4 == 0;

            let frequency = if is_micro {
                13.37
            } else {
                10.0 + (i as f32 * 0.1)
            };

            let phase = (t * 0.5 + i as f32 * 0.05) % TAU;

            let (amplitude, coherence) = if is_micro {
                (1.0, 0.95)
            } else {
                (0.2, 0.15)
            };

            let packet = RfpPacketV4 {
                frequency,
                phase,
                amplitude,
                coherence,
                vector: [
                    phase.sin(),
                    phase.cos(),
                    (i as f32 * 0.02).sin(),
                    0.0,
                    0.0,
                    0.0,
                ],
            };

            let _ = self.socket.send_to(
                &packet.to_bytes(),
                &self.target
            );
        }
    }
}