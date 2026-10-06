//
// FutureGenerator.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public enum FutureGenerator {

    public static func generate(
        from current: SystemState,
        actions: [SystemAction]
    ) -> [PossibleFuture] {

        actions.map { action in

            let next = action.apply(to: current)

            let deltaEnergy =
                next.energyReserve - current.energyReserve

            let deltaDebt =
                next.structuralDebt - current.structuralDebt

            let irreversibility = max(
                0,
                deltaDebt + max(0, -deltaEnergy)
            )

            let utility = deltaEnergy
            let risk = irreversibility
            let resistance = max(0, deltaDebt)
            let relation = 0.0   // placeholder

            return PossibleFuture(
                action: action,
                utility: utility,
                risk: risk,
                irreversibility: irreversibility,
                resistance: resistance,
                relation: relation
            )
        }
    }
}
