//
//  Runtime_NodeManager.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public final class Runtime_NodeManager {

    private let field: Core_Field

    public init(field: Core_Field) {
        self.field = field
    }

    public func ensureNodeExists(index: Int, id: Core_NodeID) {

        while field.nodes.count <= index {

            // 🔥 gi også dynamiske noder identitet
            let bias = Core_Tensor([
                Float.random(in: -0.2...0.2),
                Float.random(in: -0.2...0.2),
                Float.random(in: -0.2...0.2),
                Float.random(in: -0.2...0.2),
                0,
                0
            ])

            let newNode = Core_Node(
                id: id,
                tensor: Core_Tensor.zero,
                coherence: 0,
                markov: 0,
                bias: bias
            )

            field.addNode(newNode)
        }
    }
}
