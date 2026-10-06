use std::net::UdpSocket;

use sefirot::network::SefirotNetwork;

pub struct SefirotLink {
    socket: UdpSocket,
    target: String,
}

impl SefirotLink {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:0")
            .expect("Failed to bind UDP socket");

        socket.set_nonblocking(true).ok();
        socket.set_broadcast(true).expect("broadcast failed");

        Self {
            socket,
            target: "127.0.0.1:52525".to_string(),
        }
    }

    pub fn broadcast(&self, net: &SefirotNetwork) {

        let field_count = net.fields.len().max(1) as f32;

        for neuron in &net.neurons {

            // -----------------------------------
            // POSITION (felt-projeksjon)
            // -----------------------------------
            let mut max_idx = 0;
            let mut max_val = 0.0;

            for (i, w) in neuron.field_weights.iter().enumerate() {
                if *w > max_val {
                    max_val = *w;
                    max_idx = i;
                }
            }

            let position = [
                max_idx as f32 / field_count,
                neuron.coherence as f32,
                0.0,
            ];

            // -----------------------------------
            // DIRECTION (feltgradient)
            // -----------------------------------
            let mut dir = [0.0f32; 3];

            for (i, field) in net.fields.iter().enumerate() {
                let influence =
                    field.activation as f32
                    * neuron.field_weights[i] as f32;

                dir[0] += influence * (i as f32 / field_count);
                dir[1] += influence;
                dir[2] += (field.memory as f32) * 0.5;
            }

            // normaliser litt
            let norm = (dir[0]*dir[0] + dir[1]*dir[1] + dir[2]*dir[2]).sqrt();
            if norm > 0.0 {
                dir[0] /= norm;
                dir[1] /= norm;
                dir[2] /= norm;
            }

            // -----------------------------------
            // AMPLITUDE (kognitiv aktivitet)
            // -----------------------------------
            let amplitude =
                (neuron.energy as f32).tanh().max(0.0);

            // -----------------------------------
            // COHERENCE (alignment med felt)
            // -----------------------------------
            let mut field_input = 0.0;

            for (i, f) in net.fields.iter().enumerate() {
                field_input += f.activation * neuron.field_weights[i];
            }

            let coherence =
                (1.0 - (neuron.coherence - field_input).abs())
                .clamp(0.0, 1.0) as f32;

            // -----------------------------------
            // ENTROPY (feltspredning)
            // -----------------------------------
            let mut entropy = 0.0;
            let mut mean = 0.0;

            for f in &net.fields {
                mean += f.activation;
            }
            mean /= net.fields.len() as f64;

            for f in &net.fields {
                let d = f.activation - mean;
                entropy += d * d;
            }

            entropy = entropy / net.fields.len() as f64;

            // -----------------------------------
            // SEND (32 byte for Hugin)
            // -----------------------------------
            let mut buf = [0u8; 32];
            let mut o = 0;

            let write = |buf: &mut [u8], o: &mut usize, v: f32| {
                buf[*o..*o+4].copy_from_slice(&v.to_le_bytes());
                *o += 4;
            };

            for v in position { write(&mut buf, &mut o, v); }
            for v in dir { write(&mut buf, &mut o, v); }

            write(&mut buf, &mut o, amplitude);
            write(&mut buf, &mut o, coherence);

            let _ = self.socket.send_to(&buf, &self.target);
        }
    }
}