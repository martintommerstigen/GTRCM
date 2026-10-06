//
//  CoreLabRunner.swift
//  525
//

import Foundation
import Combine

final class CoreLabRunner: ObservableObject {

    private let core: CoreInterface
    private let skin: SkinInterpreter
    private let room: Room

    private var isRunning = false
    private let tickInterval: TimeInterval
    private let queue = DispatchQueue(label: "corelab.runner")

    private var time: Double = 0.0

    @Published var observation: CoreFieldObservation = CoreFieldObservation(
        coherence: 0,
        entropy: 1,
        integral: 0,
        reservoir: 0,
        regime: .collapsed
    )

    init(core: CoreInterface,
         skin: SkinInterpreter,
         room: Room,
         tickRate: Double = 60.0) {

        self.core = core
        self.skin = skin
        self.room = room
        self.tickInterval = 1.0 / tickRate
    }

    func start() {
        guard !isRunning else { return }
        isRunning = true
        loop()
    }

    func stop() {
        isRunning = false
    }

    private func loop() {
        queue.async { [weak self] in
            guard let self = self, self.isRunning else { return }

            let start = CFAbsoluteTimeGetCurrent()

            self.tick()

            let elapsed = CFAbsoluteTimeGetCurrent() - start
            let delay = max(0, self.tickInterval - elapsed)

            self.queue.asyncAfter(deadline: .now() + delay) {
                self.loop()
            }
        }
    }

    private func tick() {

        // 1. OBSERVE CORE
        let observation = core.observe()

        // 🔥 HARD GUARD (KRITISK)
        let safeCoherence: Double = {
            let c = observation.coherence

            if c.isNaN || c.isInfinite {
                print("🔥 NaN/INF i core.observe() → fallback 0.5")
                return 0.5
            }

            if c <= 0 {
                print("⚠️ coherence <= 0 → clamped")
                return 0.001
            }

            if c >= 1 {
                return 0.999
            }

            return c
        }()

        // UI update
        DispatchQueue.main.async {
            self.observation = observation
        }

        // 2. TIME
        time += tickInterval

        // 3. FIELD
        let field = room.field(at: time)

        // 🔥 FIELD GUARD
        let safeFieldCoherence = field.coherence.isFinite ? field.coherence : 0.5

        // 4. MESSAGE
        let message = RelationalMessage(
            nodeId: UInt128.random(),
            coherence: Float(safeFieldCoherence),
            markovExtent: Float(field.temporalBias.isFinite ? field.temporalBias : 0),
            vector: [
                Float(field.energy.isFinite ? field.energy : 0),
                Float(safeFieldCoherence),
                Float(field.entropy.isFinite ? field.entropy : 0),
                Float(field.temporalBias.isFinite ? field.temporalBias : 0),
                0,
                0
            ]
        )

        // 5. SAFE STATE (ENESTE STATE SOM SKAL BRUKES)
        let state = CoreState(coherence: safeCoherence)

        // 🔍 TRACE
        print("[RUNNER]")
        print("obs coherence:", observation.coherence)
        print("safe coherence:", safeCoherence)
        print("field coherence:", field.coherence)

        // 6. THROUGH SKIN (ENESTE PATH)
        skin.receive(message, coreState: state)
        skin.update(coreState: state)
    }
}
