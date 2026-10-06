//
//  Core_Tensor.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public struct Core_Tensor {

    public let v: [Float]

    public init(_ v: [Float]) {
        precondition(v.count == 6)
        self.v = v
    }

    public static let zero = Core_Tensor([0,0,0,0,0,0])

    // -------------------------------------
    // SAFE NORM
    // -------------------------------------

    public func norm() -> Float {

        var sum: Float = 0

        for x in v {

            // 🔥 NaN / inf guard
            if !x.isFinite { continue }

            sum += x * x
        }

        // 🔥 clamp
        if !sum.isFinite {
            return 0
        }

        let result = sqrt(sum)

        if !result.isFinite {
            return 0
        }

        return result
    }

    // -------------------------------------
    // OPERATORS (SAFE)
    // -------------------------------------

    public static func +(lhs: Core_Tensor, rhs: Core_Tensor) -> Core_Tensor {
        Core_Tensor(
            zip(lhs.v, rhs.v).map { safe($0 + $1) }
        )
    }

    public static func -(lhs: Core_Tensor, rhs: Core_Tensor) -> Core_Tensor {
        Core_Tensor(
            zip(lhs.v, rhs.v).map { safe($0 - $1) }
        )
    }

    public static func *(lhs: Core_Tensor, rhs: Float) -> Core_Tensor {
        Core_Tensor(
            lhs.v.map { safe($0 * rhs) }
        )
    }

    // -------------------------------------
    // INTERNAL
    // -------------------------------------

    private static func safe(_ x: Float) -> Float {

        if !x.isFinite {
            return 0
        }

        // 🔥 hard clamp (hindrer eksplosjon)
        let limit: Float = 1000

        if x > limit { return limit }
        if x < -limit { return -limit }

        return x
    }
}
