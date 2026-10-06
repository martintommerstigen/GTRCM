//
//  CoreGenome.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

/// GTRCM: Genomet er et tregt, arvelig parameterfelt.
/// Det lagrer koblingskonstanter som former dynamikken over generasjoner.
struct CoreGenome: Codable {
    
    // Evolusjonært spor
    var generation: Int = 0
    
    // Arvelige koblingskonstanter (fenotype-parametre)
    var couplingBias: Double = 0.0            // Hvor sterkt organismen søker resonans
    var noiseSensitivity: Double = 1.0        // Hvor mye støy påvirker dynamikken
    var metabolicEfficiency: Double = 1.0     // Hvor effektiv energiomsetningen er
    
    init() {}
    
    mutating func mutate(rate: Double) {
        generation += 1
        
        couplingBias += Double.random(in: -rate...rate)
        noiseSensitivity += Double.random(in: -rate...rate)
        metabolicEfficiency += Double.random(in: -rate...rate)
        
        couplingBias = clamp(couplingBias, min: -0.2, max: 0.2)
        noiseSensitivity = clamp(noiseSensitivity, min: 0.5, max: 1.5)
        metabolicEfficiency = clamp(metabolicEfficiency, min: 0.7, max: 1.3)
    }
    
    /// GTRCM: Bias-vektor for fenotypisk tolkning i CoreState
    func biasVector() -> BiasVector {
        BiasVector(
            attract: couplingBias,
            repel: -couplingBias,
            explore: noiseSensitivity - 1.0,
            integrate: metabolicEfficiency - 1.0
        )
    }
    
    private func clamp(_ x: Double, min: Double, max: Double) -> Double {
        Swift.min(max, Swift.max(min, x))
    }
}

/// Fenotypisk projeksjon av genomet inn i felt-dynamikken
struct BiasVector {
    let attract: Double
    let repel: Double
    let explore: Double
    let integrate: Double
}
