use relational_core::network::{RelationalLink, RelationalMessage};

pub struct UdpListener {
    link: RelationalLink,
}

impl UdpListener {
    pub fn new() -> Self {
        Self {
            link: RelationalLink::new(),
        }
    }

    pub fn read_packets(&self) -> Vec<RelationalMessage> {
        self.link.read_incoming()
    }
}