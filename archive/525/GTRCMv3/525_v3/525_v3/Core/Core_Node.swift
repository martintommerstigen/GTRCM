//
//  Core_Node.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import simd

struct Core_Node {
    var tensor: Core_Tensor

    static func random(index: Int) -> Core_Node {
        let base = SIMD3<Float>(
            sin(Float(index) * 0.37),
            cos(Float(index) * 0.51),
            sin(Float(index) * 0.73)
        )

        let scale = Float.random(in: 0.5...1.5)

        return Core_Node(
            tensor: Core_Tensor(v: simd_normalize(base) * scale)
        )
    }
}
