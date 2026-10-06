//
//  GTRCMCore.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
import Foundation

// MARK: - GTRCM Core Mechanics
//
// General Theory of Relationing Coherent Mechanics
//
// GTRCMCore er IKKE systemets tilstand.
// GTRCMCore er fysikken som evaluerer konsekvenser
// gitt en SystemState.
//
// SystemState = ontologi (hva er)
// GTRCMCore   = dynamikk  (hva skjer)

public enum GTRCMCore {

    // MARK: - Koherens

    /// Systemisk koherens
    /// Avledet av tilgjengelig energi, tillit og irreversibel gjeld
    /// C ≥ 0
    public static func coherence(of state: SystemState) -> Double {
        let relationalStrength = state.energyReserve * state.trustLevel
        let debtPenalty = 1.0 - min(state.structuralDebt, 1.0)
        return max(0.0, relationalStrength * debtPenalty)
    }

    // MARK: - Entropi

    /// Systemisk entropi
    /// Operativ støy som følger av energitap og mistillit
    /// E ∈ [0,1]
    ///
    /// Viktig:
    /// Entropi er IKKE bare tap,
    /// men friksjon i prediksjon og koordinasjon.
    public static func entropy(of state: SystemState) -> Double {
        let energyLoss = 1.0 - state.energyReserve
        let mistrust   = 1.0 - state.trustLevel
        return max(0.0, min(1.0, energyLoss * mistrust))
    }

    // MARK: - Feltkvalitet

    /// Normalisert feltkvalitet
    /// Relasjonell bærekraft
    /// F ∈ [0,1]
    public static func fieldQuality(of state: SystemState) -> Double {
        let c = coherence(of: state)
        let e = entropy(of: state)
        let denom = c + e
        return denom > 0 ? c / denom : 0
    }

    // MARK: - Vitalitet

    /// Operativ levedyktighet i nåtid
    ///
    /// Vitalitet er ikke energi alene,
    /// men evnen til å handle koherent.
    public static func vitality(of state: SystemState) -> Double {
        fieldQuality(of: state)
    }

    // MARK: - Etisk mekanikk

    /// Termodynamisk etisk port (veto-mekanisme)
    ///
    /// Returnerer false dersom en overgang
    /// påfører systemet irreversibelt tap
    /// i koherens.
    public static func ethicalGate(
        before: SystemState,
        after: SystemState
    ) -> Bool {

        let coherenceLoss =
            coherence(of: after) < coherence(of: before)

        let entropySpike =
            entropy(of: after) - entropy(of: before) > before.entropyTolerance

        let debtIncrease =
            after.structuralDebt > before.structuralDebt

        // Systemtruende dersom irreversibel skade
        if debtIncrease && (coherenceLoss || entropySpike) {
            return false
        }

        return true
    }

    // MARK: - Levedyktighet

    /// Minimumsgrense for operativ eksistens
    public static func isViable(_ state: SystemState) -> Bool {
        vitality(of: state) > 0.3
    }

    /// Krever umiddelbart etisk veto
    public static func requiresVeto(_ state: SystemState) -> Bool {
        vitality(of: state) < 0.15 || state.structuralDebt >= 1.0
    }
    // MARK: - Ontologisk livsfase

    public static func lifePhase(
        state: SystemState,
        tensor: RelationTensor
    ) -> LifePhase {

        // Ingen historie, ingen gjeld → mekanisk system
        if tensor.seedCount == 0 && state.structuralDebt == 0 {
            return .mechanical
        }

        // Historie finnes, men systemet kan ikke fullt beskytte seg
        if tensor.seedCount > 0 && state.structuralDebt > 0 {
            if requiresVeto(state) == false {
                return .emergent
            }
            return .autonomous
        }

        // Relasjonell binding (forberedt, ikke aktivert ennå)
        if tensor.hasExternalBindings {
            return .emergent
        }

        return .mechanical
    }
}
