//
//  UdpListener.swift
//  RFPObserver
//
//  Created by Martin Tømmerstigen on 29/03/2026.
//

import Foundation
import Network

class UdpListener: ObservableObject {

    private var listener: NWListener?

    @Published var state: Float = 0.0
    @Published var packetsPerSecond: Int = 0

    private var packetCount = 0
    private var lastTime = Date()

    // CONTROL (observer state)
    @Published var frequency: Float = 13.37
    @Published var phase: Float = 0.0
    @Published var threshold: Float = 0.3

    func start(port: UInt16 = 52550) {

        do {
            listener = try NWListener(using: .udp, on: NWEndpoint.Port(rawValue: port)!)
        } catch {
            print("Failed to start UDP listener")
            return
        }

        listener?.newConnectionHandler = { connection in
            connection.start(queue: .global())

            self.receive(on: connection)
        }

        listener?.start(queue: .global())

        print("🧠 Swift Observer listening on \(port)")
    }

    private func receive(on connection: NWConnection) {

        connection.receiveMessage { data, _, _, _ in

            if let data = data,
               let packet = RfpPacket.from(data: data) {

                self.process(packet)
            }

            self.receive(on: connection)
        }
    }

    private func process(_ p: RfpPacket) {

        // FREQUENCY FILTER
        if abs(p.frequency - frequency) > 0.1 {
            return
        }

        var coh = p.coherence

        // PHASE FILTER
        if abs(p.phase - phase) > 1.0 {
            coh *= 0.1
        }

        // THRESHOLD
        if coh < threshold {
            return
        }

        DispatchQueue.main.async {
            self.state += p.vector[0] * coh * 0.05
            self.packetCount += 1

            self.state *= 0.995

            let now = Date()
            if now.timeIntervalSince(self.lastTime) > 0.1 {
                self.packetsPerSecond = self.packetCount
                self.packetCount = 0
                self.lastTime = now
            }
        }
    }
}
