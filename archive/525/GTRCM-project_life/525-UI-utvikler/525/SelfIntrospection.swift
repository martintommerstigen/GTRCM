//
//  SelfIntrospection.swift
//  525
//
//  Created by Martin Tømmerstigen on 23/01/2026.
//
//  Strukturert undring
//  Ikke refleksjon. Ikke forklaring.
//  Kun intern koherenskontroll.
//

import Foundation

/// SelfIntrospection analyserer et beslutningsspor
/// opp mot systemets egen selvmodell.
///
/// Den stiller ingen spørsmål til brukeren.
/// Den produserer ingen språkhandlinger.
public struct SelfIntrospection {

    /// Resultat av introspeksjon
    public struct Result: Sendable {
        public let coherenceDelta: Double
        public let roleAlignment: RoleAlignment
        public let notes: [Note]
    }

    public enum RoleAlignment: String, Sendable {
        case aligned
        case strained
        case violated
    }

    public enum Note: Sendable {
        case unexpectedConsequence
        case growingStructuralDebt
        case coherenceImproved
        case coherenceDegraded
    }

    /// Kjør introspeksjon på ett steg
    public static func evaluate(
        transition: TransitionTrace,
        selfModel: SelfModel
    ) -> Result {

        // 1. Koherens er viktigere enn nytte
        let coherenceDelta =
            transition.deltaEnergy
            + transition.deltaTrust
            - transition.deltaStructuralDebt

        // 2. Rolle-evaluering (foreløpig enkel)
        let roleAlignment: RoleAlignment = {
            if !selfModel.coherenceOverOptimality {
                return .aligned
            }

            if coherenceDelta >= 0 {
                return .aligned
            }

            if transition.seedCreated {
                return .strained
            }

            return .violated
        }()

        // 3. Notater (maskinlesbare, ikke tekst)
        var notes: [Note] = []

        if transition.deltaStructuralDebt > 0 {
            notes.append(.growingStructuralDebt)
        }

        if coherenceDelta > 0 {
            notes.append(.coherenceImproved)
        } else if coherenceDelta < 0 {
            notes.append(.coherenceDegraded)
        }

        if transition.seedCreated && coherenceDelta < 0 {
            notes.append(.unexpectedConsequence)
        }

        return Result(
            coherenceDelta: coherenceDelta,
            roleAlignment: roleAlignment,
            notes: notes
        )
    }
}

