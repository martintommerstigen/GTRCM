//
//  WorldFieldTypes.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

/// Dette er IKKE meldinger.
/// Det er feltavtrykk – ingen semantikk.
struct WorldFieldEvent {
    let energy: Double
    let entropy: Double
    let coherence: Double
    let temporalBias: Double
}

/// Dette er IKKE svar.
/// Det er feltrespons.
struct WorldFieldObservation {
    let ambientEntropy: Double
    let ambientCoherence: Double
    let temporalDrift: Double
}
