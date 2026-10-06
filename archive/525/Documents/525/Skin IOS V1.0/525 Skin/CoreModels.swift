//
//  CoreModels.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
//  Canonical Core models (GTRCM-aligned)
//
import Foundation

// MARK: - Core State

struct CoreState: Codable, Equatable {
    var trustLevel: Double
    var stressLevel: Double
    var entropy: Double
}

// MARK: - Core Expression

struct CoreExpression: Codable, Equatable {
    var textContent: String
    var isProcessing: Bool
}

// MARK: - Resonance

struct ResonanceData: Codable, Equatable {
    var dominantColorHex: String
    var frequency: Double
}

// MARK: - Snapshot

struct CoreSnapshot: Codable, Identifiable {
    let id = UUID()
    let timestamp: Date
    let state: CoreState
    let expression: CoreExpression
    let resonance: ResonanceData
    let connectedNodes: [String]
}
