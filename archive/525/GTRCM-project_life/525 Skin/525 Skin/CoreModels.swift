
//  Created by Martin Tømmerstigen on 06/02/2026.
//
//  KANONISK MODELLFIL – ENESTE KILDE
//
//  CoreModels.swift
//  525 Skin
//
//  KANONISK MODELLDEFINISJON
//


import Foundation
import SwiftUI

// MARK: - CORE SNAPSHOT

struct CoreSnapshot: Identifiable, Codable {
    let id: UUID
    let timestamp: Date
    let state: CoreState
    let expression: CoreExpression
    let resonance: ResonanceData
    let connectedNodes: [String]

    static let initial = CoreSnapshot(
        id: UUID(),
        timestamp: Date(),
        state: CoreState(trustLevel: 0, stressLevel: 0, entropy: 0),
        expression: CoreExpression(textContent: "Søker felt…", isProcessing: true),
        resonance: ResonanceData(dominantColorHex: "#1A0000", frequency: 0.1),
        connectedNodes: []
    )
}

// MARK: - CORE STATE

struct CoreState: Codable {
    let trustLevel: Double
    let stressLevel: Double
    let entropy: Double
}

// MARK: - CORE EXPRESSION

struct CoreExpression: Codable {
    let textContent: String
    let isProcessing: Bool
}

// MARK: - RESONANCE

struct ResonanceData: Codable {
    let dominantColorHex: String
    let frequency: Double
}

// MARK: - INPUT FRA SKIN

struct GuardianInput: Codable {
    let timestamp: Date
    let type: String
    let manifestationText: String?
}
