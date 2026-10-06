//
//  LocalWorldMock.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class LocalWorldMock: WorldProtocol {

    private var ambientCoherence: Double = 0.5
    private var ambientEntropy: Double = 0.5

    func respond(to event: WorldFieldEvent) -> WorldFieldObservation {

        // Miljø driver sakte selv
        ambientCoherence =
            clamp(ambientCoherence * 0.98 +
                  Double.random(in: -0.02...0.02))

        ambientEntropy =
            clamp(ambientEntropy * 0.98 +
                  Double.random(in: -0.02...0.02))

        // Matching mellom system og miljø
        let alignment =
            1.0 - abs(event.coherence - ambientCoherence)

        let responseCoherence =
            clamp(alignment)

        let responseEntropy =
            clamp(1.0 - alignment + ambientEntropy * 0.3)

        let drift =
            (event.temporalBias * 0.5) +
            Double.random(in: -0.1...0.1)

        return WorldFieldObservation(
            ambientEntropy: responseEntropy,
            ambientCoherence: responseCoherence,
            temporalDrift: drift
        )
    }
}
