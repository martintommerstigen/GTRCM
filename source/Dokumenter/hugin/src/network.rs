//network.rs

use crate::types::{RelationalVector, Scalar, REL_DIM};

/// --------------------
/// Projeksjonsnivå (GTRCM skala-operator)
/// --------------------

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ProjectionLevel {
    World = 0,
    Biome = 1,
    Entity = 2,
}

impl ProjectionLevel {
    pub fn from_u8(v: u8) -> Option<Self> {
        match v {
            0 => Some(Self::World),
            1 => Some(Self::Biome),
            2 => Some(Self::Entity),
            _ => None,
        }
    }
}

/// --------------------
/// Relasjonell melding
/// --------------------

#[derive(Debug, Clone)]
pub struct RelationalHeader {
    pub node_id: u128,
    pub coherence: Scalar,
    pub markov_extent: Scalar,
    pub projection: ProjectionLevel,
}

#[derive(Debug, Clone)]
pub struct RelationalMessage {
    pub header: RelationalHeader,
    pub vector: RelationalVector,
}

impl RelationalMessage {

    pub fn to_bytes(&self) -> Vec<u8> {

        let mut bytes =
            Vec::with_capacity(16 + 4 + 4 + 1 + 4 * REL_DIM);

        // node_id
        bytes.extend_from_slice(
            &self.header.node_id.to_le_bytes()
        );

        // coherence
        bytes.extend_from_slice(
            &self.header.coherence.to_le_bytes()
        );

        // markov extent
        bytes.extend_from_slice(
            &self.header.markov_extent.to_le_bytes()
        );

        // projection
        bytes.push(self.header.projection as u8);

        // vector
        for v in self.vector.values {
            bytes.extend_from_slice(&v.to_le_bytes());
        }

        bytes
    }

    pub fn from_bytes(data: &[u8]) -> Result<Self, ()> {

        let expected =
            16 + 4 + 4 + 1 + 4 * REL_DIM;

        if data.len() < expected {
            return Err(());
        }

        let mut offset = 0;

        // node_id
        let mut id_bytes = [0u8;16];
        id_bytes.copy_from_slice(
            &data[offset..offset+16]
        );

        let node_id =
            u128::from_le_bytes(id_bytes);

        offset += 16;

        // coherence
        let mut coh_bytes = [0u8;4];
        coh_bytes.copy_from_slice(
            &data[offset..offset+4]
        );

        let coherence =
            f32::from_le_bytes(coh_bytes);

        offset += 4;

        // markov extent
        let mut ext_bytes = [0u8;4];
        ext_bytes.copy_from_slice(
            &data[offset..offset+4]
        );

        let markov_extent =
            f32::from_le_bytes(ext_bytes);

        offset += 4;

        // projection
        let projection =
            ProjectionLevel::from_u8(data[offset])
                .ok_or(())?;

        offset += 1;

        // vector
        let mut values = [0.0f32; REL_DIM];

        for i in 0..REL_DIM {

            let mut v_bytes = [0u8;4];

            v_bytes.copy_from_slice(
                &data[offset..offset+4]
            );

            values[i] =
                f32::from_le_bytes(v_bytes);

            offset += 4;
        }

        Ok(

            RelationalMessage {

                header: RelationalHeader {

                    node_id,

                    coherence,

                    markov_extent,

                    projection,
                },

                vector: RelationalVector { values }
            }
        )
    }
}

/// --------------------
/// Observatør → Motor
/// --------------------

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LodLevel {
    Macro = 0,
    Biome = 1,
    Entity = 2,
}

impl LodLevel {
    pub fn from_u8(v: u8) -> Option<Self> {
        match v {
            0 => Some(Self::Macro),
            1 => Some(Self::Biome),
            2 => Some(Self::Entity),
            _ => None,
        }
    }
}

#[derive(Debug, Clone)]
pub struct ObserverRequest {
    pub observer_id: u128,
    pub focus_x: f32,
    pub focus_y: f32,
    pub focus_z: f32,
    pub distance: f32,
    pub lod: LodLevel,
}

impl ObserverRequest {

    pub fn to_bytes(&self) -> Vec<u8> {

        let mut bytes =
            Vec::with_capacity(16 + 4*4 + 1);

        bytes.extend_from_slice(
            &self.observer_id.to_le_bytes()
        );

        bytes.extend_from_slice(
            &self.focus_x.to_le_bytes()
        );

        bytes.extend_from_slice(
            &self.focus_y.to_le_bytes()
        );

        bytes.extend_from_slice(
            &self.focus_z.to_le_bytes()
        );

        bytes.extend_from_slice(
            &self.distance.to_le_bytes()
        );

        bytes.push(self.lod as u8);

        bytes
    }

    pub fn from_bytes(data: &[u8]) -> Result<Self, ()> {

        if data.len() < 16 + 4*4 + 1 {
            return Err(());
        }

        let mut offset = 0;

        let mut id_bytes = [0u8;16];
        id_bytes.copy_from_slice(
            &data[offset..offset+16]
        );

        let observer_id =
            u128::from_le_bytes(id_bytes);

        offset += 16;

        let read_f32 =
            |data: &[u8], off: &mut usize| -> f32 {

                let mut buf = [0u8;4];

                buf.copy_from_slice(
                    &data[*off..*off+4]
                );

                *off += 4;

                f32::from_le_bytes(buf)
            };

        let focus_x = read_f32(data,&mut offset);
        let focus_y = read_f32(data,&mut offset);
        let focus_z = read_f32(data,&mut offset);
        let distance = read_f32(data,&mut offset);

        let lod =
            LodLevel::from_u8(data[offset])
                .ok_or(())?;

        Ok(Self {

            observer_id,

            focus_x,
            focus_y,
            focus_z,

            distance,

            lod,
        })
    }
}