// src/observatory.rs

use std::sync::{Arc, Mutex};
use crate::types::WorldSnapshot;

#[derive(Clone)]
pub struct ObservatoryBus {
    inner: Arc<Mutex<Option<WorldSnapshot>>>,
}

impl ObservatoryBus {
    pub fn new() -> Self {
        Self {
            inner: Arc::new(Mutex::new(None)),
        }
    }

    pub fn publish(&self, snap: WorldSnapshot) {
        let mut guard = self.inner.lock().unwrap();
        *guard = Some(snap);
    }

    pub fn latest(&self) -> Option<WorldSnapshot> {
        let guard = self.inner.lock().unwrap();
        guard.clone()
    }
}