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


fn temporal_edge_connectivity_research(
    nodes: &[String],
    edges: &[Pair],
) -> Result<usize, String> {
    if nodes.len() > 12 {
        return Err("exact temporal edge-connectivity limited to <=12 nodes".into());
    }
    if nodes.len() < 2 {
        return Ok(0);
    }

    let mut index = BTreeMap::new();
    for (i, node) in nodes.iter().enumerate() {
        index.insert(node.as_str(), i);
    }

    let full = (1usize << nodes.len()) - 1;
    let mut best = edges.len();

    for subset in 1usize..full {
        let mut cut = 0usize;
        for (a, b) in edges {
            let ia = *index
                .get(a.as_str())
                .ok_or_else(|| "unknown temporal edge node".to_string())?;
            let ib = *index
                .get(b.as_str())
                .ok_or_else(|| "unknown temporal edge node".to_string())?;
            if (((subset >> ia) & 1) ^ ((subset >> ib) & 1)) == 1 {
                cut += 1;
            }
        }
        best = best.min(cut);
    }

    Ok(best)
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum TemporalExplanationState {
    Contradiction,
    ZeroOnly,
    UniqueNonzero,
    Ambiguous,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalDriftCandidate {
    /// Gauge-fixed representative with the first node drift set to zero.
    pub canonical_node_drift: BTreeMap<String, u8>,
    /// Predicted temporal change on the actually audited edges.
    pub observed_edge_change: BTreeMap<Pair, u8>,
    /// Predicted temporal change for every node pair.
    pub full_pair_change: BTreeMap<Pair, u8>,
    /// Audited edges whose reports must be wrong for this candidate.
    pub required_audit_errors: Vec<Pair>,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalQueryChoice {
    pub pair: Pair,
    pub candidates_if_zero: usize,
    pub candidates_if_one: usize,
    pub worst_case_candidates: usize,
    pub total_branch_candidates: usize,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalExplanationSet {
    pub assumed_bad_audit_budget: usize,
    pub state: TemporalExplanationState,
    pub candidates: Vec<TemporalDriftCandidate>,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct TemporalBudgetRights {
    pub assumed_bad_audit_budget: usize,
    pub edge_connectivity: usize,
    pub can_certify_zero_drift_if_observed_zero: bool,
    pub can_recover_arbitrary_drift: bool,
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


    /// Enumerate the full instance-specific temporal explanation set.
    ///
    /// The first node is gauge-fixed to drift 0, so each full relational
    /// drift pattern appears exactly once. This research decoder is capped at
    /// 16 nodes and budget<=8 to avoid accidental combinatorial use as a
    /// production decoder.
    pub fn explanation_set(
        &self,
        assumed_bad_audit_budget: usize,
    ) -> Result<TemporalExplanationSet, String> {
        if self.nodes.len() > 16 {
            return Err("temporal explanation decoder limited to <=16 nodes".into());
        }
        if assumed_bad_audit_budget > 8 {
            return Err("temporal explanation decoder limited to budget<=8".into());
        }
        if self.nodes.is_empty() {
            return Err("temporal explanation decoder requires nodes".into());
        }

        let audited = self.reports.keys().cloned().collect::<Vec<_>>();
        let mut candidates = Vec::new();

        // Global complement is gauge for pair relations. Fix node[0]=0 and
        // enumerate drifts for nodes 1..n-1.
        let variable_nodes = self.nodes.len() - 1;
        let count = 1usize
            .checked_shl(variable_nodes as u32)
            .ok_or_else(|| "too many temporal drift candidates".to_string())?;

        for mask in 0..count {
            let mut drift = BTreeMap::new();
            drift.insert(self.nodes[0].clone(), 0);
            for (offset, node) in self.nodes.iter().skip(1).enumerate() {
                drift.insert(node.clone(), ((mask >> offset) & 1) as u8);
            }

            let mut observed_edge_change = BTreeMap::new();
            let mut required_audit_errors = Vec::new();

            for pair in &audited {
                let predicted = drift[&pair.0] ^ drift[&pair.1];
                observed_edge_change.insert(pair.clone(), predicted);
                if predicted != self.reports[pair].changed {
                    required_audit_errors.push(pair.clone());
                }
            }

            if required_audit_errors.len() > assumed_bad_audit_budget {
                continue;
            }

            let mut full_pair_change = BTreeMap::new();
            for i in 0..self.nodes.len() {
                for j in (i + 1)..self.nodes.len() {
                    let pair = norm(&self.nodes[i], &self.nodes[j]);
                    let q = drift[&self.nodes[i]] ^ drift[&self.nodes[j]];
                    full_pair_change.insert(pair, q);
                }
            }

            candidates.push(TemporalDriftCandidate {
                canonical_node_drift: drift,
                observed_edge_change,
                full_pair_change,
                required_audit_errors,
            });
        }

        let zero_count = candidates
            .iter()
            .filter(|candidate| candidate.full_pair_change.values().all(|q| *q == 0))
            .count();

        let state = match candidates.len() {
            0 => TemporalExplanationState::Contradiction,
            1 if zero_count == 1 => TemporalExplanationState::ZeroOnly,
            1 => TemporalExplanationState::UniqueNonzero,
            _ => TemporalExplanationState::Ambiguous,
        };

        Ok(TemporalExplanationSet {
            assumed_bad_audit_budget,
            state,
            candidates,
        })
    }

    /// Choose the next temporal pair-audit using only the current
    /// explanation geometry.
    ///
    /// For each available unaudited pair, simulate report 0 and report 1 and
    /// choose the pair minimizing:
    ///   1. worst surviving candidate count,
    ///   2. total branch candidate count,
    ///   3. pair name as deterministic tie-break.
    ///
    /// temporarily_unresponsive is scheduling state only. It is not a
    /// refusal and it does not create a temporal report.
    pub fn choose_next_audit(
        &self,
        assumed_bad_audit_budget: usize,
        temporarily_unresponsive: &BTreeSet<Pair>,
    ) -> Result<Option<TemporalQueryChoice>, String> {
        if self.explanation_set(assumed_bad_audit_budget)?.state
            == TemporalExplanationState::Contradiction
        {
            return Ok(None);
        }

        let mut choices = Vec::new();

        for i in 0..self.nodes.len() {
            for j in (i + 1)..self.nodes.len() {
                let pair = norm(&self.nodes[i], &self.nodes[j]);
                if self.reports.contains_key(&pair)
                    || self.refused.contains(&pair)
                    || temporarily_unresponsive.contains(&pair)
                {
                    continue;
                }

                let mut zero = self.clone();
                zero.observe(
                    &pair.0,
                    &pair.1,
                    0,
                    "simulated_query_branch_zero",
                )?;
                let mut one = self.clone();
                one.observe(
                    &pair.0,
                    &pair.1,
                    1,
                    "simulated_query_branch_one",
                )?;

                let c0 = zero
                    .explanation_set(assumed_bad_audit_budget)?
                    .candidates
                    .len();
                let c1 = one
                    .explanation_set(assumed_bad_audit_budget)?
                    .candidates
                    .len();

                choices.push(TemporalQueryChoice {
                    pair,
                    candidates_if_zero: c0,
                    candidates_if_one: c1,
                    worst_case_candidates: c0.max(c1),
                    total_branch_candidates: c0 + c1,
                });
            }
        }

        choices.sort_by(|a, b| {
            (
                a.worst_case_candidates,
                a.total_branch_candidates,
                &a.pair,
            )
                .cmp(&(
                    b.worst_case_candidates,
                    b.total_branch_candidates,
                    &b.pair,
                ))
        });

        Ok(choices.into_iter().next())
    }

    /// Exact small-graph edge connectivity for research claims.
    ///
    /// This is deliberately capped at 12 nodes because it enumerates vertex
    /// bipartitions. The current RustWorld research worlds use four nodes.
    pub fn edge_connectivity_research(&self) -> Result<usize, String> {
        temporal_edge_connectivity_research(&self.nodes, &self.observed_edges())
    }

    /// Structural rights under an explicitly assumed worst-case audit-error
    /// budget. This does not assert that the budget is physically true.
    pub fn budget_rights(
        &self,
        assumed_bad_audit_budget: usize,
    ) -> Result<TemporalBudgetRights, String> {
        let lambda = self.edge_connectivity_research()?;
        Ok(TemporalBudgetRights {
            assumed_bad_audit_budget,
            edge_connectivity: lambda,
            can_certify_zero_drift_if_observed_zero:
                lambda > assumed_bad_audit_budget,
            can_recover_arbitrary_drift:
                lambda > 2 * assumed_bad_audit_budget,
        })
    }

    /// Apply the weaker G22 right to this actual ledger:
    /// all observed temporal reports are zero, and the graph has enough edge
    /// connectivity that <=budget bad audits cannot hide a nonzero drift.
    pub fn licenses_zero_drift_under_error_budget(
        &self,
        assumed_bad_audit_budget: usize,
    ) -> Result<bool, String> {
        if self.reports.values().any(|report| report.changed != 0) {
            return Ok(false);
        }
        let rights = self.budget_rights(assumed_bad_audit_budget)?;
        Ok(rights.can_certify_zero_drift_if_observed_zero)
    }

    /// Stronger G22 topology right: arbitrary relational drift can be
    /// uniquely recovered under the assumed audit-error budget.
    pub fn can_recover_arbitrary_drift_under_error_budget(
        &self,
        assumed_bad_audit_budget: usize,
    ) -> Result<bool, String> {
        Ok(self
            .budget_rights(assumed_bad_audit_budget)?
            .can_recover_arbitrary_drift)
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


#[cfg(test)]
mod g22_budget_right_tests {
    use super::*;

    fn ns4() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn add_zero_edges(
        ledger: &mut TemporalContinuityLedger,
        edges: &[(&str, &str)],
    ) {
        for (a, b) in edges {
            ledger.observe(a, b, 0, "g22_unit").unwrap();
        }
    }

    #[test]
    fn p4_cannot_certify_zero_drift_against_one_bad_audit() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", ns4()).unwrap();
        add_zero_edges(&mut t, &[("A","B"),("B","C"),("C","D")]);

        let rights = t.budget_rights(1).unwrap();
        assert_eq!(rights.edge_connectivity, 1);
        assert!(!rights.can_certify_zero_drift_if_observed_zero);
        assert!(!rights.can_recover_arbitrary_drift);
        assert!(!t.licenses_zero_drift_under_error_budget(1).unwrap());
    }

    #[test]
    fn c4_certifies_zero_but_cannot_recover_arbitrary_drift_at_budget1() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", ns4()).unwrap();
        add_zero_edges(
            &mut t,
            &[("A","B"),("B","C"),("C","D"),("D","A")],
        );

        let rights = t.budget_rights(1).unwrap();
        assert_eq!(rights.edge_connectivity, 2);
        assert!(rights.can_certify_zero_drift_if_observed_zero);
        assert!(!rights.can_recover_arbitrary_drift);
        assert!(t.licenses_zero_drift_under_error_budget(1).unwrap());
        assert!(!t.can_recover_arbitrary_drift_under_error_budget(1).unwrap());
    }

    #[test]
    fn k4_separates_budget1_and_budget2_recovery_rights() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", ns4()).unwrap();
        add_zero_edges(
            &mut t,
            &[
                ("A","B"),("A","C"),("A","D"),
                ("B","C"),("B","D"),("C","D"),
            ],
        );

        let b1 = t.budget_rights(1).unwrap();
        assert_eq!(b1.edge_connectivity, 3);
        assert!(b1.can_certify_zero_drift_if_observed_zero);
        assert!(b1.can_recover_arbitrary_drift);

        let b2 = t.budget_rights(2).unwrap();
        assert!(b2.can_certify_zero_drift_if_observed_zero);
        assert!(!b2.can_recover_arbitrary_drift);
    }

    #[test]
    fn nonzero_report_never_licenses_zero_drift_even_with_strong_topology() {
        let mut t = TemporalContinuityLedger::new("e0", "e1", ns4()).unwrap();
        for (a,b,q) in [
            ("A","B",1),("A","C",1),("A","D",1),
            ("B","C",0),("B","D",0),("C","D",0),
        ] {
            t.observe(a,b,q,"g22_unit").unwrap();
        }

        assert!(t.budget_rights(1).unwrap().can_recover_arbitrary_drift);
        assert!(!t.licenses_zero_drift_under_error_budget(1).unwrap());
    }

    #[test]
    fn k6_recovers_arbitrary_drift_under_budget2() {
        let nodes = ["A","B","C","D","E","F"]
            .into_iter()
            .map(str::to_string)
            .collect::<Vec<_>>();
        let mut t = TemporalContinuityLedger::new("e0", "e1", nodes.clone()).unwrap();

        for i in 0..nodes.len() {
            for j in (i+1)..nodes.len() {
                t.observe(&nodes[i],&nodes[j],0,"g22_unit").unwrap();
            }
        }

        let rights = t.budget_rights(2).unwrap();
        assert_eq!(rights.edge_connectivity, 5);
        assert!(rights.can_certify_zero_drift_if_observed_zero);
        assert!(rights.can_recover_arbitrary_drift);
    }
}


#[cfg(test)]
mod g23_explanation_set_tests {
    use super::*;

    fn ns4() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn ledger_with_reports(
        edges: &[(&str, &str, u8)],
    ) -> TemporalContinuityLedger {
        let mut t = TemporalContinuityLedger::new("e0", "e1", ns4()).unwrap();
        for (a, b, q) in edges {
            t.observe(a, b, *q, "g23_unit").unwrap();
        }
        t
    }

    #[test]
    fn k4_one_observed_one_is_zero_only_at_budget1() {
        let t = ledger_with_reports(&[
            ("A","B",1),
            ("A","C",0),
            ("A","D",0),
            ("B","C",0),
            ("B","D",0),
            ("C","D",0),
        ]);

        let e = t.explanation_set(1).unwrap();
        assert_eq!(e.state, TemporalExplanationState::ZeroOnly);
        assert_eq!(e.candidates.len(), 1);
        let c = &e.candidates[0];
        assert!(c.full_pair_change.values().all(|q| *q == 0));
        assert_eq!(c.required_audit_errors, vec![norm("A","B")]);
    }

    #[test]
    fn c4_same_one_bit_form_is_ambiguous_at_budget1() {
        let t = ledger_with_reports(&[
            ("A","B",1),
            ("B","C",0),
            ("C","D",0),
            ("D","A",0),
        ]);

        let e = t.explanation_set(1).unwrap();
        assert_eq!(e.state, TemporalExplanationState::Ambiguous);
        assert_eq!(e.candidates.len(), 4);
        assert!(e.candidates.iter().any(|candidate|
            candidate.full_pair_change.values().all(|q| *q == 0)));
    }

    #[test]
    fn relaxing_k4_budget_can_turn_unique_zero_into_ambiguity() {
        let t = ledger_with_reports(&[
            ("A","B",1),
            ("A","C",0),
            ("A","D",0),
            ("B","C",0),
            ("B","D",0),
            ("C","D",0),
        ]);

        let e1 = t.explanation_set(1).unwrap();
        let e2 = t.explanation_set(2).unwrap();

        assert_eq!(e1.state, TemporalExplanationState::ZeroOnly);
        assert_eq!(e1.candidates.len(), 1);
        assert_eq!(e2.state, TemporalExplanationState::Ambiguous);
        assert!(e2.candidates.len() > e1.candidates.len());
    }

    #[test]
    fn k4_budget1_can_report_contradiction_instead_of_force_fitting() {
        // K4 edge order in the Python theorem:
        // AB, AC, AD, BC, BD, CD. Mask 0b001011 = AB+AC+BC is the
        // exact-two-only syndrome class and has distance 2 from the cut code.
        let t = ledger_with_reports(&[
            ("A","B",1),
            ("A","C",1),
            ("A","D",0),
            ("B","C",1),
            ("B","D",0),
            ("C","D",0),
        ]);

        let e1 = t.explanation_set(1).unwrap();
        assert_eq!(e1.state, TemporalExplanationState::Contradiction);
        assert!(e1.candidates.is_empty());

        let e2 = t.explanation_set(2).unwrap();
        assert_eq!(e2.state, TemporalExplanationState::Ambiguous);
        assert!(!e2.candidates.is_empty());
    }

    #[test]
    fn candidate_representation_is_pair_named_not_edge_order_dependent() {
        let t = ledger_with_reports(&[
            ("A","B",1),
            ("B","C",1),
            ("C","D",0),
        ]);

        let e = t.explanation_set(0).unwrap();
        assert_eq!(e.state, TemporalExplanationState::UniqueNonzero);
        assert_eq!(e.candidates.len(), 1);
        let c = &e.candidates[0];

        assert_eq!(c.canonical_node_drift["A"], 0);
        assert_eq!(c.full_pair_change[&norm("A","B")], 1);
        assert_eq!(c.full_pair_change[&norm("A","C")], 0);
        assert_eq!(c.full_pair_change[&norm("A","D")], 0);
        assert!(c.required_audit_errors.is_empty());
    }
}


#[cfg(test)]
mod g27_active_query_tests {
    use super::*;

    fn ns4() -> Vec<String> {
        ["A","B","C","D"].into_iter().map(str::to_string).collect()
    }

    #[test]
    fn query_choice_is_deterministic_and_truth_free() {
        let t=TemporalContinuityLedger::new("e0","e1",ns4()).unwrap();
        let none=BTreeSet::new();
        let first=t.choose_next_audit(1,&none).unwrap().unwrap();
        let second=t.choose_next_audit(1,&none).unwrap().unwrap();
        assert_eq!(first,second);
        assert_eq!(first.pair,norm("A","B"));
        assert_eq!(first.candidates_if_zero,8);
        assert_eq!(first.candidates_if_one,8);
    }

    #[test]
    fn uniqueness_does_not_stop_query_when_unaudited_pair_remains() {
        let mut t=TemporalContinuityLedger::new("e0","e1",ns4()).unwrap();
        for (a,b,q) in [
            ("A","B",0),("A","C",0),("A","D",0),
            ("B","C",0),("B","D",0),
        ] {
            t.observe(a,b,q,"g27_unit").unwrap();
        }

        let e=t.explanation_set(1).unwrap();
        assert!(matches!(
            e.state,
            TemporalExplanationState::ZeroOnly |
            TemporalExplanationState::UniqueNonzero
        ));

        let next=t.choose_next_audit(1,&BTreeSet::new()).unwrap().unwrap();
        assert_eq!(next.pair,norm("C","D"));
    }

    #[test]
    fn contradiction_stops_further_query() {
        let mut t=TemporalContinuityLedger::new("e0","e1",ns4()).unwrap();
        for (a,b,q) in [
            ("A","B",1),("A","C",1),("A","D",0),
            ("B","C",1),("B","D",0),("C","D",0),
        ] {
            t.observe(a,b,q,"g27_unit").unwrap();
        }
        assert_eq!(
            t.explanation_set(1).unwrap().state,
            TemporalExplanationState::Contradiction
        );
        assert_eq!(
            t.choose_next_audit(1,&BTreeSet::new()).unwrap(),
            None
        );
    }

    #[test]
    fn temporary_unresponsive_changes_scheduling_without_refusal() {
        let t=TemporalContinuityLedger::new("e0","e1",ns4()).unwrap();
        let first=t.choose_next_audit(1,&BTreeSet::new()).unwrap().unwrap();

        let cooldown=BTreeSet::from([first.pair.clone()]);
        let alternate=t.choose_next_audit(1,&cooldown).unwrap().unwrap();
        assert_ne!(alternate.pair,first.pair);
        assert!(!t.refused.contains(&first.pair));
        assert!(!t.reports.contains_key(&first.pair));

        let after=t.choose_next_audit(1,&BTreeSet::new()).unwrap().unwrap();
        assert_eq!(after.pair,first.pair);
    }
}
