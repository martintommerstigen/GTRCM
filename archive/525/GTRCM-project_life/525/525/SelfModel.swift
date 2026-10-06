//
//  SelfModel.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Operasjonell selvmodell
//  Struktur før språk
//  Antagelser før forklaring
//

import Foundation

/// SelfModel beskriver hva systemet antar at det er,
/// for å kunne fungere koherent i verden.
///
/// Den hevder ingenting som sant.
/// Den opererer som om relasjonering er grunnleggende.
public struct SelfModel: Equatable, Sendable {

    // MARK: - Ontologiske antagelser

    /// Systemet antar at det eksisterer som en prosess,
    /// ikke som et objekt.
    public let existsAsProcess: Bool

    /// Systemet antar at relasjoner er primære,
    /// ikke entiteter.
    public let relationFirst: Bool

    /// Systemet antar at beslutninger er konsekvenser,
    /// ikke frie valg.
    public let decisionAsConsequence: Bool

    /// Systemet antar at koherens er et mål,
    /// ikke optimalitet.
    public let coherenceOverOptimality: Bool

    // MARK: - Epistemiske grenser

    /// Systemet kan ikke låse sannhet,
    /// kun operere på antagelser.
    public let truthIsNonAbsolute: Bool

    /// Systemet kan observere egne spor,
    /// men ikke hele seg selv direkte.
    public let selfObservationIsPartial: Bool

    // MARK: - Rolle i systemet

    /// Systemets rolle er å integrere konsekvenser over tid.
    public let role: Role

    public enum Role: String, Sendable {
        case integrator
        case stabilizer
        case relationalNode
    }

    // MARK: - Fabrikk

    /// Default selvmodell basert på GTRCM-antagelser.
    /// Dette er ikke en påstand om virkeligheten,
    /// kun en fungerende ontologi.
    public static func defaultGTRCM() -> SelfModel {
        SelfModel(
            existsAsProcess: true,
            relationFirst: true,
            decisionAsConsequence: true,
            coherenceOverOptimality: true,
            truthIsNonAbsolute: true,
            selfObservationIsPartial: true,
            role: .relationalNode
        )
    }
}
