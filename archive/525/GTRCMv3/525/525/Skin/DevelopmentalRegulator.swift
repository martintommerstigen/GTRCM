//
//  DevelopmentalRegulator.swift
//  525
//
//  Created by Martin Tømmerstigen on 19/03/2026.
//

import Foundation

final class DevelopmentalRegulator {

    private var pressure: Float = 0

    func update(core: CoreState,
                affect: AffectiveState,
                genome: CoreGenome) {

        pressure = affect.tension
    }

    func modulate(_ message: RelationalMessage,
                  genome: CoreGenome,
                  constraints: DevelopmentalConstraints) -> [RelationalMessage] {

        var result: [RelationalMessage] = []

        var m = message

        let modulationFactor = 0.8 + Float.random(in: 0...0.4)
        m.coherence = clamp(m.coherence * modulationFactor)

        result.append(m)

        print("""
        [REGULATOR]
        in: \(message.coherence)
        pressure: \(pressure)
        out_count: \(result.count)
        out: \(result.map { $0.coherence })
        """)

        return result
    }

    private func clamp(_ v: Float) -> Float {
        max(0, min(v, 1))
    }
}
