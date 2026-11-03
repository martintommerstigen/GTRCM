//! Andreas G13 integration: probe-relative, epoch-bounded analog relations.
//!
//! This module does NOT change G1-G7 world laws. It is an isolated research
//! component that can later be wired into an opt-in inquiry path.
//!
//! Model contract:
//! - a simultaneous same-event audit across all nodes for one probe family
//!   identifies only relative binary relations;
//! - no external truth label is required;
//! - relations are family-specific and epoch-bounded;
//! - a later re-audit may replace one family's relation without touching
//!   another family's current epoch;
//! - changed-node attribution is only identifiable up to global complement.
//!
//! REP/DEM only. Fixed binary orientation within an epoch is an explicit
//! represented assumption, not a physical law.

use std::collections::{BTreeMap, BTreeSet};

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct AnalogyEpoch {
    pub family: String,
    pub epoch_id: u64,
    pub audit_event_id: String,
    pub reference: String,
    pub relation_to_reference: BTreeMap<String, u8>,
    pub provenance: String,
}

impl AnalogyEpoch {
    pub fn predict_from_reference(&self, reference_report: u8, node: &str) -> Option<u8> {
        self.relation_to_reference
            .get(node)
            .map(|relation| reference_report ^ relation)
    }
}

#[derive(Clone, Debug, PartialEq, Eq, Default)]
pub struct AnalogyLedger {
    pub nodes: Vec<String>,
    pub current: BTreeMap<String, AnalogyEpoch>,
    pub history: Vec<AnalogyEpoch>,
    next_epoch: BTreeMap<String, u64>,
}

impl AnalogyLedger {
    pub fn new<I, S>(nodes: I) -> Result<Self, String>
    where
        I: IntoIterator<Item = S>,
        S: Into<String>,
    {
        let nodes = nodes.into_iter().map(Into::into).collect::<Vec<_>>();
        if nodes.len() < 2 {
            return Err("at least two nodes required".into());
        }
        let unique = nodes.iter().collect::<BTreeSet<_>>();
        if unique.len() != nodes.len() {
            return Err("duplicate node".into());
        }
        Ok(Self {
            nodes,
            current: BTreeMap::new(),
            history: Vec::new(),
            next_epoch: BTreeMap::new(),
        })
    }

    pub fn ingest_full_audit(
        &mut self,
        family: &str,
        event_id: &str,
        reports: &BTreeMap<String, u8>,
        provenance: &str,
    ) -> Result<AnalogyEpoch, String> {
        if family.is_empty() || event_id.is_empty() || provenance.is_empty() {
            return Err("family, event_id and provenance required".into());
        }
        if reports.len() != self.nodes.len() {
            return Err("full-node audit required".into());
        }
        for node in &self.nodes {
            match reports.get(node) {
                Some(0 | 1) => {}
                Some(_) => return Err("binary reports required".into()),
                None => return Err("missing node report".into()),
            }
        }

        let reference = self.nodes[0].clone();
        let reference_report = reports[&reference];
        let mut relation_to_reference = BTreeMap::new();
        for node in &self.nodes {
            relation_to_reference.insert(
                node.clone(),
                reference_report ^ reports[node],
            );
        }

        let epoch_id = *self.next_epoch.get(family).unwrap_or(&0);
        self.next_epoch.insert(family.to_string(), epoch_id + 1);

        let epoch = AnalogyEpoch {
            family: family.to_string(),
            epoch_id,
            audit_event_id: event_id.to_string(),
            reference,
            relation_to_reference,
            provenance: provenance.to_string(),
        };
        self.current.insert(family.to_string(), epoch.clone());
        self.history.push(epoch.clone());
        Ok(epoch)
    }

    pub fn ingest_tagged_reports(
        &mut self,
        family: &str,
        tagged: &BTreeMap<String, (String, u8)>,
        provenance: &str,
    ) -> Result<AnalogyEpoch, String> {
        if tagged.len() != self.nodes.len() {
            return Err("full-node audit required".into());
        }
        let mut event_ids = BTreeSet::new();
        let mut reports = BTreeMap::new();
        for node in &self.nodes {
            let (event_id, value) = tagged
                .get(node)
                .ok_or_else(|| "missing node report".to_string())?;
            event_ids.insert(event_id.clone());
            reports.insert(node.clone(), *value);
        }
        if event_ids.len() != 1 {
            return Err("mismatched event ids cannot define analogy".into());
        }
        let event_id = event_ids.into_iter().next().unwrap();
        self.ingest_full_audit(family, &event_id, &reports, provenance)
    }

