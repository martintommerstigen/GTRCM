//
//  Skin_LiveInputGyro.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 25/03/2026.
//
import Foundation
import CoreMotion

final class Skin_LiveInputGyro {

    private let motion = CMMotionManager()
    var onUpdate: ((SIMD3<Float>) -> Void)?

    func start() {
        guard motion.isDeviceMotionAvailable else { return }

        motion.deviceMotionUpdateInterval = 1.0 / 60.0

        motion.startDeviceMotionUpdates(to: .main) { [weak self] data, _ in
            guard let d = data else { return }

            let g = d.gravity

            let dir = SIMD3<Float>(
                Float(g.x),
                Float(g.y),
                Float(g.z)
            )

            self?.onUpdate?(dir)
        }
    }

    func stop() {
        motion.stopDeviceMotionUpdates()
    }
}
