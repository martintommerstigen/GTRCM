//
//  CoreInterfaceImpl.swift
//  525
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//

import Foundation

final class CoreInterfaceImpl: CoreInterface {

    private let dynamics: CoreDynamics

    init(dynamics: CoreDynamics) {
        self.dynamics = dynamics
    }

    // MARK: - CoreInterface

    func step() {
        // intentionally empty
    }

    func currentState() -> CoreState {
        return dynamics.state
    }

    func apply(_ perturbation: CoreFieldPerturbation) {
        dynamics.apply(perturbation)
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
