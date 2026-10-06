//
//  UI_App.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import SwiftUI

@main
struct UI_App: App {

    private let config = Runtime_Config()

    @StateObject private var holder = AppHolder()

    var body: some Scene {
        WindowGroup {
            UI_RootView(
                context: holder.context,
                config: holder.config
            )
            .onAppear {
                holder.start()
            }
        }
    }
}

// =========================================
// INTERNAL HOLDER (STABIL LIFECYCLE)
// =========================================

final class AppHolder: ObservableObject {

    let config = Runtime_Config()
    let context: Runtime_Context
    let loop: Runtime_Loop

    private var started = false

    init() {
        context = Runtime_Context(config: config)
        loop = Runtime_Loop(context: context, config: config)
    }

    func start() {
        guard !started else { return }
        started = true

        context.start()
        loop.start()
    }
}
