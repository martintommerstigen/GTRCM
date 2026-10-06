//
//  Skin_LiveInputAudio.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 22/03/2026.
//
import Foundation
import AVFoundation
import Accelerate

public final class Skin_LiveInputAudio {
    
    private let engine = AVAudioEngine()
    private let interface: Skin_Interface
    
    private let fftSize: Int = 1024
    private var window: [Float]
    private var fftSetup: FFTSetup?
    
    private var smoothedLow: Float = 0
    private var smoothedMid: Float = 0
    private var smoothedHigh: Float = 0
    
    private let smoothing: Float = 0.2
    private let gain: Float = 8.0
    
    public init(interface: Skin_Interface) {
        self.interface = interface
        
        self.window = vDSP.window(ofType: Float.self,
                                 usingSequence: .hanningDenormalized,
                                 count: fftSize,
                                 isHalfWindow: false)
        
        self.fftSetup = vDSP_create_fftsetup(vDSP_Length(log2(Float(fftSize))),
                                             FFTRadix(kFFTRadix2))
    }
    
    // -------------------------------------
    // START
    // -------------------------------------
    
    public func start() {
        
        let input = engine.inputNode
        let format = input.outputFormat(forBus: 0)
        
        input.installTap(onBus: 0,
                         bufferSize: AVAudioFrameCount(fftSize),
                         format: format) { [weak self] buffer, _ in
            
            self?.process(buffer: buffer)
        }
        
        do {
            try engine.start()
        } catch {
            print("Audio engine failed:", error)
        }
    }
    
    public func stop() {
        engine.stop()
        engine.inputNode.removeTap(onBus: 0)
    }
    
    // -------------------------------------
    // PROCESS
    // -------------------------------------
    
    private func process(buffer: AVAudioPCMBuffer) {
        
        guard let channelData = buffer.floatChannelData?[0] else { return }
        
        let frameCount = Int(buffer.frameLength)
        if frameCount < fftSize { return }
        
        var samples = Array(UnsafeBufferPointer(start: channelData,
                                                count: fftSize))
        
        // window
        vDSP_vmul(samples, 1,
                  window, 1,
                  &samples, 1,
                  vDSP_Length(fftSize))
        
        // split complex
        var real = [Float](repeating: 0, count: fftSize/2)
        var imag = [Float](repeating: 0, count: fftSize/2)
        
        real.withUnsafeMutableBufferPointer { realPtr in
            imag.withUnsafeMutableBufferPointer { imagPtr in
                
                var split = DSPSplitComplex(realp: realPtr.baseAddress!,
                                            imagp: imagPtr.baseAddress!)
                
                samples.withUnsafeBufferPointer { ptr in
                    ptr.baseAddress!.withMemoryRebound(to: DSPComplex.self,
                                                      capacity: fftSize) { complexPtr in
                        vDSP_ctoz(complexPtr, 2,
                                  &split, 1,
                                  vDSP_Length(fftSize/2))
                    }
                }
                
                // FFT
                vDSP_fft_zrip(fftSetup!,
                              &split,
                              1,
                              vDSP_Length(log2(Float(fftSize))),
                              FFTDirection(FFT_FORWARD))
                
                // magnitude
                var mags = [Float](repeating: 0, count: fftSize/2)
                vDSP_zvmags(&split, 1,
                            &mags, 1,
                            vDSP_Length(fftSize/2))
                
                // sqrt
                var magnitudes = [Float](repeating: 0, count: fftSize/2)
                vvsqrtf(&magnitudes, mags, [Int32(fftSize/2)])
                
                analyzeBands(magnitudes: magnitudes)
            }
        }
    }
    
    // -------------------------------------
    // BANDS
    // -------------------------------------
    
    private func analyzeBands(magnitudes: [Float]) {
        
        let count = magnitudes.count
        
        // grove bånd (funksjonelt, ikke perfekt FFT-mapping)
        let lowRange = 0..<(count / 16)
        let midRange = (count / 16)..<(count / 4)
        let highRange = (count / 4)..<(count / 2)
        
        let low = average(magnitudes, range: lowRange)
        let mid = average(magnitudes, range: midRange)
        let high = average(magnitudes, range: highRange)
        
        // smoothing (hindrer jitter)
        smoothedLow += (low - smoothedLow) * smoothing
        smoothedMid += (mid - smoothedMid) * smoothing
        smoothedHigh += (high - smoothedHigh) * smoothing
        
        // total energi
        let energy = (smoothedLow + smoothedMid + smoothedHigh) / 3
        
        // 🔥 gain + compression (kritisk)
        let boosted = energy * gain
        let compressed = tanh(boosted)
        
        if compressed < 0.01 { return }
        
        // 🔥 tensor med flere frekvenskomponenter
        let tensor = Core_Tensor([
            smoothedLow * compressed,
            -smoothedLow * compressed,
            smoothedMid * compressed,
            -smoothedMid * compressed,
            smoothedHigh * compressed,
            -smoothedHigh * compressed
        ])
        
        // 🔥 inject til feltet
        interface.injectGlobal(tensor)
    }
    
    // -------------------------------------
    // HELPERS
    // -------------------------------------
    
    private func average(_ data: [Float], range: Range<Int>) -> Float {
        guard !range.isEmpty else { return 0 }
        
        var sum: Float = 0
        for i in range {
            sum += data[i]
        }
        
        return sum / Float(range.count)
    }
}