    pub fn predict_from_reference(
        &self,
        family: &str,
        reference_report: u8,
    ) -> Result<BTreeMap<String, u8>, String> {
        if reference_report > 1 {
            return Err("binary report required".into());
        }
        let epoch = self
            .current
            .get(family)
            .ok_or_else(|| "no live analogy epoch".to_string())?;

        let mut out = BTreeMap::new();
        for node in &self.nodes {
            let value = epoch
                .predict_from_reference(reference_report, node)
                .ok_or_else(|| "missing relation".to_string())?;
            out.insert(node.clone(), value);
        }
        Ok(out)
    }

    pub fn relation_vector(&self, family: &str) -> Option<Vec<u8>> {
        let epoch = self.current.get(family)?;
        Some(
            self.nodes
                .iter()
                .map(|node| epoch.relation_to_reference[node])
                .collect(),
        )
    }
}

pub fn drift_masks(
    nodes: &[String],
    before: &[u8],
    after: &[u8],
) -> Result<(Vec<String>, Vec<String>), String> {
    if nodes.len() != before.len() || before.len() != after.len() {
        return Err("length mismatch".into());
    }
    if before.iter().chain(after).any(|x| *x > 1) {
        return Err("binary relation required".into());
    }

    let delta = before
        .iter()
        .zip(after)
        .map(|(a, b)| a ^ b)
        .collect::<Vec<_>>();

    let first = nodes
        .iter()
        .zip(&delta)
        .filter_map(|(node, bit)| if *bit == 1 { Some(node.clone()) } else { None })
        .collect::<Vec<_>>();

    let second = nodes
        .iter()
        .zip(&delta)
        .filter_map(|(node, bit)| if *bit == 0 { Some(node.clone()) } else { None })
        .collect::<Vec<_>>();

    Ok((first, second))
}


#[derive(Clone, Debug, PartialEq, Eq)]
pub struct AuditCapability {
    pub connected: bool,
    pub can_transfer: bool,
    pub can_detect_any_single_bad_relation: bool,
    pub can_localize_any_single_bad_relation: bool,
}

fn connected_with_removed_edges(
    nodes: &[String],
    edges: &[(String, String)],
    removed: &BTreeSet<usize>,
) -> bool {
    if nodes.is_empty() {
        return true;
    }

    let mut adjacency: BTreeMap<&str, Vec<&str>> = BTreeMap::new();
    for node in nodes {
        adjacency.entry(node.as_str()).or_default();
    }

    for (i, (a, b)) in edges.iter().enumerate() {
        if removed.contains(&i) {
            continue;
        }
        adjacency.entry(a.as_str()).or_default().push(b.as_str());
        adjacency.entry(b.as_str()).or_default().push(a.as_str());
    }

    let start = nodes[0].as_str();
    let mut seen = BTreeSet::new();
    let mut stack = vec![start];
    seen.insert(start);

    while let Some(node) = stack.pop() {
        if let Some(next) = adjacency.get(node) {
            for neighbor in next {
                if seen.insert(*neighbor) {
                    stack.push(*neighbor);
                }
            }
        }
    }

    seen.len() == nodes.len()
}

