//
//  Runtime_Loop.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import Foundation

public final class Runtime_Loop {

    private let context: Runtime_Context
    private let config: Runtime_Config
    private let nodeManager: Runtime_NodeManager

    private var timer: DispatchSourceTimer?

    public init(context: Runtime_Context, config: Runtime_Config) {
        self.context = context
        self.config = config
        self.nodeManager = Runtime_NodeManager(field: context.field)
    }

    public func start() {

        let interval = 1.0 / Double(config.tickRate)

        let timer = DispatchSource.makeTimerSource(queue: .global())
        timer.schedule(deadline: .now(), repeating: interval)

        timer.setEventHandler { [weak self] in
            self?.tick(dt: Float(interval))
        }

        self.timer = timer
        timer.resume()
    }

    public func stop() {
        timer?.cancel()
        timer = nil
    }

    private func tick(dt: Float) {

        // --- ensure nodes exist for incoming mapping
        // (simple strategy: assume indices are continuous)
        for i in 0..<context.field.nodes.count {
            let node = context.field.nodes[i]
            nodeManager.ensureNodeExists(index: i, id: node.id)
        }

        // --- step physics
        context.stepEngine.step(field: context.field, dt: dt)

        // --- detect clusters
        let clusters = context.detector.detect(field: context.field, threshold: config.clusterThreshold)

        if !clusters.isEmpty {
            print("Active clusters:", clusters.count)
        }

        // --- publish to network
        context.skinOutput.publish(field: context.field)
    }
}
