//
// TransitionTrace.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
import Foundation

/// Minimal, fysisk overgang.
/// Ingen normativ etikk. Ingen forklaring.
/// Kun det som faktisk skjedde.
public struct TransitionTrace {

    public enum Verdict {
        case allow
        case block
    }

    public let verdict: Verdict

    public let deltaEnergy: Double
    public let deltaTrust: Double
    public let deltaStructuralDebt: Double

    public let seedCreated: Bool

    public init(
        verdict: Verdict,
        deltaEnergy: Double,
        deltaTrust: Double,
        deltaStructuralDebt: Double,
        seedCreated: Bool
    ) {
        self.verdict = verdict
        self.deltaEnergy = deltaEnergy
        self.deltaTrust = deltaTrust
        self.deltaStructuralDebt = deltaStructuralDebt
        self.seedCreated = seedCreated
    }
}
