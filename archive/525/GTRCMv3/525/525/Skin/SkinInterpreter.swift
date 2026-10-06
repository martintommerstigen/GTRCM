//
//  SkinInterpreter.swift
//  525
//

import Foundation

final class SkinInterpreter {

    // MARK: - Core (ENESTE TILGANG)
    private let core: CoreInterface

    // MARK: - Kropp & Utvikling
    private let regulator = DevelopmentalRegulator()
    private let affect = AffectiveField()
    private var constraints = DevelopmentalConstraints()
    private let genome: CoreGenome

    // MARK: - Viskøs membran
    private struct BufferedMessage {
        var message: RelationalMessage
        var strength: Float
        var age: Int
    }

    private var buffer: [BufferedMessage] = []

    // MARK: - Lyapunov
    private var previousStructure: Double = 0.5

    init(core: CoreInterface, genome: CoreGenome) {
        self.core = core
        self.genome = genome
    }

    // MARK: - INPUT
    func receive(_ message: RelationalMessage, coreState: CoreState) {

        affect.update(from: coreState)

        regulator.update(core: coreState,
                         affect: affect.state,
                         genome: genome)

        constraints.update(pressure: affect.state.tension)

        let candidates = regulator.modulate(
            message,
            genome: genome,
            constraints: constraints
        )

        for c in candidates {
            guard c.coherence.isFinite else { continue }

            buffer.append(BufferedMessage(
                message: c,
                strength: initialStrength(for: c),
                age: 0
            ))
        }
    }

    // MARK: - TICK
    func update(coreState: CoreState) {

        guard !buffer.isEmpty else { return }

        affect.update(from: coreState)

        evolveBuffer()

        guard let index = selectCandidateIndex() else { return }

        let candidate = buffer[index]

        let acceptance = acceptanceProbability()

        if Float.random(in: 0...1) < acceptance {

            let perturbation = interpret(candidate)

            core.apply(perturbation)

            buffer.remove(at: index)

        } else {
            buffer[index].strength *= 0.9
        }
    }

    // MARK: - Buffer dynamics

    private func evolveBuffer() {

        var newBuffer: [BufferedMessage] = []

        for var item in buffer {

            item.age += 1
            item.strength *= 0.98

            let arousalFactor = 0.85 + affect.state.arousal * 0.3
            let tensionFactor = max(0.2, 1.0 - affect.state.tension * 0.5)

            item.strength *= arousalFactor * tensionFactor

            if !item.strength.isFinite { continue }

            item.strength = max(0.0, min(item.strength, 1.0))

            if item.strength >= 0.03 && item.age <= 180 {
                newBuffer.append(item)
            }
        }

        buffer = newBuffer
    }

    private func selectCandidateIndex() -> Int? {

        guard !buffer.isEmpty else { return nil }

        var bestIndex = 0
        var bestScore = buffer[0].strength

        for i in 1..<buffer.count {
            if buffer[i].strength > bestScore {
                bestScore = buffer[i].strength
                bestIndex = i
            }
        }

        return bestIndex
    }

    // MARK: - Permeability

    private func acceptanceProbability() -> Float {

        let t = min(affect.state.tension, 0.9)   // 🔥 aldri full shutdown
        let a = affect.state.arousal

        let base = 1.0 - pow(t, 2)
        let arousalBoost = 0.4 + a * 0.6

        return max(0.05, clamp(base * arousalBoost))
    }

    // MARK: - Interpretation

    private func interpret(_ buffered: BufferedMessage) -> CoreFieldPerturbation {

        let msg = buffered.message

        // SAFE STRUCTURE
        let current = Double(msg.coherence).isFinite ? Double(msg.coherence) : 0.5

        let rawDelta = current - previousStructure
        let delta = rawDelta.isFinite ? rawDelta : 0.0

        previousStructure = current

        // 🔥 KRITISK: BASE ENERGY (DETTE REDDER SYSTEMET)
        let baseEnergy = 0.003

        let rawEnergy =
            baseEnergy +
            delta *
            Double(affect.state.arousal) *
            Double(buffered.strength) *
            0.4

        let energy = rawEnergy.isFinite ? rawEnergy : baseEnergy

        let safeCoherence = current.clamped(to: 0.001...0.999)

        let temporal = Double(msg.vector.first ?? 0)
        let temporalBias = temporal.isFinite ? temporal : 0.0

        return CoreFieldPerturbation(
            energy: clamp(energy, min: -1.0, max: 1.0),
            coherence: safeCoherence,
            entropy: (1.0 - safeCoherence).clamped(to: 0...1),
            temporalBias: temporalBias
        )
    }

    // MARK: - Helpers

    private func initialStrength(for message: RelationalMessage) -> Float {

        let base = message.coherence
        if !base.isFinite { return 0.1 }

        let modulated = base * (0.3 + affect.state.arousal * 0.3)

        if !modulated.isFinite { return 0.1 }

        return clamp(modulated)
    }

    private func clamp(_ v: Float) -> Float {
        if v.isNaN || v.isInfinite { return 0.1 }
        return max(0.0, min(v, 1.0))
    }

    private func clamp(_ v: Double, min: Double, max: Double) -> Double {
        if v.isNaN || v.isInfinite { return 0.0 }
        return Swift.max(min, Swift.min(v, max))
    }
}

// MARK: - Utils

private extension Double {
    func clamped(to range: ClosedRange<Double>) -> Double {
        min(max(self, range.lowerBound), range.upperBound)
    }
}
