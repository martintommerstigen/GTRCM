import SwiftUI

struct ContentView: View {

    private let interpreter: SkinInterpreter
    @StateObject private var labRunner: CoreLabRunner

    init() {

        let dynamics = CoreDynamics()
        let coreInterface = CoreInterfaceImpl(dynamics: dynamics)

        // 🔥 ROOM (IKKE world)
        let room = WombRoom()

        // 🔥 GENOME
        let genome = CoreGenome()

        // 🔥 SKIN (NY SIGNATUR)
        let skin = SkinInterpreter(
            core: coreInterface,
            genome: genome
        )

        self.interpreter = skin

        _labRunner = StateObject(
            wrappedValue: CoreLabRunner(
                core: coreInterface,
                skin: skin,
                room: room
            )
        )
    }

    var body: some View {
        FluidInterfaceView(
            interpreter: interpreter,
            runner: labRunner
        )
        .onAppear {
            labRunner.start()
        }
        .onDisappear {
            labRunner.stop()
        }
    }
}
