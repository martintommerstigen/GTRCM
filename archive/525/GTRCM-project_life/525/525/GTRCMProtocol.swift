import Foundation
import SwiftUI

// MARK: - GTRCM PROTOCOL V2 (Open Horizon)
// Supports Mobile Core, Laptop Stations, and P2P fields.

// --- 1. LOCAL INTERFACE (CORE <-> SKIN) ---
// (Unchanged: This is the internal conversation on the device)

struct CoreSnapshot: Codable, Identifiable {
    var id: UUID = UUID()
    let timestamp: Date
    let state: CoreState
    let expression: CoreExpression
    let resonance: ResonanceData
    
    // Now: A list of connected nodes (Laptop, Server, Friends)
    let connectedNodes: [RemoteNodeStatus]
}

struct CoreState: Codable {
    let trustLevel: Double
    let stressLevel: Double
    let entropy: Double
}

struct CoreExpression: Codable {
    let textContent: String
    let isProcessing: Bool
}

struct ResonanceData: Codable {
    let dominantColorHex: String
    let frequency: Double
}

struct GuardianInput: Codable {
    let timestamp: Date
    let type: InputType
    let signalData: GuardianSignalData?
    let manifestationText: String?
    
    enum InputType: String, Codable {
        case signal
        case manifestation
    }
}

struct GuardianSignalData: Codable {
    let waveShape: Double
    let wavelength: Double
    let activeColorHexes: [String]
}


// --- 2. NETWORK LAYER (NODE <-> NODE / STATION / FIELD) ---
// This is the new layer that opens up for Laptop archives and SoMe.

struct GTRCMPacket: Codable {
    let protocolVersion: String = "2.0"
    let sourceNodeID: String // Anonymized hash or Public Key
    let targetNodeID: String? // nil = Broadcast (to everyone in the field)
    let type: PacketType
    let payload: Data // JSON-encoded content based on type
    
    enum PacketType: String, Codable {
        case handshake      // "Hi, who are you?"
        case emission       // "Here is my resonance (color/energy)"
        case archiveRequest // "Can you store this memory for me?" (Mobile -> Laptop)
        case fieldUpdate    // "Here is the weather" (Server -> Mobile)
    }
}

// --- 3. NODE DEFINITIONS (Roles) ---

struct RemoteNodeStatus: Codable, Identifiable {
    let id: String
    let role: NodeRole
    let resonanceHex: String
    let latency: Double
    
    enum NodeRole: String, Codable {
        case mobileCore     // Another phone (Friend/Peer)
        case stationaryHub  // Your Laptop (Archive/Sorting)
        case fieldGenerator // RTX Server (Weather)
    }
}

// --- 4. HANDSHAKE & CAPABILITIES ---
// When two devices meet, they exchange this.

struct NodeCapabilities: Codable {
    let canArchive: Bool       // Can I store large data? (Laptop = true)
    let canCompute: Bool       // Can I run heavy analysis? (Laptop = true)
    let isPublicField: Bool    // Am I a public meeting place? (RTX = true)
    let storageCapacity: Int   // GB available (for archiving)
}

// --- 5. DATA PAYLOADS ---

// What you send to the RTX machine (Anonymous)
struct FieldEmission: Codable {
    let resonanceHex: String
    let energyOutput: Double
}

// What you send to your Laptop (Private backup)
struct MemoryBlock: Codable {
    let id: UUID
    let timestamp: Date
    let fullTextContent: String
    let signalSnapshot: GuardianSignalData
    // Here we can later add images, audio, or neural weights
}

// --- 6. HELPERS ---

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
