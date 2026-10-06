use std::net::UdpSocket;
use std::sync::{Arc, Mutex};
use std::time::Instant;

use crate::packet::RfpPacketV4;
use crate::control::ControlState;

#[cfg(unix)]
use std::os::fd::FromRawFd;

pub struct Observer {
    socket: UdpSocket,
    pub state: f32,
    pub last_state: f32,
    pub control: Arc<Mutex<ControlState>>,

    pub packet_count: u32,
    pub last_time: Instant,
}

impl Observer {

    pub fn new(port: u16, control: Arc<Mutex<ControlState>>) -> Self {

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

        socket.set_nonblocking(true).ok();
        socket.set_broadcast(true).ok();

        println!("Observer on shared port {}", port);

        Self {
            socket,
            state: 0.0,
            last_state: 0.0,
            control,
            packet_count: 0,
            last_time: Instant::now(),
        }
    }

    pub fn step(&mut self) {

        let mut buf = [0u8; 64];

        let ctrl = self.control.lock().unwrap();
        let my_freq = ctrl.frequency;
        let my_phase = ctrl.phase;
        let threshold = ctrl.coherence_threshold;
        let macro_enabled = ctrl.enable_macro;
        drop(ctrl);

        let mut accepted = 0;

        while let Ok((len, _)) = self.socket.recv_from(&mut buf) {

            let Some(p) = RfpPacketV4::from_bytes(&buf[..len]) else {
                continue;
            };

            if !macro_enabled && p.coherence < 0.3 {
                continue;
            }

            let df = (p.frequency - my_freq).abs();
            if df > 0.1 {
                continue;
            }

            let dphi = (p.phase - my_phase).abs();

            let mut coherence = p.coherence;

            if dphi > 1.0 {
                coherence *= 0.1;
            }

            if coherence < threshold {
                continue;
            }

            self.state += p.vector[0] * coherence * 0.05;
            accepted += 1;
        }

        self.packet_count += accepted;

        self.state *= 0.995;

        if self.last_time.elapsed().as_millis() > 100 {

            let delta = self.state - self.last_state;
            let pps = self.packet_count;

            self.packet_count = 0;
            self.last_state = self.state;
            self.last_time = Instant::now();

            print!("\x1B[2J\x1B[1;1H");

            println!("================ RFP4 =================");
            println!(
                "Freq: {:>6.2}   Phase: {:>5.2}   Thr: {:>4.2}",
                my_freq, my_phase, threshold
            );

            println!("Macro: {}", if macro_enabled { "ON" } else { "OFF" });

            println!();
            println!("State: {:>8.3}", self.state);
            println!("Delta: {:>+8.4}", delta);
            println!("Packets/sec: {}", pps);
            println!("======================================");
        }
    }
}