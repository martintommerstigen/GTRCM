use crate::types::CapabilityVector;

pub const MATERIAL_PROFILE: CapabilityVector = CapabilityVector {
    values: [ 0.9, 0.1, 0.6, 0.2, 0.2, 0.05 ],
};

pub const ECOLOGICAL_PROFILE: CapabilityVector = CapabilityVector {
    values: [ 0.7, 0.6, 0.7, 0.5, 0.8, 0.6 ],
};

pub const COGNITIVE_PROFILE: CapabilityVector = CapabilityVector {
    values: [ 0.6, 0.9, 0.8, 0.7, 0.95, 0.9 ],
};
