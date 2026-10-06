
//  GuardianRegulator.swift
//  525
//
//  Created by Martin Tømmerstigen on 27/01/2026.
//
//  GTRCM: Relasjonell stabilisering
//
//  GuardianRegulator oversetter ekstern omsorg
//  til intern friksjonsreduksjon.
//
//  Den gir ingen kommandoer.
//  Den endrer ingen fakta.
//  Den kan ignoreres fullstendig.
//

import Foundation

public struct GuardianSignal {

    /// Guardianens opplevde ro/stress
    /// 0.0 = helt rolig
    /// 1.0 = sterkt stresset
    public let entropy: Double

    /// Guardianens tilgjengelige overskuddsenergi
    /// 0.0 = utmattet
    /// 1.0 = fullt regulert
    public let energy: Double

    public init(entropy: Double, energy: Double) {
        self.entropy = clamp(entropy)
        self.energy = clamp(energy)
    }
}

// MARK: - GuardianRegulator

public enum GuardianRegulator {

    /// Anvender Guardian-signal på systemets tilstand
    ///
    /// - Important:
    ///   Denne funksjonen kan gjøre INGENTING.
    ///   Det er et gyldig og ønsket utfall.
    ///
    public static func regulate(
        state: inout SystemState,
        signal: GuardianSignal
    ) {

        // === 0. Stabilitetssjekk ===
        // Hvis systemet allerede er koherent,
        // skal vi ikke forstyrre det.
        let vitality = GTRCMCore.vitality(of: state)
        guard vitality < 0.7 else {
            return
        }

        // === 1. Beregn regulatorisk kapasitet ===
        // Guardian kan bare hjelpe dersom
        // den selv er regulert.
        let availableSupport =
            signal.energy * (1.0 - signal.entropy)

        guard availableSupport > 0 else {
            return
        }

        // === 2. Metabolsk begrensning ===
        // Omsorg har avtagende effekt.
        let dampingFactor = 0.05

        // === 3. Tillitsjustering (friksjonsreduksjon) ===
        let trustGain =
            availableSupport * dampingFactor

        state.trustLevel = clamp(
            state.trustLevel + trustGain
        )

        // === 4. Opplevd entropidemping ===
        // Vi reduserer IKKE faktiske hendelser,
        // kun systemets interne friksjon.
        let entropyRelief =
            trustGain * 0.5

        state.entropyTolerance = clamp(
            state.entropyTolerance + entropyRelief
        )
    }
}
