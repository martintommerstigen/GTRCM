//
//  GTRCMProtocol.swift
//  525 Skin
//
//  KANONISK PROTOKOLL – ENESTE KILDE TIL SANNHET
//

import Foundation
import SwiftUI

// MARK: - CORE SNAPSHOT

struct CoreSnapshot: Codable, Identifiable {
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
        expression: CoreExpression(
            textContent: "Søker felt…",
            isProcessing: true
        ),
        resonance: ResonanceData(
            dominantColorHex: "#1A0000",
            frequency: 0.1
        ),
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

// MARK: - INPUT (SKIN → CORE)

struct GuardianInput: Codable {
    let timestamp: Date
    let type: InputType
    let manifestationText: String?

    enum InputType: String, Codable {
        case ambient
        case signal
        case manifestation
    }
}

// MARK: - WORLD PACKET (UDP)

struct WorldPacketV0 {
    let roomType: UInt8
    let pressure: Float
    let color: Color
    let inertia: Float

    init?(from data: Data) {
        guard data.count >= 26 else { return nil }

        self.roomType = data[1]
        self.pressure = data.withUnsafeBytes { $0.load(fromByteOffset: 2, as: Float.self) }

        let r = data.withUnsafeBytes { $0.load(fromByteOffset: 6, as: Float.self) }
        let g = data.withUnsafeBytes { $0.load(fromByteOffset: 10, as: Float.self) }
        let b = data.withUnsafeBytes { $0.load(fromByteOffset: 14, as: Float.self) }

        self.color = Color(red: Double(r), green: Double(g), blue: Double(b))
        self.inertia = data.withUnsafeBytes { $0.load(fromByteOffset: 22, as: Float.self) }
    }
}
