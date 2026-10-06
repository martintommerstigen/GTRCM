//
//  Core_Interaction.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import Foundation

struct Core_Interaction {

    static let ALPHA: Float = 0.05
    static let BETA: Float = 0.02
    static let MAX_NORM: Float = 2.0

    static func step(field: Core_Field) -> Core_Field {

        var next = field.nodes

        for i in field.nodes.indices {

            var interaction = Core_Tensor(v: .zero)
            var coherenceSum: Float = 0
            var count: Float = 0

            let ti = field.nodes[i].tensor

            for j in field.nodes.indices where i != j {

                let tj = field.nodes[j].tensor

                let cij = Core_Coherence.pair(ti, tj)

                // 🔥 Relasjonell vekting (ikke likhet = mer effekt)
                let k = (1.0 - abs(cij))

                let diff = tj.sub(ti).scale(k)

                interaction = interaction.add(diff)

                coherenceSum += cij
                count += 1
            }

            let c_i = count > 0 ? coherenceSum / count : 0

            // 🔥 hoveddynamikk
            var updated = ti
                .add(interaction.scale(ALPHA))
                .sub(ti.scale(BETA * (1.0 - c_i)))

            // 🔥 deterministisk drift (ikke random noise)
            let drift = SIMD3<Float>(
                sin(Float(i) * 0.013),
                cos(Float(i) * 0.017),
                sin(Float(i) * 0.019)
            ) * 0.002

            updated = updated.add(Core_Tensor(v: drift))

            // 🔥 begrens – IKKE normaliser bort struktur
            let n = updated.norm()
            if n > MAX_NORM {
                updated = updated.scale(MAX_NORM / n)
            }

            next[i].tensor = updated
        }

        return Core_Field(nodes: next)
    }
}
