//
//  SkinBio_Sensors.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

public final class SkinBio_Sensors {

    private let interface: Skin_Interface

    public init(interface: Skin_Interface) {
        self.interface = interface
    }

    public func simulateTouch(nodeIndex: Int, intensity: Float) {
        let tensor = Core_Tensor([intensity,0,0,0,0,0])
        interface.inject(nodeIndex: nodeIndex, tensor: tensor)
    }
}
