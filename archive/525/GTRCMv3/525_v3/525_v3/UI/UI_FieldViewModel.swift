//
//  UI_FieldViewModel.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//

import Foundation
import simd
import Combine

final class UI_FieldViewModel: ObservableObject {

    private let skin: Skin_Membrane

    @Published var state: Skin_State = Skin_State(
        coherence: 0,
        energy: 0,
        flow: 0,
        direction: SIMD3<Float>(0,0,1)
    )

    private var timer: Timer?

    init(skin: Skin_Membrane) {
        self.skin = skin
        start()
    }

    // =====================================================
    // 🔁 LOOP
    // =====================================================

    private func start() {

        timer = Timer.scheduledTimer(withTimeInterval: 0.016, repeats: true) { [weak self] _ in
            self?.update()
        }
    }

    private func update() {

        // 🔥 hent observasjon fra Core via adapter
        state = skin.pullState()
    }

    deinit {
        timer?.invalidate()
    }
}
