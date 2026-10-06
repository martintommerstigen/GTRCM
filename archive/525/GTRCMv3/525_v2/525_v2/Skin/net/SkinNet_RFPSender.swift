//
//  SkinNet_RFPSender.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import Foundation
import Network

public final class Skin_RFPSender {

    private let connection: NWConnection

    public init(host: String, port: UInt16) {
        let endpoint = NWEndpoint.Host(host)
        let port = NWEndpoint.Port(rawValue: port)!

        self.connection = NWConnection(host: endpoint, port: port, using: .udp)
        connection.start(queue: .global())
    }

    public func send(node: Core_Node) {
        var data = Data(capacity: 48)

        var low = node.id.low.littleEndian
        var high = node.id.high.littleEndian
        var coh = node.coherence.bitPattern.littleEndian
        var markov = node.markov.bitPattern.littleEndian

        withUnsafeBytes(of: &low) { data.append(contentsOf: $0) }
        withUnsafeBytes(of: &high) { data.append(contentsOf: $0) }
        withUnsafeBytes(of: &coh) { data.append(contentsOf: $0) }
        withUnsafeBytes(of: &markov) { data.append(contentsOf: $0) }

        for v in node.tensor.v {
            var bits = v.bitPattern.littleEndian
            withUnsafeBytes(of: &bits) { data.append(contentsOf: $0) }
        }

        connection.send(content: data, completion: .contentProcessed({ _ in }))
    }
}
