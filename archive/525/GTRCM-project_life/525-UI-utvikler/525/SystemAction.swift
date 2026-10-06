//
//  SystemAction.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Abstrakt handling i systemet
//
//  En SystemAction representerer IKKE en konkret handling,
//  men en tillatt transformasjon av SystemState.
//

import Foundation

public struct SystemAction: Identifiable {

    public let id = UUID()
    public let name: String
    private let transform: (SystemState) -> SystemState

    public init(
        name: String,
        transform: @escaping (SystemState) -> SystemState
    ) {
        self.name = name
        self.transform = transform
    }

    public func apply(to state: SystemState) -> SystemState {
        transform(state)
    }
}

// MARK: - Standard handlingsrom

public extension SystemAction {

    /// Minimal, trygg handlingsmengde for observasjon
    static let basicSet: [SystemAction] = [

        SystemAction(name: "Stabiliser") { state in
            SystemState(
                energyReserve: min(1.0, state.energyReserve + 0.02),
                entropyTolerance: state.entropyTolerance,
                structuralDebt: max(0, state.structuralDebt - 0.01),
                trustLevel: min(1.0, state.trustLevel + 0.01)
            )
        },

        SystemAction(name: "Investér") { state in
            SystemState(
                energyReserve: state.energyReserve - 0.05,
                entropyTolerance: state.entropyTolerance,
                structuralDebt: state.structuralDebt + 0.03,
                trustLevel: state.trustLevel + 0.04
            )
        },

        SystemAction(name: "Ekspander") { state in
            SystemState(
                energyReserve: state.energyReserve - 0.08,
                entropyTolerance: state.entropyTolerance,
                structuralDebt: state.structuralDebt + 0.06,
                trustLevel: state.trustLevel + 0.06
            )
        }
    ]
}
