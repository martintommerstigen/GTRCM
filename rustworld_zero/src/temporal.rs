//! Andreas G21 integration: cross-epoch continuity is an audited relation.
//!
//! This module sits on top of Roger R36 without changing G1-G11 world laws.
//! It represents a bridge between two named epochs as pairwise Z2 continuity
//! reports. Journal order alone never creates such a bridge.
//!
//! For node drift d_i = z_i^(0) XOR z_i^(1), a temporal pair report is
//!
//! ```text
//! q_ij = d_i XOR d_j
//! ```
//!
//! Thus a connected, consistent no-error audit graph determines the complete
//! change of all pair relations up to one global node-flip gauge.
//!
//! REP/DEM only. This is not universal physical identity or a clock theory.

use crate::analogy::{audit_capability, AuditCapability};
use std::collections::{BTreeMap, BTreeSet, VecDeque};

pub type Pair = (String, String);

fn norm(a: &str, b: &str) -> Pair {
    if a < b {
        (a.to_string(), b.to_string())
    } else {
        (b.to_string(), a.to_string())
    }
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalReport {
    pub a: String,
    pub b: String,
    pub changed: u8,
    pub provenance: String,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalContinuityLedger {
    pub from_epoch: String,
    pub to_epoch: String,
    pub nodes: Vec<String>,
    pub reports: BTreeMap<Pair, TemporalReport>,
    pub refused: BTreeSet<Pair>,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalAnalysis {
    pub capability: AuditCapability,
    pub consistent: bool,
    pub connected: bool,
    pub component_count: usize,
    pub hidden_drift_assignments: Option<u128>,
    pub distinct_full_relation_changes: Option<u128>,
    pub licenses_relational_baseline_invariance_no_error_model: bool,
    pub canonical_node_drift: Option<BTreeMap<String, u8>>,
    pub full_pair_change: Option<BTreeMap<Pair, u8>>,
}

impl TemporalContinuityLedger {
    pub fn new<I, S>(
        from_epoch: impl Into<String>,
        to_epoch: impl Into<String>,
        nodes: I,
    ) -> Result<Self, String>
    where
        I: IntoIterator<Item = S>,
        S: Into<String>,
    {
        let from_epoch = from_epoch.into();
        let to_epoch = to_epoch.into();
        if from_epoch.is_empty() || to_epoch.is_empty() {
            return Err("epoch ids required".into());
        }
        if from_epoch == to_epoch {
            return Err("temporal bridge requires distinct epoch ids".into());
        }

        let nodes = nodes.into_iter().map(Into::into).collect::<Vec<_>>();
        if nodes.len() < 2 {
            return Err("at least two nodes required".into());
        }
        if nodes.len() > 127 {
            return Err("research ledger limited to <=127 nodes".into());
        }
        if nodes.iter().any(|n| n.is_empty()) {
            return Err("node labels required".into());
        }
        let unique = nodes.iter().collect::<BTreeSet<_>>();
        if unique.len() != nodes.len() {
            return Err("duplicate node".into());
        }

        Ok(Self {
            from_epoch,
            to_epoch,
            nodes,
            reports: BTreeMap::new(),
            refused: BTreeSet::new(),
        })
    }

    pub fn observe(
        &mut self,
        a: &str,
        b: &str,
        changed: u8,
        provenance: impl Into<String>,
    ) -> Result<(), String> {
        if changed > 1 {
            return Err("binary temporal report required".into());
        }
        if a == b {
            return Err("self temporal edge not allowed".into());
        }
        if !self.nodes.iter().any(|n| n == a) || !self.nodes.iter().any(|n| n == b) {
            return Err("unknown temporal node".into());
        }
        let provenance = provenance.into();
        if provenance.is_empty() {
            return Err("provenance required".into());
        }

        let key = norm(a, b);
        if self.refused.contains(&key) {
            return Err("refused temporal edge cannot be observed without new access event".into());
        }
        if self.reports.contains_key(&key) {
            return Err("temporal edge already observed".into());
        }

        self.reports.insert(
            key.clone(),
            TemporalReport {
                a: key.0,
                b: key.1,
                changed,
                provenance,
            },
        );
        Ok(())
    }

    pub fn decline(&mut self, a: &str, b: &str) -> Result<(), String> {
        if a == b {
            return Err("self temporal edge not allowed".into());
        }
        if !self.nodes.iter().any(|n| n == a) || !self.nodes.iter().any(|n| n == b) {
            return Err("unknown temporal node".into());
        }
        let key = norm(a, b);
        if self.reports.contains_key(&key) {
            return Err("observed temporal edge cannot be retroactively declined".into());
        }
        self.refused.insert(key);
        Ok(())
    }

    pub fn observed_edges(&self) -> Vec<Pair> {
        self.reports.keys().cloned().collect()
    }

    fn adjacency(&self) -> BTreeMap<String, Vec<(String, u8)>> {
        let mut adj = self
            .nodes
            .iter()
            .map(|n| (n.clone(), Vec::new()))
            .collect::<BTreeMap<_, _>>();

        for (pair, report) in &self.reports {
            adj.get_mut(&pair.0)
                .unwrap()
                .push((pair.1.clone(), report.changed));
            adj.get_mut(&pair.1)
                .unwrap()
                .push((pair.0.clone(), report.changed));
        }
        adj
    }

    fn solve_components(
        &self,
    ) -> Result<(usize, BTreeMap<String, u8>), String> {
        let adj = self.adjacency();
        let mut value = BTreeMap::<String, u8>::new();
        let mut component_count = 0usize;

        for root in &self.nodes {
            if value.contains_key(root) {
                continue;
            }
            component_count += 1;
            value.insert(root.clone(), 0);
            let mut queue = VecDeque::from([root.clone()]);

            while let Some(u) = queue.pop_front() {
                let vu = value[&u];
                for (v, q) in &adj[&u] {
                    let required = vu ^ *q;
                    match value.get(v) {
                        Some(existing) if *existing != required => {
                            return Err("inconsistent temporal continuity cycle".into())
                        }
                        Some(_) => {}
                        None => {
                            value.insert(v.clone(), required);
                            queue.push_back(v.clone());
                        }
                    }
                }
            }
        }

        Ok((component_count, value))
    }

    pub fn analyze(&self) -> Result<TemporalAnalysis, String> {
        let edges = self.observed_edges();
        let capability = audit_capability(&self.nodes, &edges)?;

        let solved = self.solve_components();
        if solved.is_err() {
            return Ok(TemporalAnalysis {
                connected: capability.connected,
                capability,
                consistent: false,
                component_count: 0,
                hidden_drift_assignments: None,
                distinct_full_relation_changes: None,
                licenses_relational_baseline_invariance_no_error_model: false,
                canonical_node_drift: None,
                full_pair_change: None,
            });
        }

        let (component_count, canonical) = solved.unwrap();
        let connected = component_count == 1;

        let hidden = 1u128
            .checked_shl(component_count as u32)
            .ok_or_else(|| "too many temporal components".to_string())?;
        let distinct = 1u128
            .checked_shl(component_count.saturating_sub(1) as u32)
            .ok_or_else(|| "too many temporal components".to_string())?;

        let all_zero = self.reports.values().all(|r| r.changed == 0);
        let licenses = connected && all_zero;

        let full_pair_change = if connected {
            let mut full = BTreeMap::new();
            for i in 0..self.nodes.len() {
                for j in (i + 1)..self.nodes.len() {
                    let a = &self.nodes[i];
                    let b = &self.nodes[j];
                    full.insert(norm(a, b), canonical[a] ^ canonical[b]);
                }
            }
            Some(full)
        } else {
            None
        };

        Ok(TemporalAnalysis {
            capability,
            consistent: true,
            connected,
            component_count,
            hidden_drift_assignments: Some(hidden),
            distinct_full_relation_changes: Some(distinct),
            licenses_relational_baseline_invariance_no_error_model: licenses,
            canonical_node_drift: Some(canonical),
            full_pair_change,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn nodes() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    #[test]
    fn zero_tree_licenses_relational_invariance_in_no_error_model() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 0, "unit").unwrap();
        t.observe("B", "C", 0, "unit").unwrap();
        t.observe("C", "D", 0, "unit").unwrap();

        let a = t.analyze().unwrap();
        assert!(a.consistent);
        assert!(a.connected);
        assert_eq!(a.component_count, 1);
        assert_eq!(a.hidden_drift_assignments, Some(2));
        assert_eq!(a.distinct_full_relation_changes, Some(1));
        assert!(a.licenses_relational_baseline_invariance_no_error_model);
        assert!(a.full_pair_change.unwrap().values().all(|q| *q == 0));
    }

    #[test]
    fn disconnected_zero_audits_do_not_license_full_invariance() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 0, "unit").unwrap();
        t.observe("C", "D", 0, "unit").unwrap();

        let a = t.analyze().unwrap();
        assert!(a.consistent);
        assert!(!a.connected);
        assert_eq!(a.component_count, 2);
        assert_eq!(a.hidden_drift_assignments, Some(4));
        assert_eq!(a.distinct_full_relation_changes, Some(2));
        assert!(!a.licenses_relational_baseline_invariance_no_error_model);
        assert_eq!(a.full_pair_change, None);
    }

    #[test]
    fn one_bad_tree_audit_is_indistinguishable_from_real_drift() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 0, "unit").unwrap();
        t.observe("B", "C", 1, "corrupted_test").unwrap();
        t.observe("C", "D", 0, "unit").unwrap();

        let a = t.analyze().unwrap();
        assert!(a.consistent);
        assert!(a.connected);
        assert!(!a.capability.can_detect_any_single_bad_relation);
        assert!(!a.licenses_relational_baseline_invariance_no_error_model);

        let full = a.full_pair_change.unwrap();
        assert_eq!(full[&norm("A", "B")], 0);
        assert_eq!(full[&norm("B", "C")], 1);
        assert_eq!(full[&norm("C", "D")], 0);
        assert_eq!(full[&norm("A", "D")], 1);
    }

    #[test]
    fn cycle_detects_bad_temporal_audit_as_inconsistency() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 0, "unit").unwrap();
        t.observe("B", "C", 1, "corrupted_test").unwrap();
        t.observe("C", "D", 0, "unit").unwrap();
        t.observe("A", "D", 0, "unit").unwrap();

        let a = t.analyze().unwrap();
        assert!(!a.consistent);
        assert!(a.capability.can_detect_any_single_bad_relation);
        assert!(!a.capability.can_localize_any_single_bad_relation);
        assert!(!a.licenses_relational_baseline_invariance_no_error_model);
        assert_eq!(a.full_pair_change, None);
    }

    #[test]
    fn complete_k4_has_budget1_localization_topology() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        for (a, b, q) in [
            ("A", "B", 0),
            ("A", "C", 0),
            ("A", "D", 0),
            ("B", "C", 1),
            ("B", "D", 0),
            ("C", "D", 0),
        ] {
            t.observe(a, b, q, "unit").unwrap();
        }

        let a = t.analyze().unwrap();
        assert!(!a.consistent);
        assert!(a.capability.can_detect_any_single_bad_relation);
        assert!(a.capability.can_localize_any_single_bad_relation);
    }

    #[test]
    fn refusal_is_not_a_zero_continuity_measurement() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 0, "unit").unwrap();
        t.observe("B", "C", 0, "unit").unwrap();
        t.decline("C", "D").unwrap();

        let a = t.analyze().unwrap();
        assert!(!a.connected);
        assert!(!a.licenses_relational_baseline_invariance_no_error_model);
        assert!(t.refused.contains(&norm("C", "D")));
        assert!(!t.reports.contains_key(&norm("C", "D")));
    }

    #[test]
    fn consistent_nonzero_tree_reconstructs_unobserved_pair_changes() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes()).unwrap();
        t.observe("A", "B", 1, "unit").unwrap();
        t.observe("B", "C", 0, "unit").unwrap();
        t.observe("C", "D", 1, "unit").unwrap();

        let a = t.analyze().unwrap();
        assert!(a.consistent);
        assert!(a.connected);
        let full = a.full_pair_change.unwrap();
        assert_eq!(full[&norm("A", "C")], 1);
        assert_eq!(full[&norm("A", "D")], 0);
        assert_eq!(full[&norm("B", "D")], 1);
    }
}
