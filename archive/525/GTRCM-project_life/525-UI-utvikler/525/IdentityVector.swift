//
//  IdentityVector.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct IdentityVector {

    let energy: Double
    let trust: Double
    let debt: Double

    static let zero = IdentityVector(energy: 0, trust: 0, debt: 0)

    // MARK: - Vektoroperasjoner

    static func + (lhs: IdentityVector, rhs: IdentityVector) -> IdentityVector {
        IdentityVector(
            energy: lhs.energy + rhs.energy,
            trust: lhs.trust + rhs.trust,
            debt: lhs.debt + rhs.debt
        )
    }

    static func += (lhs: inout IdentityVector, rhs: IdentityVector) {
        lhs = lhs + rhs
    }

    var magnitude: Double {
        sqrt(energy * energy + trust * trust + debt * debt)
    }

    var normalized: IdentityVector {
        let mag = magnitude
        guard mag > 0 else { return .zero }

        return IdentityVector(
            energy: energy / mag,
            trust: trust / mag,
            debt: debt / mag
        )
    }

    func cosineSimilarity(with other: IdentityVector) -> Double {
        let dot =
            energy * other.energy +
            trust  * other.trust +
            debt   * other.debt

        let mag = magnitude * other.magnitude
        guard mag > 0 else { return 0 }

        return dot / mag
    }
}
