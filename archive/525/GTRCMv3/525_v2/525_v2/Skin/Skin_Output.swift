//
//  Skin_Output.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

public final class Skin_Output {

    private let sender: Skin_RFPSender

    public init(sender: Skin_RFPSender) {
        self.sender = sender
    }

    public func publish(field: Core_Field) {
        for node in field.nodes {
            sender.send(node: node)
        }
    }
}
