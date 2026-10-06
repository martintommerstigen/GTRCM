//
//  SocketCoreService.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import Network
import Combine

class SocketCoreService: ObservableObject, CoreServiceProtocol {
    
    @Published var currentSnapshot: CoreSnapshot
    
    private var connection: NWConnection?
    private let queue = DispatchQueue(label: "gtrcm.skin.client")
    private var buffer = Data()
    
    init() {
        self.currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: 0.0, stressLevel: 0.0, entropy: 0.0),
            expression: CoreExpression(textContent: "SEARCHING LOCAL CORE...", isProcessing: true),
            resonance: ResonanceData(dominantColorHex: "#333333", frequency: 0.0),
            connectedNodes: []
        )
        
        connectToCore()
    }
    
    func connectToCore() {
        // PÅ SAMME TELEFON: Bruk localhost!
        self.connection = NWConnection(host: "localhost", port: 5250, using: .tcp)
        
        self.connection?.stateUpdateHandler = { state in
            switch state {
            case .ready:
                print("✅ Connected to Local Core!")
                self.receiveLoop()
            case .failed(let error):
                print("❌ Failed: \(error)")
                // Prøv igjen om 2 sekunder
                DispatchQueue.main.asyncAfter(deadline: .now() + 2) { self.connectToCore() }
            default: break
            }
        }
        self.connection?.start(queue: queue)
    }
    
    private func receiveLoop() {
        connection?.receive(minimumIncompleteLength: 1, maximumLength: 65536) { [weak self] (data, context, isComplete, error) in
            guard let self = self else { return }
            
            if let data = data, !data.isEmpty {
                self.buffer.append(data)
                self.processBuffer()
            }
            
            if error == nil {
                self.receiveLoop()
            }
        }
    }
    
    private func processBuffer() {
        let separator = "\n".data(using: .utf8)!
        
        while let range = buffer.range(of: separator) {
            let messageData = buffer.subdata(in: 0..<range.lowerBound)
            
            handleIncomingData(messageData)
            
            buffer.removeSubrange(0..<range.upperBound)
        }
    }
    
    private func handleIncomingData(_ data: Data) {
        do {
            let snapshot = try JSONDecoder().decode(CoreSnapshot.self, from: data)
            DispatchQueue.main.async {
                self.currentSnapshot = snapshot
            }
        } catch {
            // Nå skal denne feilen være borte!
            print("⚠️ Skin Decode Error: \(error)")
        }
    }
    
    func sendInput(_ input: GuardianInput) {
        guard let connection = connection else { return }
        
        do {
            var data = try JSONEncoder().encode(input)
            data.append("\n".data(using: .utf8)!) // <--- VIKTIG
            
            connection.send(content: data, completion: .contentProcessed({ error in
                if let error = error { print("Send error: \(error)") }
            }))
        } catch {
            print("Encode error: \(error)")
        }
    }
}
