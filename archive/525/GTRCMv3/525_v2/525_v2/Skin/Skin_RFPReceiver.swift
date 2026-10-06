//
//  Skin_RFPReceiver.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation
import Network

public final class Skin_RFPReceiver {

    private let port: UInt16
    private let interface: Skin_Interface

    private var listener: NWListener?
    private var started = false

    private var nodeMap: [Core_NodeID: Int] = [:]

    public init(port: UInt16, interface: Skin_Interface) {
        self.port = port
        self.interface = interface
    }

    // -------------------------------------
    // EXPLICIT START (IDEMPOTENT)
    // -------------------------------------

    public func start() {
        guard !started else { return }
        started = true

        do {
            let params = NWParameters.udp
            params.allowLocalEndpointReuse = true

            let listener = try NWListener(
                using: params,
                on: NWEndpoint.Port(rawValue: port)!
            )

            listener.stateUpdateHandler = { state in
                print("RFP Receiver state:", state)
            }

            listener.newConnectionHandler = { [weak self] connection in
                self?.handle(connection: connection)
            }

            self.listener = listener
            listener.start(queue: .global())

        } catch {
            print("RFP Receiver failed:", error)
        }
    }

    // -------------------------------------
    // CONNECTION HANDLING
    // -------------------------------------

    private func handle(connection: NWConnection) {
        connection.start(queue: .global())

        connection.receiveMessage { [weak self] data, _, _, _ in
            guard let self = self, let data = data else { return }
            self.process(data: data)
            self.handle(connection: connection)
        }
    }

    // -------------------------------------
    // DATA PROCESSING
    // -------------------------------------

    private func process(data: Data) {
        guard data.count == 48 else { return }

        let msg = data.withUnsafeBytes { ptr -> Skin_RFPMessage in
            let raw = ptr.bindMemory(to: UInt8.self)

            func readU64(_ offset: Int) -> UInt64 {
                raw.baseAddress!.advanced(by: offset)
                    .withMemoryRebound(to: UInt64.self, capacity: 1) {
                        $0.pointee.littleEndian
                    }
            }

            func readF32(_ offset: Int) -> Float {
                raw.baseAddress!.advanced(by: offset)
                    .withMemoryRebound(to: UInt32.self, capacity: 1) {
                        Float(bitPattern: $0.pointee.littleEndian)
                    }
            }

            var vec: [Float] = []
            for i in 0..<6 {
                vec.append(readF32(24 + i * 4))
            }

            return Skin_RFPMessage(
                nodeIdLow: readU64(0),
                nodeIdHigh: readU64(8),
                coherence: readF32(16),
                markov: readF32(20),
                vector: vec
            )
        }

        let nodeId = Core_NodeID(low: msg.nodeIdLow, high: msg.nodeIdHigh)

        let index: Int
        if let existing = nodeMap[nodeId] {
            index = existing
        } else {
            index = nodeMap.count
            nodeMap[nodeId] = index
        }

        let tensor = Core_Tensor(msg.vector)
        interface.inject(nodeIndex: index, tensor: tensor)
    }
}
