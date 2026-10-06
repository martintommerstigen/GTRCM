//
//  CoreState.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

enum CoreRegime {
    case stable
    case metastable
    case unstable
    case collapsed
}

struct CoreState {

    // --- FELT-TILSTAND ---
    var coherence: Double
    var entropy: Double
    var temporalBias: Double

    // Historisk hukommelse
    var coherenceIntegral: Double
    var isCollapsed: Bool
    var regime: CoreRegime
    
    // 🔋 Metabolisme
    var energyReserve: Double
    var energyReservoir: Double

    // 🧬 ARVELIG GENOM
    var genome: CoreGenome

    // 🧬 Fenotype (utledet fra genom + livserfaring)
    var genomeCouplingBias: Double        // [-0.2 ... 0.2]
    var genomeNoiseSensitivity: Double    // [0.5 ... 1.5]
    var genomeMetabolicEfficiency: Double // [0.7 ... 1.3]

    // ============================================================
    // INIT MED ARV (ekte "fødsel")
    // ============================================================
    init(
        genome: CoreGenome,
        coherence: Double = 0.5,
        entropy: Double = 0.5,
        temporalBias: Double = 0.0
    ) {
        // 1. Grunntilstand
        self.coherence = coherence
        self.entropy = entropy
        self.temporalBias = temporalBias

        // 2. Historisk hukommelse
        self.coherenceIntegral = coherence
        self.isCollapsed = false
        self.regime = .metastable

        // 3. Metabolisme
        self.energyReserve = 1.0
        self.energyReservoir = 0.0

        // 4. Arvet genom (lagres direkte)
        self.genome = genome

        // 5. Genotype → fenotype (kun lokale variabler!)
        let bias = genome.biasVector()

        let coupling = CoreState.clampRange(
            bias.attract - bias.repel,
            min: -0.2,
            max: 0.2
        )

        let noise = CoreState.clampRange(
            1.0 + bias.explore - bias.integrate,
            min: 0.5,
            max: 1.5
        )

        let efficiency = CoreState.clampRange(
            1.0 + bias.integrate - bias.explore,
            min: 0.7,
            max: 1.3
        )

        // 6. Nå er det trygt å sette lagrede properties
        self.genomeCouplingBias = coupling
        self.genomeNoiseSensitivity = noise
        self.genomeMetabolicEfficiency = efficiency
    }

    // ============================================================
    // INIT UTEN GENOM (første generasjon / urcelle)
    // ============================================================
    init(
        coherence: Double = 0.5,
        entropy: Double = 0.5,
        temporalBias: Double = 0.0
    ) {
        let seedGenome = CoreGenome()

        self.init(
            genome: seedGenome,
            coherence: coherence,
            entropy: entropy,
            temporalBias: temporalBias
        )
    }

    // ============================================================
    // HJELPEFUNKSJONER (statisk for å unngå self i init)
    // ============================================================
    private static func clampRange(_ x: Double, min: Double, max: Double) -> Double {
        Swift.min(max, Swift.max(min, x))
    }
}