/// Classify a simple undirected pair-audit graph for the binary analogy model.
///
/// - connected: relations can be transported along paths;
/// - remains connected after removal of any one edge: every single corrupt
///   relation creates a detectable cycle inconsistency;
/// - remains connected after removal of any two edges: single corrupt
///   relations have unique relational syndromes and can be localized.
///
/// This is a finite graph contract, not source authentication.
pub fn audit_capability(
    nodes: &[String],
    edges: &[(String, String)],
) -> Result<AuditCapability, String> {
    if nodes.len() < 2 {
        return Err("at least two nodes required".into());
    }

    let node_set = nodes.iter().cloned().collect::<BTreeSet<_>>();
    if node_set.len() != nodes.len() {
        return Err("duplicate node".into());
    }

    let mut normalized = BTreeSet::new();
    for (a, b) in edges {
        if a == b {
            return Err("self edge not allowed".into());
        }
        if !node_set.contains(a) || !node_set.contains(b) {
            return Err("edge references unknown node".into());
        }
        let pair = if a < b {
            (a.clone(), b.clone())
        } else {
            (b.clone(), a.clone())
        };
        if !normalized.insert(pair) {
            return Err("duplicate edge".into());
        }
    }

    let none = BTreeSet::new();
    let is_connected = connected_with_removed_edges(nodes, edges, &none);
    if !is_connected {
        return Ok(AuditCapability {
            connected: false,
            can_transfer: false,
            can_detect_any_single_bad_relation: false,
            can_localize_any_single_bad_relation: false,
        });
    }

    let mut survives_every_one = true;
    for i in 0..edges.len() {
        let removed = [i].into_iter().collect::<BTreeSet<_>>();
        if !connected_with_removed_edges(nodes, edges, &removed) {
            survives_every_one = false;
            break;
        }
    }

    let mut survives_every_two = survives_every_one;
    if survives_every_two {
        'pairs: for i in 0..edges.len() {
            for j in (i + 1)..edges.len() {
                let removed = [i, j].into_iter().collect::<BTreeSet<_>>();
                if !connected_with_removed_edges(nodes, edges, &removed) {
                    survives_every_two = false;
                    break 'pairs;
                }
            }
        }
    }

    Ok(AuditCapability {
        connected: true,
        can_transfer: true,
        can_detect_any_single_bad_relation: survives_every_one,
        can_localize_any_single_bad_relation: survives_every_two,
    })
}


#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum AuditTarget {
    Transfer,
    DetectOneBadRelation,
    LocalizeOneBadRelation,
}

fn capability_meets(capability: &AuditCapability, target: AuditTarget) -> bool {
    match target {
        AuditTarget::Transfer => capability.can_transfer,
        AuditTarget::DetectOneBadRelation => {
            capability.can_detect_any_single_bad_relation
        }
        AuditTarget::LocalizeOneBadRelation => {
            capability.can_localize_any_single_bad_relation
        }
    }
}

fn normalized_pair(a: &str, b: &str) -> (String, String) {
    if a < b {
        (a.to_string(), b.to_string())
    } else {
        (b.to_string(), a.to_string())
    }
}

fn choose_k<T: Clone>(
    items: &[T],
    k: usize,
    start: usize,
    current: &mut Vec<T>,
    out: &mut Vec<Vec<T>>,
) {
    if current.len() == k {
        out.push(current.clone());
        return;
    }
    let need = k - current.len();
    if items.len().saturating_sub(start) < need {
        return;
    }
    for i in start..items.len() {
        current.push(items[i].clone());
        choose_k(items, k, i + 1, current, out);
        current.pop();
    }
}

