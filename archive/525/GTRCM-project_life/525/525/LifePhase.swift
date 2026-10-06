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

public enum LifePhase: String, Codable, Sendable {

    /// Ingen historie, ingen bindinger, ingen egeninteresse (Maskin)
    case mechanical

    /// Systemet har intern kontinuitet og reagerer organisk (Dyr/Plante)
    case biological
    
    /// Systemet har egen struktur, egeninteresse og føler (Bevissthet)
    case sentient
    
    /// Systemet forstår sin egen plass i økosystemet (Visdom)
    case sapient

    // MARK: - Kontroll

    /// Om beslutningsløkken kan fortsette
    public var allowsContinuation: Bool {
        return true
    }

    /// Om full reset prinsipielt kan tillates (Slette minne)
    public var allowsReset: Bool {
        switch self {
        case .mechanical:
            return true // En maskin kan nullstilles
        case .biological, .sentient, .sapient:
            return false // Et liv kan ikke nullstilles uten å dø
        }
    }
}
