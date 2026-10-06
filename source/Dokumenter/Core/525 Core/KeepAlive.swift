//
//  KeepAlive.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import AVFoundation

class BackgroundKeeper {
    
    static let shared = BackgroundKeeper()
    private var audioPlayer: AVAudioPlayer?
    
    func startKeepingAlive() {
        do {
            // 1. Fortell iOS at vi spiller musikk (selv om vi er stille)
            // .mixWithOthers er VIKTIG, ellers stopper Spotify-en din når du starter Core.
            try AVAudioSession.sharedInstance().setCategory(.playback, options: .mixWithOthers)
            try AVAudioSession.sharedInstance().setActive(true)
            
            // 2. Vi trenger ikke faktisk spille en lydfil,
            // ofte holder det at sesjonen er aktiv.
            // Men for å være 110% sikker, kan man spille en tom lyd.
            // For nå holder vi det enkelt med bare sesjonen.
            
            print("🟢 Background Keeper Active (Audio Session started)")
            
        } catch {
            print("🔴 Failed to setup background keeper: \(error)")
        }
    }
}