/// Exact minimum-cardinality audit-edge planner for small research graphs.
///
/// This is intentionally capped at eight nodes because it enumerates missing
/// edge subsets. It is a laboratory planner, not a production network
/// optimizer.
///
/// A forbidden edge represents a Skin refusal or unavailable relationship.
/// It is never silently reintroduced as if an audit had occurred.
pub fn minimal_audit_upgrade_plan(
    nodes: &[String],
    edges: &[(String, String)],
    target: AuditTarget,
    forbidden: &BTreeSet<(String, String)>,
) -> Result<Option<Vec<(String, String)>>, String> {
    if nodes.len() > 8 {
        return Err("exact audit planner limited to at most 8 nodes".into());
    }

    let current = audit_capability(nodes, edges)?;
    if capability_meets(&current, target) {
        return Ok(Some(Vec::new()));
    }

    let node_set = nodes.iter().cloned().collect::<BTreeSet<_>>();
    if node_set.len() != nodes.len() {
        return Err("duplicate node".into());
    }

    let present = edges
        .iter()
        .map(|(a, b)| normalized_pair(a, b))
        .collect::<BTreeSet<_>>();

    let forbidden = forbidden
        .iter()
        .map(|(a, b)| normalized_pair(a, b))
        .collect::<BTreeSet<_>>();

    let mut candidates = Vec::new();
    for i in 0..nodes.len() {
        for j in (i + 1)..nodes.len() {
            let pair = normalized_pair(&nodes[i], &nodes[j]);
            if !present.contains(&pair) && !forbidden.contains(&pair) {
                candidates.push(pair);
            }
        }
    }
    candidates.sort();

    for k in 1..=candidates.len() {
        let mut combos = Vec::new();
        choose_k(&candidates, k, 0, &mut Vec::new(), &mut combos);

        for addition in combos {
            let mut upgraded = edges.to_vec();
            upgraded.extend(addition.clone());
            let capability = audit_capability(nodes, &upgraded)?;
            if capability_meets(&capability, target) {
                return Ok(Some(addition));
            }
        }
    }

    Ok(None)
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

    fn reports(values: [u8; 4]) -> BTreeMap<String, u8> {
        nodes().into_iter().zip(values).collect()
    }

    #[test]
    fn probe_family_epochs_are_independent_and_correctable() {
        let mut ledger = AnalogyLedger::new(nodes()).unwrap();

        let p0 = ledger
            .ingest_full_audit(
                "P",
                "p0",
                &reports([0, 1, 0, 1]),
                "synthetic-calibration",
            )
            .unwrap();

        let q0 = ledger
            .ingest_full_audit(
                "Q",
                "q0",
                &reports([1, 1, 0, 0]),
                "synthetic-calibration",
            )
            .unwrap();

        assert_eq!(p0.epoch_id, 0);
        assert_eq!(q0.epoch_id, 0);

        let pred_p = ledger.predict_from_reference("P", 1).unwrap();
        assert_eq!(pred_p, reports([1, 0, 1, 0]));

        let old_q = ledger.current["Q"].clone();
        let p1 = ledger
            .ingest_full_audit(
                "P",
                "p1",
                &reports([1, 0, 0, 0]),
                "synthetic-reaudit",
            )
            .unwrap();

        assert_eq!(p1.epoch_id, 1);
        assert_eq!(ledger.current["Q"], old_q);
        assert_eq!(ledger.history.len(), 3);

        let pred_p2 = ledger.predict_from_reference("P", 0).unwrap();
        assert_eq!(pred_p2, reports([0, 1, 1, 1]));

        let pred_q = ledger.predict_from_reference("Q", 0).unwrap();
        assert_eq!(pred_q, reports([0, 0, 1, 1]));
    }

    #[test]
    fn event_identity_is_part_of_the_analogy_provenance() {
        let mut ledger = AnalogyLedger::new(nodes()).unwrap();
        let mut tagged = BTreeMap::new();
        tagged.insert("A".into(), ("e1".into(), 0));
        tagged.insert("B".into(), ("e2".into(), 1));
        tagged.insert("C".into(), ("e1".into(), 0));
        tagged.insert("D".into(), ("e1".into(), 0));

        let before = ledger.clone();
        assert!(ledger
            .ingest_tagged_reports("P", &tagged, "synthetic")
            .is_err());
        assert_eq!(ledger, before);

        tagged.insert("B".into(), ("e1".into(), 1));
        assert!(ledger
            .ingest_tagged_reports("P", &tagged, "synthetic")
            .is_ok());
    }

    #[test]
    fn changed_side_is_only_identified_up_to_complement() {
        let ns = nodes();
        let before = vec![0, 0, 0, 0];
        let after = vec![0, 0, 1, 0];
        let (a, b) = drift_masks(&ns, &before, &after).unwrap();

        let sa = a.into_iter().collect::<BTreeSet<_>>();
        let sb = b.into_iter().collect::<BTreeSet<_>>();

        let expected_small = ["C".to_string()].into_iter().collect::<BTreeSet<_>>();
        let expected_large = ["A", "B", "D"]
            .into_iter()
            .map(str::to_string)
            .collect::<BTreeSet<_>>();

        assert_eq!(
            BTreeSet::from([sa, sb]),
            BTreeSet::from([expected_small, expected_large])
        );
    }

    #[test]
    fn global_flip_preserves_relative_transfer() {
        let mut ledger = AnalogyLedger::new(nodes()).unwrap();

        ledger
            .ingest_full_audit(
                "P",
                "before",
                &reports([0, 1, 0, 1]),
                "synthetic",
            )
            .unwrap();
        let before = ledger.relation_vector("P").unwrap();

        ledger
            .ingest_full_audit(
                "P",
                "after",
                &reports([1, 0, 1, 0]),
                "synthetic-global-flip",
            )
            .unwrap();
        let after = ledger.relation_vector("P").unwrap();

        assert_eq!(before, after);

        assert_eq!(
            ledger.predict_from_reference("P", 1).unwrap(),
            reports([1, 0, 1, 0])
        );
    }
}

