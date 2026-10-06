//
//  Skin_Membrane.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 24/03/2026.
//
import simd

final class Skin_Membrane {

    private let context: Runtime_Context
    private let input: Skin_Interface
    private let adapter: Bridge_CoreSkinAdapter

    init(context: Runtime_Context) {
        self.context = context

        // 🔥 IKKE hent stepper fra utsiden
        self.input = Skin_Interface(context: context)

        self.adapter = Bridge_CoreSkinAdapter(context: context)
    }

    // =====================================================
    // 🌐 INPUT
    // =====================================================

    func receiveNetwork(
        direction: SIMD3<Float>,
        amplitude: Float,
        coherence: Float
    ) {
        input.receiveNetwork(
            direction: direction,
            amplitude: amplitude,
            coherence: coherence
        )
    }

    // =====================================================
    // 📡 OUTPUT
    // =====================================================

    func pullState() -> Skin_State {
        return adapter.pullState()
    }
}
