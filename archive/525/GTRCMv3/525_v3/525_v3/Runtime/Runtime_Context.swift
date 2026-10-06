//
//  Runtime_Context.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import Foundation
import simd

final class Runtime_Context {

    private var stepper: Core_StepEngine

    private let udpOut = UDPBroadcast()
    private let udpIn = UDPListener()

    private lazy var skin = Skin_Interface(context: self)
    private lazy var adapter = Bridge_CoreSkinAdapter(context: self)

    init() {
        let nodes = (0..<128).map { Core_Node.random(index: $0) }
        let field = Core_Field(nodes: nodes)
        self.stepper = Core_StepEngine(field: field)
    }

    // =====================================================
    // 🚀 START
    // =====================================================

    func start() {

        print("🟢 START")

        udpOut.start(host: "192.168.68.52", port: 52550)
        udpIn.start(port: 52550)

        udpIn.onReceive = { [weak self] _, dir, amp, coh in
            self?.skin.receiveNetwork(
                direction: dir,
                amplitude: amp,
                coherence: coh
            )
        }

        skin.start() // 🔥 START SENSORER
    }

    // =====================================================
    // 🔁 LOOP (nå event-drevet)
    // =====================================================

    func update() {
        stepper.step()
        emit()
    }

    func step() {
        stepper.step()
    }

    // =====================================================
    // 🧠 CORE ACCESS
    // =====================================================

    var field: Core_Field {
        return stepper.field
    }

    func replaceField(_ field: Core_Field) {
        self.stepper = Core_StepEngine(field: field)
    }

    // =====================================================
    // 📡 OUTPUT (uendret)
    // =====================================================

    private func emit() {

        for (i, node) in stepper.field.nodes.prefix(32).enumerated() {

            let p = adapter.project(node: node, idx: i)
            
            udpOut.sendPerturbation(
                id: UInt32(i),
                position: p.position,
                direction: p.direction,
                amplitude: p.amplitude,
                coherence: p.coherence
            )
        }
    }
}