#[cfg(test)]
mod topology_tests {
    use super::*;

    fn ns() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn es(pairs: &[(&str, &str)]) -> Vec<(String, String)> {
        pairs
            .iter()
            .map(|(a, b)| (a.to_string(), b.to_string()))
            .collect()
    }

    #[test]
    fn tree_transfers_but_cannot_detect_one_bad_relation() {
        let c = audit_capability(
            &ns(),
            &es(&[("A", "B"), ("B", "C"), ("C", "D")]),
        )
        .unwrap();
        assert_eq!(
            c,
            AuditCapability {
                connected: true,
                can_transfer: true,
                can_detect_any_single_bad_relation: false,
                can_localize_any_single_bad_relation: false,
            }
        );
    }

    #[test]
    fn cycle_detects_but_cannot_localize_one_bad_relation() {
        let c = audit_capability(
            &ns(),
            &es(&[
                ("A", "B"),
                ("B", "C"),
                ("C", "D"),
                ("D", "A"),
            ]),
        )
        .unwrap();
        assert_eq!(
            c,
            AuditCapability {
                connected: true,
                can_transfer: true,
                can_detect_any_single_bad_relation: true,
                can_localize_any_single_bad_relation: false,
            }
        );
    }

    #[test]
    fn k4_can_localize_any_single_bad_relation() {
        let c = audit_capability(
            &ns(),
            &es(&[
                ("A", "B"),
                ("A", "C"),
                ("A", "D"),
                ("B", "C"),
                ("B", "D"),
                ("C", "D"),
            ]),
        )
        .unwrap();
        assert_eq!(
            c,
            AuditCapability {
                connected: true,
                can_transfer: true,
                can_detect_any_single_bad_relation: true,
                can_localize_any_single_bad_relation: true,
            }
        );
    }
}

#[cfg(test)]
mod planner_tests {
    use super::*;

    fn ns() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn es(pairs: &[(&str, &str)]) -> Vec<(String, String)> {
        pairs
            .iter()
            .map(|(a, b)| normalized_pair(a, b))
            .collect()
    }

    #[test]
    fn p4_to_detection_needs_one_specific_edge() {
        let plan = minimal_audit_upgrade_plan(
            &ns(),
            &es(&[("A", "B"), ("B", "C"), ("C", "D")]),
            AuditTarget::DetectOneBadRelation,
            &BTreeSet::new(),
        )
        .unwrap()
        .unwrap();

        assert_eq!(plan, es(&[("A", "D")]));
    }

    #[test]
    fn refusal_replans_instead_of_fabricating_audit() {
        let forbidden = es(&[("A", "D")])
            .into_iter()
            .collect::<BTreeSet<_>>();

        let plan = minimal_audit_upgrade_plan(
            &ns(),
            &es(&[("A", "B"), ("B", "C"), ("C", "D")]),
            AuditTarget::DetectOneBadRelation,
            &forbidden,
        )
        .unwrap()
        .unwrap();

        assert_eq!(plan, es(&[("A", "C"), ("B", "D")]));
        assert!(!plan.iter().any(|edge| forbidden.contains(edge)));
    }

    #[test]
    fn c4_to_localization_needs_both_diagonals() {
        let plan = minimal_audit_upgrade_plan(
            &ns(),
            &es(&[
                ("A", "B"),
                ("B", "C"),
                ("C", "D"),
                ("D", "A"),
            ]),
            AuditTarget::LocalizeOneBadRelation,
            &BTreeSet::new(),
        )
        .unwrap()
        .unwrap();

        assert_eq!(plan, es(&[("A", "C"), ("B", "D")]));
    }

