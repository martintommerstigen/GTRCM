//
//  CoreInterfaceImpl.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class CoreInterfaceImpl: CoreInterface {

    private let dynamics: CoreDynamics

    init(dynamics: CoreDynamics) {
        self.dynamics = dynamics
    }

    func apply(_ field: CoreFieldPerturbation) {
        dynamics.apply(field)
    }

    func observe() -> CoreFieldObservation {

        let s = dynamics.state

        return CoreFieldObservation(
            coherence: s.coherence,
            entropy: s.entropy,
            integral: s.coherenceIntegral,
            reservoir: s.energyReserve,
            regime: s.regime
        )
    }
}
