//
//  RustWorldBridge.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class RustWorldBridge {

    private let transport = UdpTransport()
    private let nodeId = UInt128(uuid: UUID())

    func send(observation: CoreFieldObservation) {

        let vector: [Float] = [
            Float(observation.coherence),
            Float(observation.reservoir),
            Float(observation.integral),
            Float(observation.entropy),
            0.0,
            0.0
        ]

        let message = RelationalMessage(
            nodeId: nodeId,
            coherence: Float(observation.coherence),
            markovExtent: 0.0,
            vector: vector
        )

        transport.send(
            message.encode(),
            host: "10.0.0.235",
            port: 52500
        )
    }
}
