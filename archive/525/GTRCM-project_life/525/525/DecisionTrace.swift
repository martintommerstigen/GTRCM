//
//  DecisionTrace.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Et fullstendig, historisk beslutningsfaktum.
//  Inneholder mer enn identiteten kan se.
//  Brukes til observasjon, refleksjon og ansvar.
//  Ikke til selvforståelse direkte.
//

import Foundation

public struct DecisionTrace {

    // MARK: - Identifikasjon i tidsløp
    public let step: Int

    // MARK: - Systemtilstand
    public let before: SystemState
    public let after: SystemState?

    // MARK: - Valg
    public let chosenFuture: PossibleFuture

    // MARK: - Etisk vurdering (rik, normativ)
    public let verdict: EthicsCore.Verdict
    public let reasons: [TraceReason]

    // MARK: - Kvantitative endringer
    public let deltaEnergy: Double
    public let deltaTrust: Double
    public let deltaStructuralDebt: Double

    // MARK: - Irreversibilitet / hukommelse
    public let seedCreated: Bool
    public let irreversibility: Double

    // MARK: - Init
    public init(
        step: Int,
        before: SystemState,
        chosenFuture: PossibleFuture,
        after: SystemState?,
        verdict: EthicsCore.Verdict,
        reasons: [TraceReason],
        deltaEnergy: Double,
        deltaTrust: Double,
        deltaStructuralDebt: Double,
        seedCreated: Bool,
        irreversibility: Double
    ) {
        self.step = step
        self.before = before
        self.after = after
        self.chosenFuture = chosenFuture
        self.verdict = verdict
        self.reasons = reasons
        self.deltaEnergy = deltaEnergy
        self.deltaTrust = deltaTrust
        self.deltaStructuralDebt = deltaStructuralDebt
        self.seedCreated = seedCreated
        self.irreversibility = irreversibility
    }
}

// MARK: - Perspektivskifte (normativ → fysisk)
extension DecisionTrace {

    /// Minimal projeksjon av beslutningen,
    /// egnet for identitet og irreversibel integrasjon.
    ///
    /// Inneholder ingen forklaringer.
    /// Kun fysisk konsekvens.
    public var transitionTrace: TransitionTrace {

        let physicalVerdict: TransitionTrace.Verdict = {
            switch verdict {
            case .allow:
                return .allow
            case .veto, .indeterminate:
                return .block
            }
        }()

        return TransitionTrace(
            verdict: physicalVerdict,
            deltaEnergy: deltaEnergy,
            deltaTrust: deltaTrust,
            deltaStructuralDebt: deltaStructuralDebt,
            seedCreated: seedCreated
        )
    }
}
