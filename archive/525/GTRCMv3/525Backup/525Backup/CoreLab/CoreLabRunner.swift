import Foundation
import Combine
import Network

final class CoreLabRunner: ObservableObject {

    private let dynamics: CoreDynamics
    private var environment = CoreLabEnvironment()
    private let world: WorldContainer
    private var currentRoom: Room?
    private var timer: Timer?
    private let bridge = RustWorldBridge()

    // Trigger for iOS Local Network permission
    private var permissionProbe: NWBrowser?

    // Simulert tid
    private var t: Double = 0.0

    // =========================
    // ARV / LIVSSYKLUS
    // =========================

    private var parentGenome: CoreGenome
    private var maturityAccumulator: Double = 0.0
    private let reproductionThreshold: Double = 5.0
    private let mutationRate: Double = 0.02

    @Published private(set) var observation: CoreFieldObservation =
        CoreFieldObservation(
            coherence: 0,
            entropy: 1,
            integral: 0,
            reservoir: 1,
            regime: .unstable
        )

    init(
        dynamics: CoreDynamics,
        world: WorldContainer,
        initialGenome: CoreGenome = CoreGenome()
    ) {
        self.dynamics = dynamics
        self.world = world
        self.parentGenome = initialGenome

        requestLocalNetworkPermission()
    }

    // ============================================================
    // Trigger iOS Local Network permission
    // ============================================================

    private func requestLocalNetworkPermission() {

        let params = NWParameters()
        params.includePeerToPeer = true

        permissionProbe = NWBrowser(
            for: .bonjour(type: "_http._tcp", domain: nil),
            using: params
        )

        permissionProbe?.stateUpdateHandler = { state in
            print("Local network probe:", state)
        }

        permissionProbe?.start(queue: .main)
    }

    // ============================================================
    // LIVSSYKLUS
    // ============================================================

    func start() {
        timer = Timer.scheduledTimer(withTimeInterval: 0.05, repeats: true) { _ in
            self.tick()
        }
    }

    func stop() {
        timer?.invalidate()
        timer = nil
    }

    // ============================================================
    // HOVEDLOOP – ORGANISME ↔ ØKOLOGISK VERDEN
    // ============================================================

    private func tick() {

        // 1. Velg habitat basert på resonans
        currentRoom = world.bestRoom(for: observation.coherence, at: t)

        // 2. Feltkilde
        let field: CoreFieldPerturbation

        if let room = currentRoom {
            field = room.field(at: t)
        } else {
            field = environment.next(dt: 0.05)
        }

        // 3. Oppdater fysikk / metabolisme
        dynamics.apply(field)
        observation = dynamics.observe()

        // 4. Ekstern observasjon (Hugin)
        bridge.send(observation: observation)

        // 5. Evaluer modenhet
        updateMaturity()
        attemptReproductionIfNeeded()

        // 6. Øk simulert tid
        t += 0.05

        // 7. Debug
        debugPrintState(field: field)
    }

    // ============================================================
    // MODENHET / LIVSKVALITET
    // ============================================================

    private func updateMaturity() {

        let stability = observation.integral
        let vitality = observation.reservoir

        let regimeFactor: Double

        switch observation.regime {
        case .stable: regimeFactor = 1.0
        case .metastable: regimeFactor = 0.6
        case .unstable: regimeFactor = 0.2
        case .collapsed: regimeFactor = 0.0
        }

        let habitatFactor: Double = currentRoom != nil ? 1.0 : 0.3

        let lifeSignal =
            stability *
            vitality *
            regimeFactor *
            habitatFactor

        maturityAccumulator += lifeSignal * 0.05
    }

    private func attemptReproductionIfNeeded() {

        guard maturityAccumulator > reproductionThreshold else { return }
        guard observation.regime != .collapsed else { return }
        guard currentRoom != nil else { return }

        let childGenome =
            dynamics.extractGenome(
                from: parentGenome,
                mutationRate: mutationRate
            )

        parentGenome = childGenome
        maturityAccumulator = 0.0

        print("🧬 Reproduction event → generation \(childGenome.generation)")
    }

    // ============================================================
    // DEBUG / OBSERVASJON
    // ============================================================

    private func debugPrintState(field: CoreFieldPerturbation) {

        let c = observation.coherence
        let e = observation.entropy
        let r = observation.reservoir
        let i = observation.integral

        let regimeCode: String

        switch observation.regime {
        case .stable: regimeCode = "S"
        case .metastable: regimeCode = "M"
        case .unstable: regimeCode = "U"
        case .collapsed: regimeCode = "X"
        }

        let roomID = currentRoom?.id ?? "env"

        let line = String(
            format:
                "t=%.2f | Room=%@ | C=%.3f | E=%.3f | R=%.3f | I=%.3f | Wc=%.3f | We=%.3f | Reg=%@",
            t,
            roomID,
            c,
            e,
            r,
            i,
            field.coherence,
            field.entropy,
            regimeCode
        )

        print(line)
    }
}
//
//  CoreLabRunner.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

