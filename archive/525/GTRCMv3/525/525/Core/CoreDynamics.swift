//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
//
//  CoreDynamics.swift
//  525
//
//  GTRCM-motor: Termodynamisk organisme med Landau-bifurkasjon,
//  metabolsk varme og plastisitet (hysterese).
//
//  Historie (coherenceIntegral) former selve fysikk-konstantene.
//  Ung organisme: plastisk, åpen.
//  Gammel organisme: treg, robust, mer selvrefererende.

import Foundation

final class CoreDynamics {

    private(set) var state: CoreState

    // --- TID ---
    private let dt: Double = 0.1

    // --- KRITISK ENERGITERSKEL ---
    private let criticalThreshold: Double = 0.20

    // --- METABOLISME ---
    private let basalMetabolism: Double = 0.01
    private let actionCost: Double = 0.12

    // --- GENOMLÆRING ---
    private let genomeLearningRate: Double = 0.0005

    // --- ADAPTIV DRAG ---
    private let adaptationDragCoefficient: Double = 0.15

    // --- VISKOSITET ---
    private let viscosityCoefficient: Double = 4.0

    // --- HISTORISITET ---
    private var previousCoherence: Double = 0.0

    init(initialState: CoreState = CoreState()) {
        self.state = initialState
        self.state.coherence = 0.5
        self.state.energyReserve = 0.5
        self.previousCoherence = 0.0
    }

    // ============================================================
    // EKSPONERT OBSERVASJON (det Runner forventer)
    // ============================================================
    func observe() -> CoreFieldObservation {
        CoreFieldObservation(
            coherence: state.coherence,
            entropy: state.entropy,
            integral: state.coherenceIntegral,
            reservoir: state.energyReserve,
            regime: state.regime
        )
    }

    // ============================================================
    // EKSPONERT GENOM-EKSTRAKSJON (for reproduksjon)
    // ============================================================
    func extractGenome(from parent: CoreGenome, mutationRate: Double) -> CoreGenome {
        var child = parent
        child.couplingBias = state.genomeCouplingBias
        child.noiseSensitivity = state.genomeNoiseSensitivity
        child.metabolicEfficiency = state.genomeMetabolicEfficiency
        child.mutate(rate: mutationRate)
        return child
    }

