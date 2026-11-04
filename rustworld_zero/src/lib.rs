//! RustWorld Zero: a new GTRCM-inspired research architecture.
//! Not based on the legacy RustWorld source; no claim of finished physics.
pub mod hash;
pub mod journal;
pub mod world;
pub mod learning;
pub mod continuity;
pub mod discrimination;
pub mod active_probe;
pub mod analogy;
pub mod temporal;
pub mod dependency;
pub mod skin;
pub mod inbox;
#[cfg(test)] mod r35_integration_tests;
#[cfg(test)] mod r36_integration_tests;
