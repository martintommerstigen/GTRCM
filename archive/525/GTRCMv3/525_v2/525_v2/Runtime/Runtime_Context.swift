//
//  Runtime_Context.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public final class Runtime_Context {

    // -------------------------------------
    // CORE
    // -------------------------------------

    public let field: Core_Field
    public let stepEngine: Core_StepEngine
    public let detector: Core_ClusterDetector

    // -------------------------------------
    // SKIN
    // -------------------------------------

    public let skinInterface: Skin_Interface
    public let rfpReceiver: Skin_RFPReceiver
    public let rfpSender: Skin_RFPSender
    public let skinOutput: Skin_Output
    public let audio: Skin_LiveInputAudio

    // NEW: Live input (gyro)
    public let gyro: Skin_LiveInputGyro

    // -------------------------------------
    // INIT
    // -------------------------------------

    public init(config: Runtime_Config) {

        // --- core
        self.field = Core_Field()
        self.stepEngine = Core_StepEngine()
        self.detector = Core_ClusterDetector()

        // --- skin base
        self.skinInterface = Skin_Interface(field: field)

        self.audio = Skin_LiveInputAudio(interface: skinInterface)

        self.rfpReceiver = try! Skin_RFPReceiver(
            port: config.rfpPort,
            interface: skinInterface
        )

        self.rfpSender = Skin_RFPSender(
            host: "255.255.255.255",
            port: config.rfpPort
        )

        self.skinOutput = Skin_Output(sender: rfpSender)

        // --- live input
        self.gyro = Skin_LiveInputGyro(interface: skinInterface)
    }

    // -------------------------------------
    // START
    // -------------------------------------

    public func start() {

        if field.nodes.isEmpty {

            let count = 500

            // --- create nodes
            for i in 0..<count {

                let tensor = Core_Tensor([
                    Float.random(in: -1...1),
                    Float.random(in: -1...1),
                    0, 0, 0, 0
                ])

                // 🔥 NEW: identity bias
                let bias = Core_Tensor([
                    Float.random(in: -0.2...0.2),
                    Float.random(in: -0.2...0.2),
                    Float.random(in: -0.2...0.2),
                    Float.random(in: -0.2...0.2),
                    0,
                    0
                ])

                let node = Core_Node(
                    id: Core_NodeID(
                        low: UInt64(i),
                        high: UInt64(i)
                    ),
                    tensor: tensor,
                    coherence: 0,
                    markov: 0,
                    bias: bias
                )

                field.addNode(node)
            }

            audio.start()

            // --- create interactions (random graph)
            var inters: [Core_Interaction] = []

            for i in 0..<count {
                for _ in 0..<4 {
                    let j = Int.random(in: 0..<count)

                    if i != j {
                        inters.append(
                            Core_Interaction(
                                i: i,
                                j: j,
                                kij: 0.5
                            )
                        )
                    }
                }
            }

            field.setInteractions(inters)
        }

        // --- start live input
        gyro.start()
    }
}
