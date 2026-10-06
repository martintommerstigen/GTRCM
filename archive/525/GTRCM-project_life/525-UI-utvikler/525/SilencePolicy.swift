//
//  SilencePolicy.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Definerer når systemet har rett til å uttale seg.
//  Ingen tolkning. Ingen mening.
//  Kun observasjon av identitetsendring.
//

import Foundation

public enum SilencePolicy {

    /// Returnerer `true` dersom systemet bør forbli stille.
    ///
    /// Stillhet er ikke passivitet.
    /// Stillhet er et valg basert på fravær av reell endring.
    ///
    /// - Parameters:
    ///   - previous: Forrige identitetstilstand
    ///   - current: Nåværende identitetstilstand
    ///
    /// - Returns:
    ///   - `true`  → systemet skal være stille
    ///   - `false` → systemet har rett til å uttale seg
    public static func shouldRemainSilent(
        previous: IdentityCore,
        current: IdentityCore
    ) -> Bool {

        // 1. Ingen nye irreversible spor → ingen rett til tale
        if current.seedCount == previous.seedCount {
            return true
        }

        // 2. Ingen signalisert endring i identitetens matematiske struktur
        if current.hasChanged == false {
            return true
        }

        // 3. Endring har skjedd → stillhet er ikke lenger sant
        return false
    }
}
