//
//  Core_Tensor.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import simd

struct Core_Tensor {
    var v: SIMD3<Float>

    func norm() -> Float {
        simd_length(v)
    }

    func normalized() -> Core_Tensor {
        let n = norm()
        if n == 0 { return self }
        return Core_Tensor(v: v / n)
    }

    func dot(_ other: Core_Tensor) -> Float {
        simd_dot(v, other.v)
    }

    func add(_ other: Core_Tensor) -> Core_Tensor {
        Core_Tensor(v: v + other.v)
    }

    func sub(_ other: Core_Tensor) -> Core_Tensor {
        Core_Tensor(v: v - other.v)
    }

    func scale(_ s: Float) -> Core_Tensor {
        Core_Tensor(v: v * s)
    }
}
