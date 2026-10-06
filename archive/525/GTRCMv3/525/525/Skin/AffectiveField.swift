//
//  AffectiveField.swift
//

import Foundation

struct AffectiveState {
    var arousal: Float
    var valence: Float
    var tension: Float
}

final class AffectiveField {

    private(set) var state = AffectiveState(arousal: 0, valence: 0, tension: 0)

    private var coherenceSmooth: Float = 0
    private var previousCoherence: Float = 0

    func update(from core: CoreState) {

        let coherence = Float(core.coherence)

        coherenceSmooth = lerp(coherenceSmooth, coherence, 0.3)

        let tension = abs(coherenceSmooth - 0.5) * 2.0

        // 🔥 DELTA (bevegelse)
        let delta = abs(coherence - previousCoherence)
        previousCoherence = coherence

        // 🔥 BASELINE (nivå)
        let baseline = coherence

        // 🔥 KOMBINASJON (kritisk!)
        let arousal =
            (baseline * 0.4) +   // kontinuerlig energi
            (tension * 0.3) +    // spenning
            (delta * 1.5)        // endring

        state = AffectiveState(
            arousal: clamp(arousal),
            valence: clamp(coherenceSmooth),
            tension: clamp(tension)
        )

        print("""
        [AFFECT]
        coherence: \(coherence)
        arousal: \(state.arousal)
        tension: \(state.tension)
        delta: \(delta)
        """)
    }

    private func lerp(_ a: Float, _ b: Float, _ t: Float) -> Float {
        a + (b - a) * t
    }

    private func clamp(_ v: Float) -> Float {
        max(0, min(v, 1))
    }
}
