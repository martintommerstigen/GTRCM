//
//  Core_Field.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation
import simd

public struct Core_GlobalField {
    public var values: [Float] = Array(repeating: 0, count: 6)
}

public final class Core_Field {
    
    public private(set) var nodes: [Core_Node] = []
    public private(set) var interactions: [Core_Interaction] = []
    
    private var incoming: [(Int, Core_Tensor)] = []
    
    // 🔥 global input queue (thread-safe)
    private var globalIncoming: [Core_Tensor] = []
    
    // 🔥 weak global memory
    private var memory: [Float] = Array(repeating: 0, count: 6)
    
    public init() {}
    
    // -------------------------------------
    // INPUT
    // -------------------------------------
    
    public func enqueueContribution(nodeIndex: Int, delta: Core_Tensor) {
        incoming.append((nodeIndex, delta))
    }
    
    public func injectGlobal(_ tensor: Core_Tensor) {
        globalIncoming.append(tensor)
    }
    
    public func addNode(_ node: Core_Node) {
        nodes.append(node)
    }
    
    public func setInteractions(_ list: [Core_Interaction]) {
        interactions = list
    }
    
    // -------------------------------------
    // MAIN STEP
    // -------------------------------------
    
    public func applyStep(
        alpha: Float,
        beta: Float,
        gamma: Float,
        dt: Float
    ) {
        
        var nodes = self.nodes
        let interactions = self.interactions
        
        var delta = Array(repeating: Core_Tensor.zero, count: nodes.count)
        
        // ---------------- INCOMING ----------------
        
        let incomingCopy = incoming
        incoming.removeAll()
        
        for (i, d) in incomingCopy {
            if i < nodes.count {
                delta[i] = delta[i] + d
            }
        }
        
        // ---------------- GLOBAL INPUT ----------------
        
        let globalCopy = globalIncoming
        globalIncoming.removeAll()
        
        if !globalCopy.isEmpty {
            
            var globalSum = Core_Tensor.zero
            for t in globalCopy {
                globalSum = globalSum + t
            }
            
            let scaled = globalSum * 0.05
            
            // 🔥 lokal injeksjon
            let center = Int.random(in: 0..<nodes.count)
            let radius = 25
            
            for i in nodes.indices {
                if abs(i - center) < radius {
                    delta[i] = delta[i] + scaled
                }
            }
        }
        
        // ---------------- RELATIONAL ----------------
        
        for inter in interactions {
            
            let i = inter.i
            let j = inter.j
            
            if i >= nodes.count || j >= nodes.count { continue }
            
            let diff = nodes[j].tensor - nodes[i].tensor
            let influence = diff * (alpha * inter.kij * 0.1)
            
            delta[i] = delta[i] + influence
            delta[j] = delta[j] - influence
        }
        
        // ---------------- APPLY ----------------
        
        for i in nodes.indices {
            nodes[i].tensor = nodes[i].tensor + delta[i]
            nodes[i].tensor = nodes[i].tensor + nodes[i].bias * 0.02
        }
        
        // ---------------- MULTI-MODE FIELD ----------------
        
        let modeCount = 3
        var modes = Array(repeating: Core_GlobalField(), count: modeCount)
        var counts = Array(repeating: Float(0), count: modeCount)
        
        for (idx, n) in nodes.enumerated() {
            let m = idx % modeCount
            counts[m] += 1
            
            for k in 0..<6 {
                modes[m].values[k] += n.tensor.v[k]
            }
        }
        
        for m in 0..<modeCount {
            let c = max(counts[m], 1)
            for k in 0..<6 {
                modes[m].values[k] /= c
            }
        }
        
        // ---------------- MEMORY ----------------
        
        let memoryRate: Float = 0.003
        
        for k in 0..<6 {
            let avg = modes[0].values[k] // kun første mode (bevisst svak kobling)
            memory[k] += (avg - memory[k]) * memoryRate
        }
        
        let memTensor = Core_Tensor(memory)
        
        // ---------------- FIELD COUPLING ----------------
        
        for i in nodes.indices {
            
            let t = nodes[i].tensor.v
            
            let mode = modes[i % modeCount]
            
            var input: Float = 0
            for k in 0..<4 {
                input += mode.values[k] * t[k]
            }
            input *= 0.25
            
            let coherence = nodes[i].coherence
            
            // 🔥 faseforskyvning
            let phase = Float(i % 7) * 0.15
            
            let resonance = sin(input + phase)
            let mismatch = abs(coherence - input)
            
            // 🔥 konstruktiv
            nodes[i].tensor =
                nodes[i].tensor +
                nodes[i].tensor * (resonance * 0.02)
            
            // 🔥 destruktiv
            nodes[i].tensor =
                nodes[i].tensor -
                nodes[i].tensor * (mismatch * 0.02)
            
            // 🔥 svak memory (ikke locking)
            let diff = memTensor - nodes[i].tensor
            nodes[i].tensor =
                nodes[i].tensor + diff * 0.001
            
            // base decay
            nodes[i].tensor =
                nodes[i].tensor * 0.995
        }
        
        // ---------------- COHERENCE ----------------
        
        var accum = Array(repeating: Float(0), count: nodes.count)
        var countArr = Array(repeating: 0, count: nodes.count)
        
        for inter in interactions {
            
            let i = inter.i
            let j = inter.j
            
            if i >= nodes.count || j >= nodes.count { continue }
            
            let c = Core_Coherence.compute(
                nodes[i].tensor,
                nodes[j].tensor
            )
            
            accum[i] += c
            accum[j] += c
            
            countArr[i] += 1
            countArr[j] += 1
        }
        
        for i in nodes.indices {
            if countArr[i] > 0 {
                nodes[i].coherence =
                    accum[i] / Float(countArr[i])
            }
        }
        
        // ---------------- DECAY ----------------
        
        for i in nodes.indices {
            
            let c = nodes[i].coherence
            let decay = beta * (1 - c) * 0.15
            
            nodes[i].tensor = nodes[i].tensor * (1 - decay)
            nodes[i].tensor = nodes[i].tensor * (1 - gamma * dt * 0.2)
        }
        
        // ---------------- PHYSICAL LAYER ----------------
        
        let repulsionRadius: Float = 25.0
        let repulsionStrength: Float = 0.08
        
        for i in nodes.indices {
            
            let t = nodes[i].tensor.v
            
            let force = SIMD2<Float>(
                t[0] - t[1],
                t[2] - t[3]
            )
            
            var relational = SIMD2<Float>(0, 0)
            
            for inter in interactions {
                if inter.i == i || inter.j == i {
                    
                    let j = (inter.i == i) ? inter.j : inter.i
                    if j >= nodes.count { continue }
                    
                    let diff = nodes[j].position - nodes[i].position
                    relational += diff * inter.kij * 0.003
                }
            }
            
            var repulsion = SIMD2<Float>(0, 0)
            
            for j in nodes.indices {
                if i == j { continue }
                
                let diff = nodes[i].position - nodes[j].position
                let dist = simd_length(diff) + 0.001
                
                if dist < repulsionRadius {
                    let dir = diff / dist
                    let strength = (repulsionRadius - dist) / repulsionRadius
                    repulsion += dir * strength * repulsionStrength
                }
            }
            
            nodes[i].velocity += force * 0.02
            nodes[i].velocity += relational
            nodes[i].velocity += repulsion
            
            let energy = nodes[i].tensor.norm()
            let damping: Float = energy > 0.1 ? 0.97 : 0.90
            
            nodes[i].velocity *= damping
            
            let maxSpeed: Float = 2.0
            let speed = simd_length(nodes[i].velocity)
            
            if speed > maxSpeed {
                nodes[i].velocity =
                    normalize(nodes[i].velocity) * maxSpeed
            }
            
            nodes[i].position += nodes[i].velocity * dt
        }
        
        self.nodes = nodes
    }
}
