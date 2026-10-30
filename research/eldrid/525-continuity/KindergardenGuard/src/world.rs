use crate::coupling::couple;
use crate::inbound_guard::{admit, expire, RemoteShadow};
use crate::node::Node;

use relational_core::network::{RelationalLink, RelationalMessage};

pub struct World {
    pub nodes: Vec<Node>,
    pub link: RelationalLink,
    pub remote_shadows: Vec<RemoteShadow>,
    pub tick: u64,
}

impl World {
    pub fn new() -> Self {
        Self {
            nodes: Vec::new(),
            link: RelationalLink::new(),
            remote_shadows: Vec::new(),
            tick: 0,
        }
    }

    pub fn add_node(&mut self, node: Node) {
        self.nodes.push(node);
    }

    pub fn step(&mut self) {
        // 🔊 LES FRA FELTET
        self.tick = self.tick.saturating_add(1);
        let incoming = self.link.read_incoming();
        // External traffic is not a state assignment to a local node.
        // Observations are finite, bounded, non-authoritative shadows.
        for msg in incoming {
            let _outcome = admit(&self.nodes, &mut self.remote_shadows, msg, self.tick);
        }
        expire(&mut self.remote_shadows, self.tick);

        // No remote shadow is broadcast as a locally owned node,
        // and no remote shadow participates in Core coupling until
        // a separate, explicitly approved integration rule exists.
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
