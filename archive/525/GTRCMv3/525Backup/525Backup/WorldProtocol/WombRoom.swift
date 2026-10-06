//
//  WombRoom.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

struct WombRoom: Room {

    let id: String = "womb"

    // Grunnparametere for livmor-miljø
    var baseCoherence: Double = 0.6
    var baseEntropy: Double = 0.2
    var energyDensity: Double = 0.8

    func field(at time: Double) -> CoreFieldPerturbation {

        // Rolig biologisk puls – nesten som hjerteslag
        let pulse = 0.05 * sin(time * 0.5)

        // Svak langsom entropisvingning (mikrofluktuasjoner i miljøet)
        let entropyWave = 0.02 * cos(time * 0.3)

        return CoreFieldPerturbation(
            energy: energyDensity,
            coherence: clamp(baseCoherence + pulse),
            entropy: clamp(baseEntropy + entropyWave),
            temporalBias: 0.0
        )
    }

    private func clamp(_ x: Double) -> Double {
        min(1.0, max(0.0, x))
    }
}
