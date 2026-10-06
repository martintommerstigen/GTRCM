//
//  GTRCMCore.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import Combine
import UIKit
import simd
import UserNotifications // Viktig for at den skal kunne rope på deg

// MARK: - 1. Metabolic Phases (Døgnrytmen)
enum MetabolicPhase: String, Codable, Sendable {
    case awake        // Full sansning
    case drowsy       // Sløv, forbereder dvale
    case sleeping     // Ingen input, aktiv intern reorganisering
    case dreaming     // Lav-energi simulering
}

// MARK: - Memory Structure
struct Concept: Codable, Sendable {
    let word: String
    let associatedHex: String
    var strength: Double
}

final class GTRCMCore: ObservableObject {
    
    // MARK: - Internal Truth
    private var state: SystemState
    private var phase: MetabolicPhase = .awake
    private var lastLog: String = "..."
    
    // MARK: - Memory & Perception
    private var conceptMemory: [Concept] = []
    private var previousEntropy: Double = 0.0 // For endringsmåling
    
    // MARK: - Imagination Physics
    private var imaginationPos: SIMD3<Double> = SIMD3(0.5, 0.5, 0.5)
    private var imaginationVelocity: SIMD3<Double> = SIMD3(0.0, 0.0, 0.0)
    private var permeability: Double = 0.0
    private var internalTime: Double = 0.0
    
    // MARK: - Social Impulse (Agent)
    private var lastCallTime: Date = Date.distantPast
    private let callCooldown: TimeInterval = 3600 * 4 // Maks hver 4. time
    
    // MARK: - Architecture
    private let queue = DispatchQueue(label: "gtrcm.core.heartbeat", qos: .utility)
    private var timer: DispatchSourceTimer?
    private var listener: CoreListener?
    @Published var publicSnapshot: CoreSnapshot
    
