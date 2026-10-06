//
//  SkinComm_Encoder.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

public final class SkinComm_Encoder {

    public init() {}

    // Encode internal state → communicative modulation
    public func encode(node: Core_Node) -> Core_Tensor {
        // lightweight semantic shaping (hybrid model)
        var v = node.tensor.v

        // amplify coherent structure
        let scale = max(0.1, node.coherence)
        for i in 0..<v.count {
            v[i] *= scale
        }

        return Core_Tensor(v)
    }
}
