use crate::types::{RelationalVector, Scalar, REL_DIM, MarkovExtent, RelDim};

#[derive(Debug, Clone)]
pub struct RelationalHeader {
    pub node_id: u128,
    pub coherence: Scalar,
    pub markov_extent: MarkovExtent,
}

#[derive(Debug, Clone)]
pub struct RelationalMessage {
    pub header: RelationalHeader,
    pub vector: RelationalVector,
}

impl RelationalMessage {
    pub fn new(node_id: u128, vector: RelationalVector) -> Self {
        let coherence = vector.values[RelDim::GlobalCoherence as usize];
        let markov_extent = vector.estimate_extent();

        Self {
            header: RelationalHeader {
                node_id,
                coherence,
                markov_extent,
            },
            vector,
        }
    }

    pub fn to_bytes(&self) -> Vec<u8> {
        let mut bytes = Vec::with_capacity(16 + 4 + 4 + 4 * REL_DIM);
        bytes.extend_from_slice(&self.header.node_id.to_le_bytes());
        bytes.extend_from_slice(&self.header.coherence.to_le_bytes());
        bytes.extend_from_slice(&self.header.markov_extent.to_le_bytes());

        for v in self.vector.values {
            bytes.extend_from_slice(&v.to_le_bytes());
        }

        bytes
    }

    pub fn from_bytes(data: &[u8]) -> Result<Self, ()> {
        let expected = 16 + 4 + 4 + 4 * REL_DIM;

        if data.len() < expected {
            return Err(());
        }

        let mut offset = 0;

        let mut id_bytes = [0u8; 16];
        id_bytes.copy_from_slice(&data[offset..offset + 16]);
        let node_id = u128::from_le_bytes(id_bytes);
        offset += 16;

        let mut coh_bytes = [0u8; 4];
        coh_bytes.copy_from_slice(&data[offset..offset + 4]);
        let coherence = f32::from_le_bytes(coh_bytes);
        offset += 4;

        let mut ext_bytes = [0u8; 4];
        ext_bytes.copy_from_slice(&data[offset..offset + 4]);
        let markov_extent = f32::from_le_bytes(ext_bytes);
        offset += 4;

        let mut values = [0.0f32; REL_DIM];
        for i in 0..REL_DIM {
            let mut v_bytes = [0u8; 4];
            v_bytes.copy_from_slice(&data[offset..offset + 4]);
            values[i] = f32::from_le_bytes(v_bytes);
            offset += 4;
        }

        Ok(Self {
            header: RelationalHeader {
                node_id,
                coherence,
                markov_extent,
            },
            vector: RelationalVector { values },
        })
    }
}

// ======================================================
// 🌐 RFP PORTS
// ======================================================

pub const RFP_FIELD_PORT: u16 = 52500;
pub const RFP_TELEMETRY_PORT: u16 = 52501;
pub const RFP_EXPERIMENTAL_PORT: u16 = 52525;

// ======================================================
// 🔥 RELATIONAL LINK
// ======================================================

use socket2::{Socket, Domain, Type, Protocol};
use std::net::{SocketAddr, UdpSocket};
use std::os::fd::AsRawFd;

pub struct GlobalTelemetry {
    pub energy: f32,
    pub entropy: f32,
    pub coherence: f32,
    pub temporal_bias: f32,
}

pub struct RelationalLink {
    field_socket: UdpSocket,
    telemetry_socket: UdpSocket,
}

impl RelationalLink {
    pub fn new() -> Self {
        // ===============================
        // 🌐 FIELD SOCKET (52500)
        // ===============================
        let socket = Socket::new(Domain::IPV4, Type::DGRAM, Some(Protocol::UDP))
            .expect("socket create failed");

        socket.set_reuse_address(true).unwrap();

        unsafe {
            let fd = socket.as_raw_fd();
            let yes: libc::c_int = 1;

            let res = libc::setsockopt(
                fd,
                libc::SOL_SOCKET,
                libc::SO_REUSEPORT,
                &yes as *const _ as *const _,
                std::mem::size_of_val(&yes) as libc::socklen_t,
            );

            if res != 0 {
                panic!("FAILED TO SET SO_REUSEPORT");
            }
        }

        let addr: SocketAddr = format!("0.0.0.0:{}", RFP_FIELD_PORT)
            .parse()
            .unwrap();

        socket.bind(&addr.into()).expect("bind field port failed");

        let field_socket: UdpSocket = socket.into();
        field_socket.set_nonblocking(true).unwrap();
        field_socket.set_broadcast(true).unwrap();

        // ===============================
        // 🫁 TELEMETRY SOCKET (52501)
        // ===============================
        let telemetry_socket = UdpSocket::bind("0.0.0.0:0").unwrap();
        telemetry_socket.set_broadcast(true).unwrap();
        telemetry_socket.set_nonblocking(true).unwrap();

        Self {
            field_socket,
            telemetry_socket,
        }
    }

    // 👂 READ
    pub fn read_incoming(&self) -> Vec<RelationalMessage> {
        let mut out = Vec::new();
        let mut buf = [0u8; 1024];

        while let Ok((size, _)) = self.field_socket.recv_from(&mut buf) {
            if size == (16 + 4 + 4 + 4 * REL_DIM) {
                if let Ok(msg) = RelationalMessage::from_bytes(&buf[..size]) {
                    out.push(msg);
                }
            }
        }

        out
    }

    // 👄 WRITE
    pub fn broadcast_nodes(&self, messages: &[RelationalMessage]) {
        let addr = format!("255.255.255.255:{}", RFP_FIELD_PORT);

        for m in messages {
            let _ = self.field_socket.send_to(&m.to_bytes(), &addr);
        }
    }

    // 🌬️ TELEMETRY
    pub fn broadcast_telemetry(&self, t: &GlobalTelemetry) {
        let mut buf = [0u8; 16];

        buf[0..4].copy_from_slice(&t.energy.to_le_bytes());
        buf[4..8].copy_from_slice(&t.entropy.to_le_bytes());
        buf[8..12].copy_from_slice(&t.coherence.to_le_bytes());
        buf[12..16].copy_from_slice(&t.temporal_bias.to_le_bytes());

        let addr = format!("255.255.255.255:{}", RFP_TELEMETRY_PORT);

        let _ = self.telemetry_socket.send_to(&buf, &addr);
    }
}
