//
// IdentitySeed.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct IdentitySeed: Hashable, Codable {

    // MARK: - Tidslig identitet
    public let step: Int

    // MARK: - Monoton indeks (intern rekkefølge)
    public let index: Int

    // MARK: - Endringsprofil
    public let delta: IdentityTensor

    // MARK: - Bruddindikator
    public let isDiscontinuity: Bool

    // MARK: - Init (ENESTE)
    public init(
        step: Int,
        index: Int,
        delta: IdentityTensor,
        isDiscontinuity: Bool
    ) {
        self.step = step
        self.index = index
        self.delta = delta
        self.isDiscontinuity = isDiscontinuity
    }
}
