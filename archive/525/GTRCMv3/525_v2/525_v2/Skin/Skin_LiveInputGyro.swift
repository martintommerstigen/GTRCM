//
//  Skin_LiveInputGyro..swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 22/03/2026.
//
import Foundation
import CoreMotion

public final class Skin_LiveInputGyro {

    private let motion = CMMotionManager()
    private let queue = OperationQueue()

    private let interface: Skin_Interface

    // tuning
    private let scale: Float = 1.5
    private let smoothing: Float = 0.2

    private var last: [Float] = [0, 0, 0]

    public init(interface: Skin_Interface) {
        self.interface = interface
    }

    public func start() {

        guard motion.isDeviceMotionAvailable else {
            print("Gyro not available")
            return
        }

        motion.deviceMotionUpdateInterval = 1.0 / 60.0

        motion.startDeviceMotionUpdates(to: queue) { [weak self] data, _ in
            guard let self = self, let d = data else { return }

            let g = d.rotationRate

            let raw: [Float] = [
                Float(g.x),
                Float(g.y),
                Float(g.z)
            ]

            // smoothing
            var smoothed: [Float] = []
            for i in 0..<3 {
                let v = self.last[i] * (1 - self.smoothing) + raw[i] * self.smoothing
                smoothed.append(v)
                self.last[i] = v
            }

            let x = smoothed[0] * self.scale
            let y = smoothed[1] * self.scale
            let z = smoothed[2] * self.scale

            let tensor = Core_Tensor([
                x, y, z,
                0, 0, 0
            ])

            // inject til node 0
            self.interface.inject(nodeIndex: 0, tensor: tensor)
        }
    }

    public func stop() {
        motion.stopDeviceMotionUpdates()
    }
}
