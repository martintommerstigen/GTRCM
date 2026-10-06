//
//  UDPBroadcast.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import Foundation
import Network
import simd

class UDPBroadcast {

    private var connection: NWConnection?

    func start(host: String, port: UInt16) {
        let endpoint = NWEndpoint.Host(host)
        let port = NWEndpoint.Port(rawValue: port)!

        connection = NWConnection(host: endpoint, port: port, using: .udp)
        connection?.start(queue: .global())
    }

    func sendPerturbation(
        id: UInt32,
        position: SIMD3<Float>,
        direction: SIMD3<Float>,
        amplitude: Float,
        coherence: Float
    ) {
        guard let connection = connection else { return }

        var packet: [Float] = [
            Float(bitPattern: id), // 🔥 ID inn som float
            position.x, position.y, position.z,
            direction.x, direction.y, direction.z,
            amplitude,
            coherence
        ]

        let data = packet.withUnsafeBufferPointer {
            Data(buffer: $0)
        }

        connection.send(content: data, completion: .contentProcessed { _ in })
    }
}
