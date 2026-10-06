//
//  CoreListener.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import Network
import Combine

class CoreListener: ObservableObject {
    private var listener: NWListener?
    private var connections: [NWConnection] = []
    private let core: GTRCMCore
    
    private let queue = DispatchQueue(label: "gtrcm.net.listener")
    
    init(core: GTRCMCore) {
        self.core = core
        startListening()
    }
    
    func startListening() {
        do {
            let params = NWParameters.tcp
            // Tillat at samme enhet snakker med seg selv
            params.allowLocalEndpointReuse = true
            
            self.listener = try NWListener(using: params, on: .init(integerLiteral: 5250))
            
            self.listener?.newConnectionHandler = { [weak self] newConnection in
                print("🔗 Skin connected (Local)!")
                self?.setupConnection(newConnection)
            }
            
            self.listener?.start(queue: queue)
            print("🟢 Core listening on localhost:5250...")
            
        } catch {
            print("🔴 Listener error: \(error)")
        }
    }
    
    private func setupConnection(_ connection: NWConnection) {
        connection.start(queue: queue)
        self.connections.append(connection)
        
        // Vi trenger en buffer for å samle opp data til vi treffer en ny linje
        var buffer = Data()
        
        func receiveLoop() {
            connection.receive(minimumIncompleteLength: 1, maximumLength: 65536) { [weak self] (data, context, isComplete, error) in
                guard let self = self else { return }
                
                if let data = data, !data.isEmpty {
                    buffer.append(data)
                    self.processBuffer(buffer: &buffer)
                }
                
                if isComplete {
                    self.connections.removeAll { $0 === connection }
                } else if error == nil {
                    receiveLoop()
                }
            }
        }
        
        receiveLoop()
        
        // Send første status umiddelbart
        send(object: core.publicSnapshot, to: connection)
    }
    
    // SKILLEVEGG-LOGIKK: Les frem til \n
    private func processBuffer(buffer: inout Data) {
        let separator = "\n".data(using: .utf8)!
        
        while let range = buffer.range(of: separator) {
            let messageData = buffer.subdata(in: 0..<range.lowerBound)
            handleIncomingData(messageData)
            // Fjern det vi har lest + separatoren
            buffer.removeSubrange(0..<range.upperBound)
        }
    }
    
    private func handleIncomingData(_ data: Data) {
        do {
            let input = try JSONDecoder().decode(GuardianInput.self, from: data)
            core.receiveSignal(input)
        } catch {
            print("⚠️ Core Decode Error: \(error)")
        }
    }
    
    // Send med \n på slutten
    private func send<T: Encodable>(object: T, to connection: NWConnection) {
        do {
            var data = try JSONEncoder().encode(object)
            data.append("\n".data(using: .utf8)!) // <--- VIKTIG
            
            connection.send(content: data, completion: .contentProcessed({ error in
                if let error = error { print("Send error: \(error)") }
            }))
        } catch {
            print("Encode error: \(error)")
        }
    }
    
    func broadcastSnapshot(_ snapshot: CoreSnapshot) {
        for connection in connections {
            send(object: snapshot, to: connection)
        }
    }
}
