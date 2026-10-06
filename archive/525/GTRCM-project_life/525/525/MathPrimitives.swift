//
// MathPrimitives.swift
// GTRCM – Fysiske hjelpefunksjoner
//  525
//
//  Created by Martin Tømmerstigen on 27/01/2026.
//

import Foundation

@inline(__always)
public func clamp(_ value: Double, min: Double = 0.0, max: Double = 1.0) -> Double {
    if value < min { return min }
    if value > max { return max }
    return value
}
public extension Double {

    /// 0 → 1, 1 → 0, alltid clamped
    func clampedInvert() -> Double {
        1.0 - clamp(self)
    }
}
