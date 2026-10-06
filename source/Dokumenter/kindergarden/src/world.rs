use crate::coupling::couple;
use crate::node::Node;

use relational_core::network::{RelationalMessage, RelationalLink};

pub struct World {
    pub nodes: Vec<Node>,
    pub link: RelationalLink,
}

impl World {
    pub fn new() -> Self {
        Self {
            nodes: Vec::new(),
            link: RelationalLink::new(),
        }
    }

    pub fn add_node(&mut self, node: Node) {
        self.nodes.push(node);
    }

    pub fn step(&mut self) {
        // 🔊 LES FRA FELTET
        let incoming = self.link.read_incoming();

        println!("incoming: {}", incoming.len());

        for msg in incoming {
            let id = msg.header.node_id as u64;

            // 🔥 IGNORER EGNE NODER (VIKTIG)
            if self.nodes.iter().any(|n| n.id == id) {
                if let Some(existing) =
                    self.nodes.iter_mut().find(|n| n.id == id)
                {
                    existing.msg = msg;
                }
                continue;
            }

            println!("NEW NODE {}", id);
            self.nodes.push(Node::from_message(msg, id));
        }

        let len = self.nodes.len();

        // coupling
        for i in 0..len {
            for j in (i + 1)..len {
                let (dci, dei, dcj, dej) =
                    couple(&self.nodes[i], &self.nodes[j]);

                self.nodes[i].d_coherence += dci;
                self.nodes[i].d_energy += dei;

                self.nodes[j].d_coherence += dcj;
                self.nodes[j].d_energy += dej;
            }
        }

        // apply
        for node in &mut self.nodes {
            node.apply();
        }

        // 🔊 SEND TIL FELTET
        let msgs: Vec<RelationalMessage> =
            self.nodes.iter().map(|n| n.msg.clone()).collect();

        self.link.broadcast_nodes(&msgs);
    }
}