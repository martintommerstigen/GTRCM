//
//  WorldFieldTypes.swift
//  525
//
//  Created by Martin Tømmerstigen on 10/02/2026.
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
