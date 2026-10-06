//
//  Bridge_CoreSkinAdapter.swift
//  525_v3
//
import simd

final class Bridge_CoreSkinAdapter {

    private let context: Runtime_Context

    init(context: Runtime_Context) {
        self.context = context
    }

    func update() {
        context.step()
    }

    func pullState() -> Skin_State {

        let nodes = context.field.nodes

        var coherence: Float = 0
        var energy: Float = 0
        var direction = SIMD3<Float>(0,0,0)
        var count: Float = 0

        for i in nodes.indices {
            let ti = nodes[i].tensor

            for j in nodes.indices where j > i {
                let tj = nodes[j].tensor
                coherence += Core_Coherence.pair(ti, tj)
                count += 1
            }

            direction += ti.v
            energy += ti.norm()
        }

        coherence = count > 0 ? coherence / count : 0

        let dirNorm = simd_length(direction)
        let dir = dirNorm > 0 ? direction / dirNorm : SIMD3<Float>(0,0,1)

        return Skin_State(
            coherence: coherence,
            energy: energy / Float(nodes.count),
            flow: dirNorm,
            direction: dir
        )
    }

    // 🔥 OPPDATERT SIGNATUR
    func project(node: Core_Node, idx: Int) -> (
        position: SIMD3<Float>,
        direction: SIMD3<Float>,
        amplitude: Float,
        coherence: Float
    ) {

        let dir = node.tensor.normalized().v
        let amp = node.tensor.norm()

        // 🔥 stabil spatial fordeling
        let i = Float(idx)

        let radius: Float = 300.0
        let angle = i * 0.3
        let height = sin(i * 0.1) * 100.0

        let pos = SIMD3<Float>(
            cos(angle) * radius,
            height,
            sin(angle) * radius
        )

        return (
            position: pos,
            direction: dir,
            amplitude: amp,
            coherence: amp
        )
    }
}
