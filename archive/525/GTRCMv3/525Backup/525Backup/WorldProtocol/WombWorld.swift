//
//  WombWorld.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation
import Darwin


final class WombWorld: WorldProtocol {

    // MARK: - ØKOSYSTEMETS LOKALE ROM
    let rooms: [Room]
    
    

    // MARK: - Verdens indre tilstand (langsom variabel)
    private var zeitgeist: Double = 0.5
    private var worldEntropy: Double = 0.4

    // MARK: - Fysiske parametere
    private let driftSpeed: Double = 0.004
    private let inertia: Double = 0.94
    private let baseNoise: Double = 0.02

    private var time: Double = 0.0

    init(rooms: [Room] = [WombRoom()]) {
        self.rooms = rooms
    }

    func respond(to event: WorldFieldEvent) -> WorldFieldObservation {

        time += 0.05

        let seasonal = sin(time * 0.07) * 0.15
        let randomDrift = Double.random(in: -1...1) * driftSpeed

        let targetZeitgeist = clamp(zeitgeist + seasonal + randomDrift)
        zeitgeist = (inertia * zeitgeist) + ((1.0 - inertia) * targetZeitgeist)
        zeitgeist = clamp(zeitgeist)

        let entropyDrift =
            sin(time * 0.11) * 0.08 +
            Double.random(in: -baseNoise...baseNoise)

        worldEntropy = clamp(0.4 + entropyDrift)

        let mismatch = event.coherence - zeitgeist

        if event.energy > 0.25 {
            let influenceStrength = (1.0 - inertia) * event.energy * 0.15
            let push = mismatch * influenceStrength
            zeitgeist = clamp(zeitgeist + push)
        }

        let responseCoherence =
            (zeitgeist * 0.7) + (event.coherence * 0.3)

        let responseEntropy =
            (worldEntropy * 0.75) + (event.entropy * 0.25)

        let temporalMismatch = event.coherence - zeitgeist
        let drift =
            (event.temporalBias * 0.5) - (temporalMismatch * 0.2)

        return WorldFieldObservation(
            ambientEntropy: clamp(responseEntropy),
            ambientCoherence: clamp(responseCoherence),
            temporalDrift: drift
        )
    }

    private func clamp(_ x: Double) -> Double {
        min(1.0, max(0.0, x))
    }
}