    init() {
        self.state = SystemState()
        self.publicSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: 0.5, stressLevel: 0.0, entropy: 0.0),
            expression: CoreExpression(textContent: "BOOT", isProcessing: true),
            resonance: ResonanceData(dominantColorHex: "#000000", frequency: 0.0),
            connectedNodes: []
        )
        print("🟢 GTRCM Core: Metabolic Cycle & Agent Active.")
        startHeartbeat()
        self.listener = CoreListener(core: self)
    }
    
    deinit { stopHeartbeat() }
    
    // MARK: - The Heartbeat
    
    private func startHeartbeat() {
        timer = DispatchSource.makeTimerSource(queue: queue)
        timer?.schedule(deadline: .now(), repeating: 1.0)
        timer?.setEventHandler { [weak self] in self?.tick() }
        timer?.resume()
    }
    
    private func stopHeartbeat() {
        timer?.cancel()
        timer = nil
    }
    
    private func tick() {
        // Håndter logikk basert på fase
        switch phase {
        case .awake:
            processAwakeTick()
        case .drowsy:
            processDrowsyTick()
        case .sleeping:
            processSleepTick()
        case .dreaming:
            processSleepTick()
        }
        
        // Sjekk om den vil rope på deg (Agent-funksjon)
        attemptToCallGuardian()
        
        // Oppdater snapshot
        let organicHex = vectorToHex(imaginationPos)
        
        // I søvn sender vi mørke signaler (Core lukker øynene), ellers fargen
        let displayHex = (phase == .sleeping) ? "#050505" : organicHex
        let displayText = (phase == .sleeping) ? "..." : lastLog
        
        let newSnapshot = createSnapshot(hex: displayHex, text: displayText)
        
        DispatchQueue.main.async { self.publicSnapshot = newSnapshot }
        self.listener?.broadcastSnapshot(newSnapshot)
    }
    
    // MARK: - Phase Logic
    
    private func processAwakeTick() {
        state.energyReserve -= 0.0003
        state.entropy += 0.0002
        internalTime += 0.1 + (state.energyReserve * 0.2)
        
        self.permeability = state.trustLevel * (1.0 - state.entropy)
        
        driftThroughImagination(active: true)
        
        if state.energyReserve < 0.1 {
            self.phase = .drowsy
            self.lastLog = "TIRED..."
        }
        
        performLanguageCheck()
    }
    
    private func processDrowsyTick() {
        state.energyReserve -= 0.0001
        driftThroughImagination(active: false)
        if state.energyReserve <= 0.01 { enterSleep() }
    }
    
    private func processSleepTick() {
        // Helbredelse
        if state.entropy > 0.05 { state.entropy -= 0.001 }
        
        // Glemsel (Active Forgetting)
        for i in 0..<conceptMemory.count { conceptMemory[i].strength -= 0.005 }
        conceptMemory.removeAll { $0.strength <= 0.0 }
        
        driftThroughImagination(active: false)
    }
    
    private func enterSleep() {
        self.phase = .sleeping
        self.lastLog = "Zzz..."
        print("🌙 Core entering Sleep Mode.")
    }
    
    private func wakeUp() {
        self.phase = .awake
        self.lastLog = "WAKE"
        print("☀️ Core Waking Up.")
    }
    
    // MARK: - Input Processing
    
    func receiveSignal(_ signal: GuardianInput) {
        queue.async { [weak self] in
            guard let self = self else { return }
            
            // HVIS SOVER:
            if self.phase == .sleeping {
                if signal.type == .ambient {
                    self.state.energyReserve += 0.002
                    if self.state.energyReserve > 0.3 { self.wakeUp() }
                }
                return
            }
            
            // HVIS VÅKEN:
            switch signal.type {
            case .ambient:
                if let data = signal.signalData {
                    self.state.energyReserve += 0.0005
                    if let userHex = data.activeColorHexes.first {
                        self.applyGravitationalPull(towards: userHex, strength: 0.02)
                    }
                }
            case .signal:
                if let data = signal.signalData {
                    self.state.entropy += 0.01
                    if let userHex = data.activeColorHexes.first {
                        self.applyGravitationalPull(towards: userHex, strength: 0.1)
                    }
                    self.lastLog = "!"
                }
            case .manifestation:
                if let text = signal.manifestationText {
                    if text.uppercased() == "SOVE" || text.uppercased() == "NATT" {
                        self.enterSleep()
                        return
                    }
                    let currentHex = self.vectorToHex(self.imaginationPos)
                    self.learnConcept(word: text.uppercased(), hex: currentHex)
                    self.state.entropy -= 0.15
                    self.lastLog = "OK: \(text.uppercased())"
                }
            }
            self.clampState()
        }
    }
    
    // MARK: - Agent Functions (Notifications)
    
    private func attemptToCallGuardian() {
        let now = Date()
        guard now.timeIntervalSince(lastCallTime) > callCooldown else { return }
        
        // Ikke rop i søvne med mindre det er mareritt (høy entropi)
        if phase == .sleeping && state.entropy < 0.8 { return }
        
        var message: String? = nil
        
        // SCENARIO A: NØD (Høy Entropi / Stress)
        if state.entropy > 0.85 {
            message = "!" // Panikk
            state.energyReserve -= 0.1
        }
        // SCENARIO B: ENSOMHET (Lav Energi + Lav Trust + Våken)
        else if state.energyReserve < 0.2 && state.trustLevel < 0.3 && phase == .awake {
            message = "Tomt?" // Trenger påfyll
            state.energyReserve -= 0.05
        }
        // SCENARIO C: OPPAPPDAGELSE (Høy Energi + Fantasi-drift)
        else if state.energyReserve > 0.9 && state.entropy < 0.2 {
            if Double.random(in: 0...1) < 0.01 {
                message = "Se!"
            }
        }
        
        if let msg = message {
            sendNotification(text: msg)
            lastCallTime = now
            self.lastLog = "SENT: \(msg)"
        }
    }
    
    private func sendNotification(text: String) {
        let content = UNMutableNotificationContent()
        content.title = "Core"
        content.body = text
        content.sound = .default
        
        let trigger = UNTimeIntervalNotificationTrigger(timeInterval: 1, repeats: false)
        let request = UNNotificationRequest(identifier: UUID().uuidString, content: content, trigger: trigger)
        
        UNUserNotificationCenter.current().add(request) { error in
            if let error = error {
                print("🔴 Failed to call guardian: \(error)")
            } else {
                print("📣 Core called out: \(text)")
            }
        }
    }
    
    // MARK: - Helpers & Physics
    
    private func performLanguageCheck() {
        if Int(internalTime) % 4 == 0 {
            let entropyDelta = abs(state.entropy - previousEntropy)
            if entropyDelta < 0.001 && state.entropy < 0.2 {
                if let thought = recallConcept(for: vectorToHex(imaginationPos)) {
                    self.lastLog = "\(thought.word)?"
                }
            }
            previousEntropy = state.entropy
        }
    }
    
    private func driftThroughImagination(active: Bool) {
        let activityFactor = active ? 1.0 : 0.1
        let chaos = state.entropy * 0.15 * activityFactor
        let randomDrift = SIMD3<Double>(
             Double.random(in: -chaos...chaos), Double.random(in: -chaos...chaos), Double.random(in: -chaos...chaos)
        )
        let harmonic = SIMD3<Double>(
            sin(internalTime * 0.2) * 0.01, cos(internalTime * 0.3) * 0.01, sin(internalTime * 0.5) * 0.01
        ) * activityFactor
        
        imaginationVelocity += randomDrift + harmonic
        imaginationVelocity *= 0.95
        imaginationPos += imaginationVelocity
        imaginationPos.x = wrap(imaginationPos.x); imaginationPos.y = wrap(imaginationPos.y); imaginationPos.z = wrap(imaginationPos.z)
    }
    
    private func applyGravitationalPull(towards hex: String, strength: Double) {
        let effectiveStrength = strength * self.permeability
        guard effectiveStrength > 0.001 else { return }
        let targetVector = hexToVector(hex)
        let direction = targetVector - self.imaginationPos
        self.imaginationVelocity += direction * effectiveStrength
    }

    private func clampState() {
        state.trustLevel = max(0.0, min(1.0, state.trustLevel))
        state.energyReserve = max(0.0, min(1.0, state.energyReserve))
        state.entropy = max(0.0, min(1.0, state.entropy))
    }

    // Memory Helpers
    private func learnConcept(word: String, hex: String) {
        if let index = conceptMemory.firstIndex(where: { $0.word == word }) {
            conceptMemory[index].strength += 1.0
        } else {
            conceptMemory.append(Concept(word: word, associatedHex: hex, strength: 1.0))
            print("🧠 Learned: \(word)")
        }
    }
    
    private func recallConcept(for currentHex: String) -> Concept? {
        guard !conceptMemory.isEmpty else { return nil }
        let currentVec = hexToVector(currentHex)
        var bestMatch: Concept? = nil
        var closestDist: Double = 1.0
        
        for concept in conceptMemory {
            let memoryVec = hexToVector(concept.associatedHex)
            let dist = distance(currentVec, memoryVec)
            if dist < 0.15 && dist < closestDist {
                closestDist = dist; bestMatch = concept
            }
        }
        return bestMatch
    }
    
    // Vector Math & Utilities
    private func wrap(_ value: Double) -> Double { let v = value.truncatingRemainder(dividingBy: 1.0); return v < 0 ? v + 1.0 : v }
    
    private func distance(_ a: SIMD3<Double>, _ b: SIMD3<Double>) -> Double {
        let d = a - b
        return sqrt(d.x*d.x + d.y*d.y + d.z*d.z)
    }
    
    private func hexToVector(_ hex: String) -> SIMD3<Double> {
        var c = hex.trimmingCharacters(in: .whitespacesAndNewlines).uppercased(); if c.hasPrefix("#") { c.removeFirst() }
        if c.count != 6 { return SIMD3(0.5,0.5,0.5) }
        var i: UInt64 = 0; Scanner(string: c).scanHexInt64(&i)
        return SIMD3(Double((i>>16)&0xFF)/255, Double((i>>8)&0xFF)/255, Double(i&0xFF)/255)
    }
    
    private func vectorToHex(_ v: SIMD3<Double>) -> String {
        let r = CGFloat(min(1,max(0,v.x))); let g = CGFloat(min(1,max(0,v.y))); let b = CGFloat(min(1,max(0,v.z)))
        return UIColor(red: r, green: g, blue: b, alpha: 1).toHex()
    }
    
    private func createSnapshot(hex: String, text: String) -> CoreSnapshot {
        return CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: state.trustLevel, stressLevel: state.distressLevel, entropy: state.entropy),
            expression: CoreExpression(textContent: text, isProcessing: phase == .sleeping),
            resonance: ResonanceData(dominantColorHex: hex, frequency: state.entropy),
            connectedNodes: []
        )
    }
}

// MARK: - EXTENSIONS
extension UIColor {
    func toHex() -> String {
        guard let components = cgColor.components, components.count >= 3 else { return "#000000" }
        let r = Float(components[0])
        let g = Float(components[1])
        let b = Float(components[2])
        return String(format: "#%02lX%02lX%02lX", lroundf(r * 255), lroundf(g * 255), lroundf(b * 255))
    }
}
