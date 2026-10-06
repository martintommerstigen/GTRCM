//
//  SkinInterpreter.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class SkinInterpreter {

    private let guardian: GuardianInput
    private let world: any WorldProtocol
    private let core: CoreInterface

    // Lyapunov-minne
    private var previousStructure: Double = 0.0

    init(
        guardian: GuardianInput,
        world: WorldProtocol,
        core: CoreInterface
    ) {
        self.guardian = guardian
        self.world = world
        self.core = core
    }

    func handle(text: String, intensity: Double) {

        // 1️⃣ Guardian filtrerer input
        let _ = guardian.process(text)

        // 2️⃣ Observer nåværende Core-tilstand
        let state = core.observe()

        // 3️⃣ Send felt-event til World
        let event = WorldFieldEvent(
            energy: intensity,
            entropy: state.entropy,
            coherence: state.coherence,
            temporalBias: state.coherence - state.entropy
        )

        let response = world.respond(to: event)

        // 4️⃣ Struktur etter World-respons
        let structure = clamp(
            response.ambientCoherence *
            (1.0 - response.ambientEntropy)
        )

        // 5️⃣ Lyapunov-gradient
        let delta = structure - previousStructure

        // Høster kun positiv stabiliseringsbevegelse
        let harvestedEnergy = clamp(
            max(0.0, delta) * intensity
        )

        previousStructure = structure

        // 6️⃣ Konverter til Core-perturbasjon
        let perturbation = CoreFieldPerturbation(
            energy: harvestedEnergy,
            coherence: clamp(response.ambientCoherence),
            entropy: clamp(response.ambientEntropy),
            temporalBias: response.temporalDrift
        )

        // 7️⃣ Påfør Core
        core.apply(perturbation)
    }
}
