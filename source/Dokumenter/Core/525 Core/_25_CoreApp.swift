//
//  _25_CoreApp.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI
import UserNotifications // <-- NY: Varslinger
import AVFoundation

@main
struct _25_CoreApp: App {
    
    @StateObject private var coreEngine = GTRCMCore()
    
    init() {
        // 1. Hold appen i live (Audio Session)
        BackgroundKeeper.shared.startKeepingAlive()
        
        // 2. Be om lov til å "Rope" på brukeren (Notifications)
        UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge]) { granted, error in
            if granted {
                print("🟢 Core: Voice permission granted.")
            } else {
                print("🔴 Core: Voice permission denied.")
            }
        }
    }
    
    var body: some Scene {
        WindowGroup {
            ContentView(core: coreEngine)
        }
    }
}
