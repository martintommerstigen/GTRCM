//
//  GTRCMCore.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
import Foundation
import Combine

class GTRCMCore: ObservableObject {
    
    // Core sin indre tilstand
    @Published var currentState: SystemState
    @Published var lifePhase: LifePhase = .mechanical
    
    private var timer: AnyCancellable?
    
    init() {
        self.currentState = SystemState() // Starter fresh
        
        // Start hjerterytmen (1 sekunds intervall for Core)
        timer = Timer.publish(every: 1.0, on: .main, in: .common).autoconnect().sink { _ in
            self.tick()
        }
    }
    
    // Ett hjerteslag - Her lever logikken
    func tick() {
        // 1. Forbruk energi (eksistensiell kostnad)
        currentState.energyReserve -= 0.001
        
        // 2. Øk entropi (naturlig forfall)
        currentState.entropy += 0.0005
        
        // 3. Grenseverdier (Clamp)
        if currentState.energyReserve < 0 { currentState.energyReserve = 0 }
        if currentState.entropy > 1 { currentState.entropy = 1 }
        
        // Debug i konsollen så du ser den lever
        print("❤️ Core Tick: Energy \(String(format: "%.3f", currentState.energyReserve)) | Entropy \(String(format: "%.3f", currentState.entropy))")
    }
    
    // Mottak av signaler fra Skin (via nettverk senere)
    func receiveSignal(_ signal: GuardianInput) {
        print("📨 Core received signal: \(signal.type)")
        
        if let data = signal.signalData {
            // Eksempel: Guardian gir oppmerksomhet -> Energi opp, Entropi ned
            currentState.entropy -= (data.waveShape * 0.05)
            currentState.energyReserve += (data.wavelength * 0.05)
            
            // Sikre grenser
            if currentState.entropy < 0 { currentState.entropy = 0 }
            if currentState.energyReserve > 1 { currentState.energyReserve = 1 }
        }
    }
}
