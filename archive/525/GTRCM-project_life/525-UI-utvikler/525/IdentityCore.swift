//
// IdentityCore.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct IdentityCore {

    // MARK: - Kjerne
    private var tensor: IdentityTensor
    private var seeds: [IdentitySeed]

    // MARK: - Init
    public init() {
        self.tensor = .zero
        self.seeds = []
    }

    // MARK: - Integrasjon (ENESTE VEI INN)
    public mutating func integrate(trace: TransitionTrace) {

        // 1. Oppdater identitetstilstand (ren matematikk)
        tensor = tensor.applying(
            energyShift: trace.deltaEnergy,
            trustShift: trace.deltaTrust,
            structuralShift: trace.deltaStructuralDebt
        )

        // 2. Lag irreversibelt identitetsspor
        let seed = IdentitySeed(
            step: seeds.count,
            index: seeds.count,
            delta: IdentityTensor(
                energy: trace.deltaEnergy,
                trust: trace.deltaTrust,
                structuralDebt: trace.deltaStructuralDebt,
                changeCount: 1
            ),
            isDiscontinuity: tensor.hasSignaledChange
        )

        seeds.append(seed)
    }

    // MARK: - Observasjon (kun lesing)
    public func currentTensor() -> IdentityTensor {
        tensor
    }

    public var hasChanged: Bool {
        tensor.hasSignaledChange
    }

    public var seedCount: Int {
        seeds.count
    }
}
