//
//  CoreFieldPerturbation.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

/// Et felt som påvirker Core.
/// Dette er INPUT. Ikke tilstand.
struct CoreFieldPerturbation {

    /// Energi i feltet (0–1)
    let energy: Double

    /// Kohærens i input (0–1)
    let coherence: Double

    /// Entropisk variasjon (0–1)
    let entropy: Double

    /// Retning i tid (−1 … 1)
    let temporalBias: Double
}
