//
//  SkinComm_RFPChannel.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public final class SkinComm_RFPChannel: SkinComm_Channel {

    private let sender: Skin_RFPSender

    public init(sender: Skin_RFPSender) {
        self.sender = sender
    }

    public func send(tensor: Core_Tensor) {

        // wrap tensor into temporary node for transmission

        let bias = Core_Tensor([
            0, 0, 0, 0, 0, 0
        ]) // 🔥 neutral bias (important)

        let node = Core_Node(
            id: Core_NodeID(low: 0, high: 0),
            tensor: tensor,
            coherence: tensor.norm(),
            markov: 0,
            bias: bias
        )

        sender.send(node: node)
    }
}
