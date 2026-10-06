//
//  _25App.swift
//  525
//
//  Created by Martin Tømmerstigen on 21/01/2026.
//
import SwiftUI
import SwiftData

@main
struct _525_CoreApp: App {
    // Dette er den EKTE hjernen nå
    @StateObject private var coreEngine = GTRCMCore()
    
    var body: some Scene {
        WindowGroup {
            // Core viser bare status, ikke Rondellen
            CoreDashboardView(core: coreEngine)
        }
    }
}
