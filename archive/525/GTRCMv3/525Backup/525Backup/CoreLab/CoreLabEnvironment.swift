//
//  CoreLabEnvironment.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

struct CoreLabEnvironment {

    private var time: Double = 0

    mutating func next(dt: Double) -> CoreFieldPerturbation {

        time += dt

        let phase = developmentPhase()

        let noise = (Double.random(in: -1...1)) * phase.noise

        let energy =
            clamp(phase.energy + noise)

        let coherence =
            clamp(phase.frequency + noise * 0.3)

        let temporal =
            noise * 0.2

        let entropy =
            clamp(1.0 - coherence + abs(noise) * 0.2)

        return CoreFieldPerturbation(
            energy: energy,
            coherence: coherence,
            entropy: entropy,
            temporalBias: temporal
        )
    }

    private func developmentPhase() -> (
        energy: Double,
        frequency: Double,
        noise: Double
    ) {

        switch time {

        case 0..<60:
            return (0.25, 0.4, 0.02)

        case 60..<120:
            return (0.35, 0.5, 0.04)

        default:
            return (0.3, 0.6, 0.06)
        }
    }
}
