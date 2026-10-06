//
//  Skin_Interface.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

public final class Skin_Interface {

    private let field: Core_Field

    public var nodeCount: Int {
        field.nodes.count
    }

    public init(field: Core_Field) {
        self.field = field
    }

    public func inject(nodeIndex: Int, tensor: Core_Tensor) {
        field.enqueueContribution(nodeIndex: nodeIndex, delta: tensor)
    }

    // 🔥 NY
    public func injectGlobal(_ tensor: Core_Tensor) {
        field.injectGlobal(tensor)
    }
}
