//
//  UDPListener.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 24/03/2026.
//
import Foundation
import Network
import simd

class UDPListener {

    private var listener: NWListener?
    private let queue = DispatchQueue(label: "udp.listener")

    var onReceive: ((SIMD3<Float>, SIMD3<Float>, Float, Float) -> Void)?

    func start(port: UInt16) {

        let params = NWParameters.udp
        let nwPort = NWEndpoint.Port(rawValue: port)!

        listener = try? NWListener(using: params, on: nwPort)

        listener?.newConnectionHandler = { [weak self] connection in
            connection.start(queue: self?.queue ?? .global())
            self?.receive(on: connection)
        }

        listener?.start(queue: queue)
    }

    private func receive(on connection: NWConnection) {

        connection.receiveMessage { [weak self] data, _, _, _ in

            if let data = data, data.count >= 32 {

                data.withUnsafeBytes { ptr in
                    let floats = ptr.bindMemory(to: Float.self)

                    let pos = SIMD3<Float>(floats[0], floats[1], floats[2])
                    let dir = SIMD3<Float>(floats[3], floats[4], floats[5])
                    let amp = floats[6]
                    let coh = floats[7]

                    self?.onReceive?(pos, dir, amp, coh)
                }
            }

            // 🔁 viktig: kontinuerlig mottak
            self?.receive(on: connection)
        }
    }
}