    #[test]
    fn three_nodes_cannot_localize_one_bad_edge_in_simple_graph() {
        let nodes = ["A", "B", "C"]
            .into_iter()
            .map(str::to_string)
            .collect::<Vec<_>>();

        let plan = minimal_audit_upgrade_plan(
            &nodes,
            &es(&[("A", "B"), ("B", "C"), ("A", "C")]),
            AuditTarget::LocalizeOneBadRelation,
            &BTreeSet::new(),
        )
        .unwrap();

        assert_eq!(plan, None);
    }
}


/// Validate represented pair relations and test whether one binary node
/// orientation assignment can satisfy them all.
///
/// An inconsistent cycle is preserved as a conflict at the World layer; it
/// must not be used as a basis for counterfactual transfer.
pub fn pair_graph_consistent(
    nodes: &[String],
    relations: &BTreeMap<(String, String), u8>,
) -> Result<bool, String> {
    let node_set = nodes.iter().cloned().collect::<BTreeSet<_>>();
    if node_set.len() != nodes.len() {
        return Err("duplicate node".into());
    }

    let mut adjacency: BTreeMap<String, Vec<(String, u8)>> = BTreeMap::new();
    for node in nodes {
        adjacency.entry(node.clone()).or_default();
    }

    for ((a, b), relation) in relations {
        if a == b {
            return Err("self relation not allowed".into());
        }
        if *relation > 1 {
            return Err("binary pair relation required".into());
        }
        if !node_set.contains(a) || !node_set.contains(b) {
            return Err("pair relation references unknown node".into());
        }
        if normalized_pair(a, b) != (a.clone(), b.clone()) {
            return Err("pair relation key must be normalized".into());
        }
        adjacency
            .entry(a.clone())
            .or_default()
            .push((b.clone(), *relation));
        adjacency
            .entry(b.clone())
            .or_default()
            .push((a.clone(), *relation));
    }

    let mut value: BTreeMap<String, u8> = BTreeMap::new();
    for root in nodes {
        if value.contains_key(root) {
            continue;
        }
        value.insert(root.clone(), 0);
        let mut stack = vec![root.clone()];

        while let Some(u) = stack.pop() {
            let vu = value[&u];
            for (v, relation) in adjacency.get(&u).into_iter().flatten() {
                let required = vu ^ *relation;
                match value.get(v) {
                    Some(existing) if *existing != required => return Ok(false),
                    Some(_) => {}
                    None => {
                        value.insert(v.clone(), required);
                        stack.push(v.clone());
                    }
                }
            }
        }
    }
    Ok(true)
}

/// Transfer one observed binary report through a consistent represented
/// pair-analogy graph. Returns None when target is disconnected.
///
/// The returned value is inference, never a new observation.
pub fn pair_transfer(
    nodes: &[String],
    relations: &BTreeMap<(String, String), u8>,
    reference: &str,
    reference_report: u8,
    target: &str,
) -> Result<Option<u8>, String> {
    if reference_report > 1 {
        return Err("binary reference report required".into());
    }
    if !nodes.iter().any(|n| n == reference) || !nodes.iter().any(|n| n == target) {
        return Err("unknown reference or target node".into());
    }
    if !pair_graph_consistent(nodes, relations)? {
        return Err("analogy graph is inconsistent".into());
    }

    if reference == target {
        return Ok(Some(reference_report));
    }

    let mut adjacency: BTreeMap<String, Vec<(String, u8)>> = BTreeMap::new();
    for node in nodes {
        adjacency.entry(node.clone()).or_default();
    }
    for ((a, b), relation) in relations {
        adjacency
            .entry(a.clone())
            .or_default()
            .push((b.clone(), *relation));
        adjacency
            .entry(b.clone())
            .or_default()
            .push((a.clone(), *relation));
    }

    let mut relative: BTreeMap<String, u8> = BTreeMap::new();
    relative.insert(reference.to_string(), 0);
    let mut stack = vec![reference.to_string()];

    while let Some(u) = stack.pop() {
        let ru = relative[&u];
        for (v, edge_relation) in adjacency.get(&u).into_iter().flatten() {
            if !relative.contains_key(v) {
                relative.insert(v.clone(), ru ^ *edge_relation);
                stack.push(v.clone());
            }
        }
    }

    Ok(relative
        .get(target)
        .map(|relative_to_reference| reference_report ^ *relative_to_reference))
}

