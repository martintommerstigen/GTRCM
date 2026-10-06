//
//  SkinComm_Protocol.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

public final class SkinComm_Protocol {

    private let encoder: SkinComm_Encoder
    private let decoder: SkinComm_Decoder
    private let channel: SkinComm_Channel
    private let interface: Skin_Interface

    public init(
        encoder: SkinComm_Encoder,
        decoder: SkinComm_Decoder,
        channel: SkinComm_Channel,
        interface: Skin_Interface
    ) {
        self.encoder = encoder
        self.decoder = decoder
        self.channel = channel
        self.interface = interface
    }

    // Outgoing (Core → Field)
    public func emit(node: Core_Node) {
        let tensor = encoder.encode(node: node)
        channel.send(tensor: tensor)
    }

    // Incoming (Field → Core)
    public func receive(nodeIndex: Int, tensor: Core_Tensor) {
        let decoded = decoder.decode(tensor)
        interface.inject(nodeIndex: nodeIndex, tensor: decoded)
    }
}
