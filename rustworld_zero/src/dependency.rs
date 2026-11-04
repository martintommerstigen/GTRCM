//! Andreas G29 integration: explicit channel-dependency quotient.
//!
//! A channel is not independent merely because it has a different endpoint.
//! This module represents which named fault-generating components can affect
//! which named channels, with provenance on every component path.
//!
//! For one binary physical relation q:
//!
//! ```text
//! y = q * 1_channels XOR A f
//! ```
//!
//! Because q is unknown, channel-effect vectors v and v XOR all_channels are
//! observationally equivalent. Component-fault diagnosis therefore lives in
//! the quotient by the all-channel vector.
//!
//! REP/DEM only. The dependency graph itself is represented input and must
//! carry provenance; this module does not claim those dependency arrows are
//! physically true.

use std::collections::{BTreeMap, BTreeSet};

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct DependencyComponent {
    pub id: String,
    pub affects_channels: BTreeSet<String>,
    pub provenance: String,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct DependencyBudgetRights {
    pub assumed_component_fault_budget: usize,
    pub quotient_fault_distance: Option<usize>,
    pub can_detect_all_faults_within_budget: bool,
    pub can_localize_all_faults_within_budget: bool,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct ChannelDependencyModel {
    pub channels: Vec<String>,
    pub components: Vec<DependencyComponent>,
}

impl ChannelDependencyModel {
    pub fn new<I, S>(channels: I) -> Result<Self, String>
    where
        I: IntoIterator<Item = S>,
        S: Into<String>,
    {
        let channels = channels.into_iter().map(Into::into).collect::<Vec<_>>();
        if channels.len() < 2 {
            return Err("at least two channels required".into());
        }
        if channels.len() > 63 {
            return Err("research dependency model limited to <=63 channels".into());
        }
        if channels.iter().any(|x| x.is_empty()) {
            return Err("channel ids required".into());
        }
        let unique = channels.iter().collect::<BTreeSet<_>>();
        if unique.len() != channels.len() {
            return Err("duplicate channel".into());
        }

        Ok(Self {
            channels,
            components: Vec::new(),
        })
    }

    pub fn add_component<I, S>(
        &mut self,
        id: impl Into<String>,
        affects_channels: I,
        provenance: impl Into<String>,
    ) -> Result<(), String>
    where
        I: IntoIterator<Item = S>,
        S: Into<String>,
    {
        if self.components.len() >= 20 {
            return Err("research dependency model limited to <=20 components".into());
        }

        let id = id.into();
        let provenance = provenance.into();
        if id.is_empty() || provenance.is_empty() {
            return Err("component id and provenance required".into());
        }
        if self.components.iter().any(|c| c.id == id) {
            return Err("duplicate component id".into());
        }

        let affects_channels = affects_channels
            .into_iter()
            .map(Into::into)
            .collect::<BTreeSet<_>>();

        for channel in &affects_channels {
            if !self.channels.iter().any(|x| x == channel) {
                return Err("component references unknown channel".into());
            }
        }

        self.components.push(DependencyComponent {
            id,
            affects_channels,
            provenance,
        });
        Ok(())
    }

    pub fn full_channel_mask(&self) -> u64 {
        (1u64 << self.channels.len()) - 1
    }

    pub fn component_effect_mask(&self, component_index: usize) -> Result<u64, String> {
        let component = self
            .components
            .get(component_index)
            .ok_or_else(|| "unknown component index".to_string())?;

        let mut mask = 0u64;
        for (i, channel) in self.channels.iter().enumerate() {
            if component.affects_channels.contains(channel) {
                mask |= 1u64 << i;
            }
        }
        Ok(mask)
    }

    pub fn component_effects(&self) -> Result<BTreeMap<String, u64>, String> {
        let mut out = BTreeMap::new();
        for (i, component) in self.components.iter().enumerate() {
            out.insert(component.id.clone(), self.component_effect_mask(i)?);
        }
        Ok(out)
    }

    pub fn quotient_signature(&self, channel_effect: u64) -> u64 {
        let full = self.full_channel_mask();
        let masked = channel_effect & full;
        masked.min(masked ^ full)
    }

    pub fn fault_effect(&self, fault_mask: u64) -> Result<u64, String> {
        if self.components.len() < 64 && (fault_mask >> self.components.len()) != 0 {
            return Err("fault mask references unknown component".into());
        }

        let mut effect = 0u64;
        for i in 0..self.components.len() {
            if ((fault_mask >> i) & 1) == 1 {
                effect ^= self.component_effect_mask(i)?;
            }
        }
        Ok(effect)
    }

    /// Minimum nonzero component-fault weight whose channel effect is
    /// observationally constant: all-zero or all-one.
    ///
    /// None means no such nonzero pattern exists inside the represented
    /// component family.
    pub fn quotient_fault_distance(&self) -> Result<Option<usize>, String> {
        if self.components.is_empty() {
            return Ok(None);
        }

        let full = self.full_channel_mask();
        let count = 1u64 << self.components.len();
        let mut best: Option<usize> = None;

        for fault_mask in 1u64..count {
            let effect = self.fault_effect(fault_mask)?;
            if effect == 0 || effect == full {
                let weight = fault_mask.count_ones() as usize;
                best = Some(best.map_or(weight, |x| x.min(weight)));
            }
        }
        Ok(best)
    }

    pub fn budget_rights(
        &self,
        assumed_component_fault_budget: usize,
    ) -> Result<DependencyBudgetRights, String> {
        if assumed_component_fault_budget > self.components.len() {
            // This is legal: the represented model simply contains fewer
            // components than the nominal budget.
        }

        let distance = self.quotient_fault_distance()?;
        let greater_than = |threshold: usize| match distance {
            Some(d) => d > threshold,
            None => true,
        };

        Ok(DependencyBudgetRights {
            assumed_component_fault_budget,
            quotient_fault_distance: distance,
            can_detect_all_faults_within_budget:
                greater_than(assumed_component_fault_budget),
            can_localize_all_faults_within_budget:
                greater_than(2 * assumed_component_fault_budget),
        })
    }

    /// One-fault quotient signatures by component id.
    ///
    /// Signature zero means the component is invisible at this layer:
    /// it affects no channel or all channels.
    pub fn one_fault_signatures(&self) -> Result<BTreeMap<String, u64>, String> {
        let mut out = BTreeMap::new();
        for (i, component) in self.components.iter().enumerate() {
            let effect = self.component_effect_mask(i)?;
            out.insert(component.id.clone(), self.quotient_signature(effect));
        }
        Ok(out)
    }

    pub fn one_fault_indistinguishable_groups(
        &self,
    ) -> Result<BTreeMap<u64, Vec<String>>, String> {
        let mut groups: BTreeMap<u64, Vec<String>> = BTreeMap::new();
        for (id, signature) in self.one_fault_signatures()? {
            groups.entry(signature).or_default().push(id);
        }
        Ok(groups)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn model(channels: &[&str]) -> ChannelDependencyModel {
        ChannelDependencyModel::new(channels.iter().copied()).unwrap()
    }

    #[test]
    fn two_channels_detect_but_cannot_localize_two_complement_paths() {
        let mut m = model(&["left", "right"]);
        m.add_component("left_path", ["left"], "unit:left").unwrap();
        m.add_component("right_path", ["right"], "unit:right").unwrap();

        assert_eq!(m.component_effects().unwrap()["left_path"], 0b01);
        assert_eq!(m.component_effects().unwrap()["right_path"], 0b10);
        assert_eq!(m.one_fault_signatures().unwrap()["left_path"], 0b01);
        assert_eq!(m.one_fault_signatures().unwrap()["right_path"], 0b01);

        assert_eq!(m.quotient_fault_distance().unwrap(), Some(2));
        let rights = m.budget_rights(1).unwrap();
        assert!(rights.can_detect_all_faults_within_budget);
        assert!(!rights.can_localize_all_faults_within_budget);
    }

    #[test]
    fn three_single_channel_components_localize_one_but_three_faults_become_gauge() {
        let mut m = model(&["a", "b", "c"]);
        m.add_component("fa", ["a"], "unit:a").unwrap();
        m.add_component("fb", ["b"], "unit:b").unwrap();
        m.add_component("fc", ["c"], "unit:c").unwrap();

        assert_eq!(m.quotient_fault_distance().unwrap(), Some(3));

        let b1 = m.budget_rights(1).unwrap();
        assert!(b1.can_detect_all_faults_within_budget);
        assert!(b1.can_localize_all_faults_within_budget);

        let all_faults = 0b111;
        assert_eq!(m.fault_effect(all_faults).unwrap(), 0b111);
        assert_eq!(m.quotient_signature(0b111), 0);

        let b2 = m.budget_rights(2).unwrap();
        assert!(b2.can_detect_all_faults_within_budget);
        assert!(!b2.can_localize_all_faults_within_budget);
    }

    #[test]
    fn explicit_all_channel_component_is_physical_change_gauge() {
        let mut m = model(&["a", "b", "c"]);
        m.add_component("shared_upstream", ["a", "b", "c"], "unit:shared")
            .unwrap();

        assert_eq!(m.component_effect_mask(0).unwrap(), 0b111);
        assert_eq!(m.one_fault_signatures().unwrap()["shared_upstream"], 0);
        assert_eq!(m.quotient_fault_distance().unwrap(), Some(1));

        let b1 = m.budget_rights(1).unwrap();
        assert!(!b1.can_detect_all_faults_within_budget);
        assert!(!b1.can_localize_all_faults_within_budget);
    }

    #[test]
    fn complement_dependency_columns_are_detectable_but_not_localizable() {
        let mut m = model(&["a", "b", "c"]);
        m.add_component("x", ["a", "b"], "unit:x").unwrap(); // 011
        m.add_component("y", ["c"], "unit:y").unwrap();      // 100

        let signatures = m.one_fault_signatures().unwrap();
        assert_ne!(m.component_effects().unwrap()["x"], m.component_effects().unwrap()["y"]);
        assert_eq!(signatures["x"], signatures["y"]);

        assert_eq!(m.quotient_fault_distance().unwrap(), Some(2));
        let b1 = m.budget_rights(1).unwrap();
        assert!(b1.can_detect_all_faults_within_budget);
        assert!(!b1.can_localize_all_faults_within_budget);
    }

    #[test]
    fn duplicated_dependency_path_adds_no_fault_localization_and_provenance_is_required() {
        let mut m = model(&["a", "b", "c", "d"]);
        assert!(m.add_component("bad", ["a"], "").is_err());

        m.add_component("path_1", ["a", "b"], "unit:path1").unwrap();
        m.add_component("path_2", ["a", "b"], "unit:path2").unwrap();

        let groups = m.one_fault_indistinguishable_groups().unwrap();
        let signature = m.one_fault_signatures().unwrap()["path_1"];
        assert_eq!(groups[&signature], vec!["path_1".to_string(), "path_2".to_string()]);

        assert_eq!(m.quotient_fault_distance().unwrap(), Some(2));
        assert!(!m.budget_rights(1).unwrap().can_localize_all_faults_within_budget);
    }
}