#[cfg(test)]
mod pair_relation_tests {
    use super::*;

    fn ns() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    #[test]
    fn consistent_path_transfers_relative_report() {
        let mut relations = BTreeMap::new();
        relations.insert(("A".into(), "B".into()), 1);
        relations.insert(("B".into(), "C".into()), 0);
        assert!(pair_graph_consistent(&ns(), &relations).unwrap());
        assert_eq!(
            pair_transfer(&ns(), &relations, "A", 1, "C").unwrap(),
            Some(0)
        );
        assert_eq!(
            pair_transfer(&ns(), &relations, "A", 1, "D").unwrap(),
            None
        );
    }

    #[test]
    fn contradictory_cycle_blocks_transfer_without_assigning_blame() {
        let mut relations = BTreeMap::new();
        relations.insert(("A".into(), "B".into()), 0);
        relations.insert(("B".into(), "C".into()), 0);
        relations.insert(("A".into(), "C".into()), 1);
        assert!(!pair_graph_consistent(&ns(), &relations).unwrap());
        assert!(pair_transfer(&ns(), &relations, "A", 0, "C").is_err());
    }
}


/// Under the explicit model "exactly one stored pair relation is corrupted",
/// return the uniquely localizable bad edge.
///
/// This function refuses to localize unless the *topology* has the G14
/// localization right. A consistent graph has no detected bad relation. If
/// zero or multiple single-edge flips restore consistency, the result remains
/// unresolved.
pub fn localize_single_bad_relation(
    nodes: &[String],
    relations: &BTreeMap<(String, String), u8>,
) -> Result<Option<(String, String)>, String> {
    let edges = relations.keys().cloned().collect::<Vec<_>>();
    let capability = audit_capability(nodes, &edges)?;
    if !capability.can_localize_any_single_bad_relation {
        return Ok(None);
    }
    if pair_graph_consistent(nodes, relations)? {
        return Ok(None);
    }

    let mut candidates = Vec::new();
    for edge in relations.keys() {
        let mut repaired = relations.clone();
        let value = repaired[edge];
        repaired.insert(edge.clone(), value ^ 1);
        if pair_graph_consistent(nodes, &repaired)? {
            candidates.push(edge.clone());
        }
    }

    if candidates.len() == 1 {
        Ok(Some(candidates.remove(0)))
    } else {
        Ok(None)
    }
}

#[cfg(test)]
mod single_bad_localization_tests {
    use super::*;

    fn ns() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn k4_zero() -> BTreeMap<(String, String), u8> {
        let mut out = BTreeMap::new();
        for (a, b) in [
            ("A","B"),("A","C"),("A","D"),
            ("B","C"),("B","D"),("C","D"),
        ] {
            out.insert(normalized_pair(a,b),0);
        }
        out
    }

    #[test]
    fn k4_localizes_each_single_bad_relation() {
        for edge in k4_zero().keys().cloned().collect::<Vec<_>>() {
            let mut relations=k4_zero();
            relations.insert(edge.clone(),1);
            assert!(!pair_graph_consistent(&ns(),&relations).unwrap());
            assert_eq!(
                localize_single_bad_relation(&ns(),&relations).unwrap(),
                Some(edge)
            );
        }
    }

    #[test]
    fn c4_detects_but_does_not_localize() {
        let mut relations=BTreeMap::new();
        for (a,b,v) in [
            ("A","B",0),("B","C",0),("C","D",0),("A","D",1),
        ] {
            relations.insert(normalized_pair(a,b),v);
        }
        assert!(!pair_graph_consistent(&ns(),&relations).unwrap());
        assert_eq!(
            localize_single_bad_relation(&ns(),&relations).unwrap(),
            None
        );
    }

    #[test]
    fn two_bad_relations_can_masquerade_as_one_if_budget_assumption_is_false() {
        let mut relations=k4_zero();
        relations.insert(normalized_pair("A","B"),1);
        relations.insert(normalized_pair("A","C"),1);
        assert!(!pair_graph_consistent(&ns(),&relations).unwrap());

        // Under the *assumed* model "exactly one bad edge", this syndrome is
        // uniquely decoded as AD. In the constructed world the actual bad
        // edges are AB+AC. This is deliberate NEG: topology cannot verify its
        // own error-budget premise.
        assert_eq!(
            localize_single_bad_relation(&ns(),&relations).unwrap(),
            Some(normalized_pair("A","D"))
        );
    }
}


