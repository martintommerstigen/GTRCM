//
// Reflection.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

// MARK: - Reflection
// GTRCM – systemets egen kausale forklaring (ikke bevissthet)

public struct Reflection {

    /// Hvilket steg refleksjonen gjelder
    public let step: Int

    /// Kort kausal oppsummering
    public let summary: String

    /// Hvorfor dette utfallet ble valgt
    public let rationale: [String]

    /// Kostnader systemet pådro seg
    public let costs: [String]

    /// Hva som eksplisitt ble unngått
    public let avoided: [String]

    public init(
        step: Int,
        summary: String,
        rationale: [String],
        costs: [String],
        avoided: [String]
    ) {
        self.step = step
        self.summary = summary
        self.rationale = rationale
        self.costs = costs
        self.avoided = avoided
    }
}
