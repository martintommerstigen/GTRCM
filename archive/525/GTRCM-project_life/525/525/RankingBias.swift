//
//  RankingBias.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct RankingBias {

    /// Hvor strengt systemet straffer risiko og irreversibilitet
    public var strictness: Double

    /// Hvor mye relasjonell gevinst vektlegges
    public var relationPriority: Double

    public init(
        strictness: Double = 0.5,
        relationPriority: Double = 0.5
    ) {
        self.strictness = strictness
        self.relationPriority = relationPriority
    }

    // MARK: - Dynamisk justering

    public mutating func increaseStrictness(by delta: Double) {
        strictness = min(1.0, strictness + delta)
    }

    public mutating func decreaseStrictness(by delta: Double) {
        strictness = max(0.0, strictness - delta)
    }

    public mutating func increaseRelationPriority(by delta: Double) {
        relationPriority = min(1.0, relationPriority + delta)
    }

    public mutating func decreaseRelationPriority(by delta: Double) {
        relationPriority = max(0.0, relationPriority - delta)
    }
}
