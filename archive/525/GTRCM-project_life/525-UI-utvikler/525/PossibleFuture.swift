//
// PossibleFuture.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct PossibleFuture {

    // MARK: - Opprinnelse
    public let action: SystemAction

    // MARK: - Rangering (GTRCM)
    public let utility: Double
    public let risk: Double
    public let irreversibility: Double
    public let resistance: Double
    public let relation: Double
}
