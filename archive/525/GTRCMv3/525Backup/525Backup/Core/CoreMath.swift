//
//  CoreMath.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

@inline(__always)
func clamp(_ value: Double, min: Double = 0.0, max: Double = 1.0) -> Double {
    Swift.max(min, Swift.min(max, value))
}
