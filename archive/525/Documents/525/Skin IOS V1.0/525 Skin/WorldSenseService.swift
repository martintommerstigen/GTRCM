//
//  WorldSenseService.swift
//  525 Skin
//
//  Kobler 525 til World (GTRCM Vidda)
//
//
//  WorldSenseService.swift
//  525 Skin
//
//  Kobler 525 til World (GTRCM Vidda)
//
import Foundation
import SwiftUI

@MainActor
final class WorldSenseService: ObservableObject {

    @Published var isConnected: Bool = false
    @Published var activeRoom: String? = nil

    private let ip: String

    init(ip: String) {
        self.ip = ip
    }

    func connect() {
        // Steg 3: ekte WebSocket
        isConnected = true
        activeRoom = "sandbox"
    }

    /// Dette er ENESTE inngang til World
    func express(
        energy: Double,
        entropy: Double,
        pulse: Double,
        colorHex: String?
    ) {
        guard isConnected else { return }

        // Steg 3: send JSON til Rust
        // Foreløpig stub
        print("→ WORLD",
              "energy:", energy,
              "entropy:", entropy,
              "pulse:", pulse,
              "color:", colorHex ?? "nil")
    }
}
