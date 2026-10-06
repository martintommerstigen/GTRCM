//
//  Skin_Interface.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import Foundation
import simd

final class Skin_Interface {

    private let context: Runtime_Context

    private let gyro = Skin_LiveInputGyro()
    private let audio = Skin_LiveInputAudio()

    init(context: Runtime_Context) {
        self.context = context
        setupSensors()
    }

    // =====================================================
    // 🎯 SENSOR SETUP
    // =====================================================

    private func setupSensors() {

        gyro.onUpdate = { [weak self] dir in
            guard let self else { return }

            let influence = Core_Tensor(v: dir * 0.05)
            self.inject(influence)

            self.context.update() // 🔥 DRIVER LOOP
        }

        audio.onEnergy = { [weak self] energy in
            guard let self else { return }

            let dir = SIMD3<Float>(0,0,1)
            let influence = Core_Tensor(v: dir * energy * 2.0)

            self.inject(influence)

            self.context.update() // 🔥 DRIVER LOOP
        }
    }

    func start() {
        gyro.start()
        audio.start()
    }

    func stop() {
        gyro.stop()
        audio.stop()
    }

    // =====================================================
    // 🌐 NETWORK INPUT (uendret)
    // =====================================================

    func receiveNetwork(
        direction: SIMD3<Float>,
        amplitude: Float,
        coherence: Float
    ) {

        let dir = simd_length(direction) > 0
            ? simd_normalize(direction)
            : SIMD3<Float>(0,0,1)

        let tensor = Core_Tensor(v: dir * amplitude * coherence)

        inject(tensor)

        context.update() // 🔥 viktig!
    }

    // =====================================================
    // 🧠 INJECT (uendret)
    // =====================================================

    private func inject(_ influence: Core_Tensor) {

        let current = context.field
        var nodes = current.nodes

        for i in nodes.indices {

            let t = nodes[i].tensor

            let alignment = t.dot(influence)
            let strength = (1.0 - abs(alignment)) * 0.05

            let updated = t.add(influence.scale(strength))

            nodes[i].tensor = updated
        }

        context.replaceField(Core_Field(nodes: nodes))
    }
}