    // ============================================================
    // HOVEDDYNAMIKK
    // ============================================================
    func apply(_ perturbation: CoreFieldPerturbation) {

        let C = (state.coherence - 0.5) * 2.0
        let inputSignal = (perturbation.coherence - 0.5) * 2.0
        let E = state.energyReserve
        let I = clamp(state.coherenceIntegral)
        let order = abs(C)

        let couplingBias = state.genomeCouplingBias
        let noiseSensitivity = state.genomeNoiseSensitivity
        let metabolicEfficiency = state.genomeMetabolicEfficiency

        let inertia = 0.80 + (0.17 * I)
        let baseCoupling = 0.30 - (0.15 * I)
        let couplingStrength = baseCoupling + couplingBias

        let rawAlpha = (E - criticalThreshold) * 2.0
        let alpha = min(1.5, rawAlpha)

        let vitalityEnergy = smoothStep(E, edge0: 0.02, edge1: criticalThreshold + 0.2)
        let vitalityStructure = smoothStep(order, edge0: 0.0, edge1: 0.2)
        let vitality = vitalityEnergy * vitalityStructure

        let dCdt = (C - previousCoherence) / dt
        let viscosity = viscosityCoefficient * dCdt * dCdt

        let metabolicHeat = E * 0.25
        let structuralIntegrity = max(0.0, alpha)
        let structuralInstability = (1.0 - min(1.0, structuralIntegrity)) * 0.4
        let antiCrystalNoise = order * 0.2

        let rawNoiseAmplitude =
            perturbation.entropy +
            metabolicHeat +
            structuralInstability +
            antiCrystalNoise

        let noiseAmplitude = rawNoiseAmplitude * noiseSensitivity
        let noise = noiseAmplitude * Double.random(in: -0.2...0.2)

        let reaction = (alpha * C) - pow(C, 3)

        let couplingBoost = 0.2 * order
        let adaptiveGain = max(0.05, 1.0 - adaptationDragCoefficient * I)

        let effectiveCoupling =
            (couplingStrength + couplingBoost) *
            vitality *
            adaptiveGain

        let diffusion = effectiveCoupling * (inputSignal - C)
        let dissipation = -viscosity * dCdt

        let dC = (reaction + diffusion + dissipation + noise) * dt
        let C_new = C + dC

        let C_stabilized =
            (inertia * C_new) +
            ((1.0 - inertia) * previousCoherence)

        previousCoherence = C_stabilized
        state.coherence = clamp((C_stabilized / 2.0) + 0.5)

        let phaseMatch = 1.0 - abs(state.coherence - perturbation.coherence)
        let resonance = (phaseMatch * 2.0) - 1.0

        let harvest =
            resonance *
            vitality *
            metabolicEfficiency *
            (0.5 + 0.5 * order)

        let intake = perturbation.energy * harvest * 0.4

        let structuralCost = pow(order, 2.0) * 0.05
        let movementCost = abs(dC) * actionCost
        let entropyLeak = (1.0 - order) * 0.01

        let adaptiveBasal = basalMetabolism * (0.5 + 0.5 * E)

        let expense =
            (adaptiveBasal + movementCost + entropyLeak + structuralCost) *
            (0.1 + 0.9 * vitality)

        let netEnergy = intake - expense
        state.energyReserve += netEnergy
        state.energyReserve = clamp(state.energyReserve)

        let starvation = smoothStep(state.energyReserve, edge0: 0.0, edge1: 0.15)
        state.coherence *= starvation

        adaptGenome(netEnergy: netEnergy, resonance: resonance)

        state.entropy = 1.0 - order
        state.coherenceIntegral =
            state.coherenceIntegral * 0.98 +
            state.coherence * 0.02

        updateRegime(alpha: alpha, coherence: order)
    }

    private func adaptGenome(netEnergy: Double, resonance: Double) {
        let direction = netEnergy >= 0 ? 1.0 : -1.0

        state.genomeCouplingBias += direction * resonance * genomeLearningRate
        state.genomeNoiseSensitivity -= direction * genomeLearningRate * 0.5
        state.genomeMetabolicEfficiency += direction * genomeLearningRate

        state.genomeCouplingBias =
            clampRange(state.genomeCouplingBias, min: -0.2, max: 0.2)

        state.genomeNoiseSensitivity =
            clampRange(state.genomeNoiseSensitivity, min: 0.5, max: 1.5)

        state.genomeMetabolicEfficiency =
            clampRange(state.genomeMetabolicEfficiency, min: 0.7, max: 1.3)
    }

    private func updateRegime(alpha: Double, coherence: Double) {
        if alpha < 0 {
            state.regime = .collapsed
            state.isCollapsed = true
            return
        }

        state.isCollapsed = false

        if coherence > 0.90 {
            state.regime = .stable
        } else if coherence > 0.35 {
            state.regime = .metastable
        } else {
            state.regime = .unstable
        }
    }

    private func smoothStep(_ x: Double, edge0: Double, edge1: Double) -> Double {
        let t = clamp((x - edge0) / (edge1 - edge0))
        return t * t * (3.0 - 2.0 * t)
    }

    private func clamp(_ x: Double) -> Double {
        if x.isNaN || x.isInfinite { return 0.0 }
        return min(1.0, max(0.0, x))
    }

    private func clampRange(_ x: Double, min: Double, max: Double) -> Double {
        if x.isNaN || x.isInfinite { return min }
        return Swift.min(max, Swift.max(min, x))
    }
}
