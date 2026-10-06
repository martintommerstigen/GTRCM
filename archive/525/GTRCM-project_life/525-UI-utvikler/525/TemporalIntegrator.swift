//
// TemporalIntegrator.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public enum TemporalIntegrator {

    public static func integrate(
        from initial: SystemState,
        to final: SystemState,
        tensor: inout RelationTensor
    ) -> (state: SystemState?, trace: TransitionTrace) {

        print("[TemporalIntegrator] ⏳ Integrasjon startet")

        var adjustedFinal = final

        // 1. Fysisk etisk port
        guard GTRCMCore.ethicalGate(before: initial, after: final) else {
            let trace = TransitionTrace(
                verdict: .block,
                deltaEnergy: final.energyReserve - initial.energyReserve,
                deltaTrust: final.trustLevel - initial.trustLevel,
                deltaStructuralDebt: final.structuralDebt - initial.structuralDebt,
                seedCreated: false
            )
            return (nil, trace)
        }

        // 2. Frøkomprimering
        var seedCreated = false
        if let seed = SeedCompressor.compress(from: initial, to: final) {
            tensor.insert(seed)
            seedCreated = true
            adjustedFinal.structuralDebt += 0.01
        }

        // 3. Overgang
        let trace = TransitionTrace(
            verdict: .allow,
            deltaEnergy: adjustedFinal.energyReserve - initial.energyReserve,
            deltaTrust: adjustedFinal.trustLevel - initial.trustLevel,
            deltaStructuralDebt: adjustedFinal.structuralDebt - initial.structuralDebt,
            seedCreated: seedCreated
        )

        adjustedFinal.structuralDebt += 0.01
        return (adjustedFinal, trace)
    }
}
