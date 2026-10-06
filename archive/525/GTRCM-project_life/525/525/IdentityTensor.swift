//
// IdentityTensor.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct IdentityTensor: Hashable, Codable {

    // MARK: - Akkumulert identitet
    public let energy: Double
    public let trust: Double
    public let structuralDebt: Double
    public let changeCount: Int

    // MARK: - Init (ENESTE)
    public init(
        energy: Double,
        trust: Double,
        structuralDebt: Double,
        changeCount: Int
    ) {
        self.energy = energy
        self.trust = trust
        self.structuralDebt = structuralDebt
        self.changeCount = changeCount
    }

    // MARK: - Nulltilstand
    public static let zero = IdentityTensor(
        energy: 0,
        trust: 0,
        structuralDebt: 0,
        changeCount: 0
    )

    // MARK: - Avledet signal
    public var hasSignaledChange: Bool {
        changeCount > 0
    }

    // MARK: - Ren overgang
    public func applying(
        energyShift: Double,
        trustShift: Double,
        structuralShift: Double
    ) -> IdentityTensor {
        IdentityTensor(
            energy: energy + energyShift,
            trust: trust + trustShift,
            structuralDebt: structuralDebt + structuralShift,
            changeCount: changeCount + 1
        )
    }
}
