//
//  GTRCMProtocol.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import SwiftUI

// MARK: - GTRCM PROTOCOL V2.1 (The Ambient Update)

// --- 1. LOCAL INTERFACE ---

struct CoreSnapshot: Codable, Identifiable, Sendable {
    var id: UUID = UUID()
    let timestamp: Date
    let state: CoreState
    let expression: CoreExpression
    let resonance: ResonanceData
    let connectedNodes: [RemoteNodeStatus]
}

struct CoreState: Codable, Sendable {
    let trustLevel: Double
    let stressLevel: Double
    let entropy: Double
}

struct CoreExpression: Codable, Sendable {
    let textContent: String
    let isProcessing: Bool
}

struct ResonanceData: Codable, Sendable {
    let dominantColorHex: String
    let frequency: Double
}

struct GuardianInput: Codable, Sendable {
    let timestamp: Date
    let type: InputType
    let signalData: GuardianSignalData?
    let manifestationText: String?
    
    enum InputType: String, Codable, Sendable {
        case ambient       // NY: Kontinuerlig tilstedeværelse (koster ingenting)
        case signal        // Aktiv handling (koster/gir energi)
        case manifestation // Tekst (høy verdi)
    }
}

struct GuardianSignalData: Codable, Sendable {
    let waveShape: Double
    let wavelength: Double
    let activeColorHexes: [String]
}

// --- 2. NETWORK LAYER ---
// (Uendret resten av filen...)

struct RemoteNodeStatus: Codable, Identifiable, Sendable {
    let id: String
    let role: NodeRole
    let resonanceHex: String
    let latency: Double
    
    enum NodeRole: String, Codable, Sendable {
        case mobileCore
        case stationaryHub
        case fieldGenerator
    }
}

// --- 3. HELPERS ---

extension Color {
    func toHex() -> String {
        let uic = UIColor(self)
        guard let components = uic.cgColor.components, components.count >= 3 else { return "#000000" }
        let r = Float(components[0]); let g = Float(components[1]); let b = Float(components[2])
        return String(format: "#%02lX%02lX%02lX", lroundf(r * 255), lroundf(g * 255), lroundf(b * 255))
    }
    
    init(hex: String) {
        let hex = hex.trimmingCharacters(in: CharacterSet.alphanumerics.inverted)
        var int: UInt64 = 0
        Scanner(string: hex).scanHexInt64(&int)
        let a, r, g, b: UInt64
        switch hex.count {
        case 3: (a, r, g, b) = (255, (int >> 8) * 17, (int >> 4 & 0xF) * 17, (int & 0xF) * 17)
        case 6: (a, r, g, b) = (255, int >> 16, int >> 8 & 0xFF, int & 0xFF)
        default: (a, r, g, b) = (1, 1, 1, 0)
        }
        self.init(.sRGB, red: Double(r) / 255, green: Double(g) / 255, blue:  Double(b) / 255, opacity: Double(a) / 255)
    }
}
