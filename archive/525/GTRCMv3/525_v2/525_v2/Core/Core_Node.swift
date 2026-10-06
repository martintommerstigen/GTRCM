//
//  Core_Node.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation
import simd

public struct Core_NodeID: Hashable {
    public let low: UInt64
    public let high: UInt64
}

public struct Core_Node {

    public let id: Core_NodeID

    public var tensor: Core_Tensor
    public var coherence: Float
    public var markov: Float

    // 🔥 NEW: persistent identity
    public var bias: Core_Tensor

    // 🔥 physical layer
    public var position: SIMD2<Float>
    public var velocity: SIMD2<Float>

    public init(
        id: Core_NodeID,
        tensor: Core_Tensor,
        coherence: Float,
        markov: Float,
        bias: Core_Tensor
    ) {
        self.id = id
        self.tensor = tensor
        self.coherence = coherence
        self.markov = markov
        self.bias = bias

        // litt større startområde = mindre initial klumping
        self.position = SIMD2<Float>(
            Float.random(in: -200...200),
            Float.random(in: -200...200)
        )

        self.velocity = .zero
    }
}
