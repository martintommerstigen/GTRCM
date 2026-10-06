//
//  Skin_LiveInputAudio.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 25/03/2026.
//
import Foundation
import AVFoundation
import Accelerate

final class Skin_LiveInputAudio {

    private let engine = AVAudioEngine()
    private let bus = 0

    var onEnergy: ((Float) -> Void)?

    func start() {

        let input = engine.inputNode
        let format = input.outputFormat(forBus: bus)

        input.installTap(onBus: bus, bufferSize: 1024, format: format) { [weak self] buffer, _ in

            guard let channel = buffer.floatChannelData?[0] else { return }
            let frameCount = Int(buffer.frameLength)

            var rms: Float = 0
            vDSP_rmsqv(channel, 1, &rms, vDSP_Length(frameCount))

            self?.onEnergy?(rms)
        }

        do {
            try engine.start()
        } catch {
            print("Audio start error:", error)
        }
    }

    func stop() {
        engine.inputNode.removeTap(onBus: bus)
        engine.stop()
    }
}
