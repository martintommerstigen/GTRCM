//
//  Renderer.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//

import MetalKit
import simd

struct PlasmaUniforms {
    var coherence: Float
    var energy: Float
    var flow: Float
    var time: Float
    var resolution: SIMD2<Float>
}

final class Renderer: NSObject, MTKViewDelegate {

    var device: MTLDevice!
    var pipeline: MTLRenderPipelineState!
    var commandQueue: MTLCommandQueue!

    var startTime = CFAbsoluteTimeGetCurrent()

    var state = Skin_State(
        coherence: 0,
        energy: 0,
        flow: 0,
        direction: SIMD3<Float>(0,0,1)
    )

    func setup(view: MTKView) {
        device = view.device
        commandQueue = device.makeCommandQueue()

        let library = device.makeDefaultLibrary()!

        let pipelineDescriptor = MTLRenderPipelineDescriptor()
        pipelineDescriptor.vertexFunction = library.makeFunction(name: "vertex_main")
        pipelineDescriptor.fragmentFunction = library.makeFunction(name: "plasma_fragment")
        pipelineDescriptor.colorAttachments[0].pixelFormat = view.colorPixelFormat

        pipeline = try! device.makeRenderPipelineState(descriptor: pipelineDescriptor)
    }

    func draw(in view: MTKView) {

        guard let drawable = view.currentDrawable,
              let descriptor = view.currentRenderPassDescriptor else { return }

        let commandBuffer = commandQueue.makeCommandBuffer()!
        let encoder = commandBuffer.makeRenderCommandEncoder(descriptor: descriptor)!

        encoder.setRenderPipelineState(pipeline)

        let t = Float(CFAbsoluteTimeGetCurrent() - startTime)

        var uniforms = PlasmaUniforms(
            coherence: state.coherence,
            energy: state.energy,
            flow: state.flow,
            time: t,
            resolution: SIMD2<Float>(
                Float(view.drawableSize.width),
                Float(view.drawableSize.height)
            )
        )

        encoder.setFragmentBytes(&uniforms, length: MemoryLayout<PlasmaUniforms>.stride, index: 0)

        encoder.drawPrimitives(type: .triangle, vertexStart: 0, vertexCount: 6)

        encoder.endEncoding()
        commandBuffer.present(drawable)
        commandBuffer.commit()
    }

    func mtkView(_ view: MTKView, drawableSizeWillChange size: CGSize) {}
}
