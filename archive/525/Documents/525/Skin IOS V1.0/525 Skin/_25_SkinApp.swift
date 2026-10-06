//
//  _25_SkinApp.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

@main
struct _25_SkinApp: App {
    
    init() {
        // START BAKGRUNNS-TJENESTEN HER
        BackgroundKeeper.shared.startKeepingAlive()
    }
    
    var body: some Scene {
        WindowGroup {
            FluidInterfaceView()
                .preferredColorScheme(.dark) // GTRCM er alltid mørk
        }
    }
}
