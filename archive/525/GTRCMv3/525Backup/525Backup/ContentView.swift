//
//  ContentView.swift
//  525
//
//  Created by Martin Tømmerstigen on 13/02/2026.
//
import SwiftUI

struct ContentView: View {

    private let interpreter: SkinInterpreter
    @StateObject private var labRunner: CoreLabRunner // Variabelnavn med liten 'l'

    init() {
        let dynamics = CoreDynamics()
        
        // --- BYTTE HER: Vi kobler oss på Rust-universet ---
        let world = WorldContainer(rooms: [], entryThreshold: 0.2)
        // -------------------------------------------------

        let container = WorldContainer(rooms: [], entryThreshold: 0.2)
        let coreInterface = CoreInterfaceImpl(dynamics: dynamics)

        self.interpreter = SkinInterpreter(
            guardian: GuardianInput(),
            world: world,          // Bruker nå broen
            core: coreInterface
        )

        // Initialiser StateObject manuelt i init
        _labRunner = StateObject(
            wrappedValue: CoreLabRunner(
                dynamics: dynamics,
                world: container
            )
        )
    }

    var body: some View {
        FluidInterfaceView(interpreter: interpreter, runner: labRunner)
            .onAppear {
                labRunner.start()
            }
            .onDisappear {
                labRunner.stop()
            }
    }
}
