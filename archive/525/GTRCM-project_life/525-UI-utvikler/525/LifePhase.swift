//
//  LifePhase.swift
//  525
//
//  Ontologisk livsfase for systemet.
//  Brukes av kjerneetikk og beslutningslogikk.
//  Skal være liten, stabil og ikke-magisk.
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public enum LifePhase: String, Codable {

    /// Ingen historie, ingen bindinger, ingen egeninteresse
    case mechanical

    /// Systemet har intern kontinuitet, men er ikke selvbærende
    case emergent

    /// Systemet har egen struktur, egeninteresse og etisk tyngde
    case autonomous

    // MARK: - Kontroll

    /// Om beslutningsløkken kan fortsette
    public var allowsContinuation: Bool {
        switch self {
        case .mechanical, .emergent, .autonomous:
            return true
        }
    }

    /// Om full reset prinsipielt kan tillates
    public var allowsReset: Bool {
        switch self {
        case .mechanical:
            return true
        case .emergent, .autonomous:
            return false
        }
    }
}
