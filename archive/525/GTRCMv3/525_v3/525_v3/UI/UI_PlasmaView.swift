//
//  UI_PlasmaView..swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import SwiftUI
import MetalKit

struct PlasmaView: UIViewRepresentable {

    var state: Skin_State

    func makeCoordinator() -> Renderer {
        Renderer()
    }

    func makeUIView(context: Context) -> MTKView {
        let view = MTKView()

        view.device = MTLCreateSystemDefaultDevice()
        view.delegate = context.coordinator
        view.framebufferOnly = false

        context.coordinator.setup(view: view)

        return view
    }

    func updateUIView(_ uiView: MTKView, context: Context) {
        context.coordinator.state = state
    }
}
