//
//  CoreMath.swift
//  525
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
//  Felles matematiske hjelpere for Core
//
//  Fundamental feltoperasjoner
//
import Foundation

@inline(__always)
func clamp(_ value: Double, min: Double = 0.0, max: Double = 1.0) -> Double {
    Swift.max(min, Swift.min(max, value))
}
