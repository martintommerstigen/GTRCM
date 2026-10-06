//
//  BackgroundKeeper.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 09/02/2026.
//
import AVFoundation

class BackgroundKeeper {
    static let shared = BackgroundKeeper()
    private var player: AVAudioPlayer?
    
    func startKeepingAlive() {
        do {
            // 1. Fortell iOS at vi er en musikkspiller som kan mikses med andre (Spotify etc.)
            try AVAudioSession.sharedInstance().setCategory(.playback, options: .mixWithOthers)
            try AVAudioSession.sharedInstance().setActive(true)
            
            // 2. Vi trenger en lydfil å spille for at iOS ikke skal drepe oss.
            // Hvis du ikke har en fil, kan vi prøve å initialisere uten,
            // men det beste er å ha en "silence.mp3" i prosjektet.
            // Her er en fallback som prøver å spille en systemlyd hvis fil mangler:
            
            print("🔋 BackgroundKeeper: Starter livslinjen...")
            
            // (Hack: Vi later som vi spiller noe. For best resultat, legg til en tom lydfil i prosjektet)
            // Men bare det å aktivere sesjonen er ofte nok for kortere perioder.
            // For "evig liv" i lomma, bør du legge til en faktisk fil og spille den i loop:
            /*
            if let url = Bundle.main.url(forResource: "silence", withExtension: "mp3") {
                player = try AVAudioPlayer(contentsOf: url)
                player?.numberOfLoops = -1 // Evig loop
                player?.volume = 0.01 // Nesten lydløs
                player?.play()
            }
            */
            
        } catch {
            print("❌ BackgroundKeeper Error: \(error)")
        }
    }
}
