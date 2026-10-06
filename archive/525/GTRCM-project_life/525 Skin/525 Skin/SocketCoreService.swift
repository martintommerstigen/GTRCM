//
//  SocketCoreService.swift
//  525 Skin
//

import Foundation
import Network
import Combine

final class SocketCoreService: ObservableObject {

    @Published var currentSnapshot: CoreSnapshot = .initial
    @Published var roomClimate: WorldPacketV0?

    private var listener: NWListener?
    private let queue = DispatchQueue(label: "gtrcm.skin.sensing")

    init() {
        startSensing()
    }

    private func startSensing() {
        let params = NWParameters.udp
        params.allowLocalEndpointReuse = true

        do {
            listener = try NWListener(using: params, on: 5250)
            listener?.newConnectionHandler = { connection in
                connection.start(queue: self.queue)
                self.receive(on: connection)
            }
            listener?.start(queue: queue)
        } catch {
            print("❌ Sensorfeil: \(error)")
        }
    }

    private func receive(on connection: NWConnection) {
        connection.receiveMessage { data, _, _, error in
            if let data = data,
               let packet = WorldPacketV0(from: data) {
                DispatchQueue.main.async {
                    self.roomClimate = packet
                }
            }
            if error == nil {
                self.receive(on: connection)
            }
        }
    }
}