/// Enumerate all compatible edge-error explanations up to an explicit budget.
///
/// This is deliberately bounded research code. It never decides that the
/// supplied budget is physically true; it only answers which error sets
/// could restore a consistent binary node-relation assignment.
///
/// Empty result means the chosen budget/model cannot explain the graph.
/// Multiple results must remain multiple live explanations.
pub fn error_explanations_up_to_budget(
    nodes: &[String],
    relations: &BTreeMap<(String, String), u8>,
    budget: usize,
) -> Result<Vec<Vec<(String, String)>>, String> {
    if budget > 3 {
        return Err("research decoder budget capped at 3".into());
    }
    if relations.len() > 28 {
        return Err("research decoder edge count capped at 28".into());
    }

    let _ = pair_graph_consistent(nodes, relations)?;

    let edges = relations.keys().cloned().collect::<Vec<_>>();
    let mut explanations = Vec::new();

    for weight in 0..=budget.min(edges.len()) {
        let mut combinations = Vec::new();
        choose_k(&edges, weight, 0, &mut Vec::new(), &mut combinations);

        for explanation in combinations {
            let mut repaired = relations.clone();
            for edge in &explanation {
                let value = repaired[edge];
                repaired.insert(edge.clone(), value ^ 1);
            }
            if pair_graph_consistent(nodes, &repaired)? {
                explanations.push(explanation);
            }
        }
    }

    explanations.sort();
    Ok(explanations)
}

#[cfg(test)]
mod budgeted_explanation_tests {
    use super::*;

    fn ns4() -> Vec<String> {
        ["A", "B", "C", "D"]
            .into_iter()
            .map(str::to_string)
            .collect()
    }

    fn k4_zero() -> BTreeMap<(String, String), u8> {
        let mut out = BTreeMap::new();
        for (a, b) in [
            ("A","B"),("A","C"),("A","D"),
            ("B","C"),("B","D"),("C","D"),
        ] {
            out.insert(normalized_pair(a,b),0);
        }
        out
    }

    #[test]
    fn genuine_one_error_is_unique_only_under_budget_one() {
        let mut relations=k4_zero();
        relations.insert(normalized_pair("C","D"),1);

        let b1=error_explanations_up_to_budget(&ns4(),&relations,1).unwrap();
        let b2=error_explanations_up_to_budget(&ns4(),&relations,2).unwrap();

        assert_eq!(b1,vec![vec![normalized_pair("C","D")]]);
        assert_eq!(b2.len(),3);
        assert!(b2.contains(&vec![normalized_pair("C","D")]));
        assert!(b2.contains(&vec![
            normalized_pair("A","C"),
            normalized_pair("B","C"),
        ]));
        assert!(b2.contains(&vec![
            normalized_pair("A","D"),
            normalized_pair("B","D"),
        ]));
    }

    #[test]
    fn two_error_world_contains_wrong_budget1_candidate_and_true_budget2_explanation() {
        let mut relations=k4_zero();
        let actual=vec![
            normalized_pair("A","B"),
            normalized_pair("A","C"),
        ];
        for edge in &actual {
            relations.insert(edge.clone(),1);
        }

        let b1=error_explanations_up_to_budget(&ns4(),&relations,1).unwrap();
        let b2=error_explanations_up_to_budget(&ns4(),&relations,2).unwrap();

        assert_eq!(b1,vec![vec![normalized_pair("A","D")]]);
        assert_eq!(b2.len(),3);
        assert!(b2.contains(&actual));
        assert!(b2.contains(&vec![normalized_pair("A","D")]));
    }

    #[test]
    fn insufficient_budget_can_have_no_explanation() {
        let mut relations=k4_zero();
        relations.insert(normalized_pair("A","B"),1);
        assert!(error_explanations_up_to_budget(&ns4(),&relations,0)
            .unwrap()
            .is_empty());
    }
}
