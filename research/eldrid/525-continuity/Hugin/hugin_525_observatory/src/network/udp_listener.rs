use std::net::{SocketAddr, UdpSocket};

/// The historical 32-byte Hugin 4.5 field packet, plus receiver-side
/// transport provenance. The endpoint identifies a channel SESSION,
/// not an ontological subject and not a global Core identifier.
#[derive(Clone, Copy, Debug)]
pub struct Perturbation {
    pub pos: [f32; 3],
    pub dir: [f32; 3],
    pub amp: f32,
    pub coh: f32,
    pub source: SocketAddr,
}

fn decode_legacy_32(raw: &[u8], source: SocketAddr) -> Option<Perturbation> {
    if raw.len() != 32 {
        return None;
    }
    let mut values = [0.0f32; 8];
    for (i, dst) in values.iter_mut().enumerate() {
        let offset = i * 4;
        let bytes: [u8; 4] = raw[offset..offset + 4].try_into().ok()?;
        *dst = f32::from_le_bytes(bytes);
    }
    if !values.iter().all(|v| v.is_finite()) {
        return None;
    }
    if ![values[6], values[7], values[2], values[5]]
        .iter().all(|v| *v >= -0.001 && *v <= 1.001) {
        return None;
    }
    Some(Perturbation {
        pos: [values[0], values[1], values[2]],
        dir: [values[3], values[4], values[5]],
        amp: values[6],
        coh: values[7],
        source,
    })
}

pub struct UdpListener {
    socket: UdpSocket,
}

impl UdpListener {
    pub fn new() -> Self {
        // Dedicated port: original Hugin v4.5 UDP/52525 stays untouched.
        let socket = UdpSocket::bind("0.0.0.0:52529")
            .expect("Cannot bind Hugin525 observer UDP/52529");
        socket.set_nonblocking(true).expect("Cannot set nonblocking socket");
        println!("[HUGIN525] bounded legacy frame observer listening on 52529");
        Self { socket }
    }

    pub fn read_packets(&self) -> Vec<Perturbation> {
        let mut buf = [0u8; 64];
        let mut out = Vec::new();
        // Untrusted network input must not indefinitely starve the GPU loop.
        for _ in 0..256 {
            match self.socket.recv_from(&mut buf) {
                Ok((len, source)) => {
                    if let Some(p) = decode_legacy_32(&buf[..len], source) {
                        println!(
                            "[HUGIN525] RX src={} phi_projection=[{:.3},{:.3}] \
                             effect_obs={:.4} energy_obs={:.3} coherence={:.3}",
                            p.source, p.pos[0], p.pos[1], p.pos[2], p.amp, p.coh,
                        );
                        out.push(p);
                    }
                }
                Err(e) if e.kind() == std::io::ErrorKind::WouldBlock => break,
                Err(e) => {
                    eprintln!("[HUGIN525] socket receive failed: {}", e);
                    break;
                }
            }
        }
        out
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::net::{IpAddr, Ipv4Addr};

    fn src() -> SocketAddr {
        SocketAddr::new(IpAddr::V4(Ipv4Addr::LOCALHOST), 52900)
    }
    fn frame() -> Vec<u8> {
        [0.3f32, 0.4, 0.5, -0.4, 0.3, 0.0, 0.7, 0.9]
            .iter().flat_map(|v| v.to_le_bytes()).collect()
    }
    #[test]
    fn exact_frame_decodes_without_unaligned_cast() {
        let p = decode_legacy_32(&frame(), src()).unwrap();
        assert_eq!(p.source, src());
        assert!((p.coh - 0.9).abs() < 1e-5);
        assert_eq!(p.pos, [0.3f32, 0.4, 0.5]);
    }
    #[test]
    fn reject_wrong_length_nonfinite_and_out_of_bounds() {
        let v = frame();
        assert!(decode_legacy_32(&v[..31], src()).is_none());
        let mut nan = v.clone();
        nan[28..32].copy_from_slice(&f32::NAN.to_le_bytes());
        assert!(decode_legacy_32(&nan, src()).is_none());
        let mut negative = v.clone();
        negative[24..28].copy_from_slice(&(-2f32).to_le_bytes());
        assert!(decode_legacy_32(&negative, src()).is_none());
    }
}
