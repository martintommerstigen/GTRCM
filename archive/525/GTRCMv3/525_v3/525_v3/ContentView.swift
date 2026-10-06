//
//  ContentView.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import SwiftUI

struct ContentView: View {

    @StateObject var vm: UI_FieldViewModel
    private let context: Runtime_Context

    @Environment(\.scenePhase) private var scenePhase

    init() {

        triggerLocalNetworkPermission()

        let context = Runtime_Context()
        self.context = context

        let skin = Skin_Membrane(
            context: context
        )

        _vm = StateObject(
            wrappedValue: UI_FieldViewModel(skin: skin)
        )
    }

    var body: some View {
        UI_FieldView(vm: vm)
            .onAppear {
                context.start()
            }
            .onChange(of: scenePhase) { phase in
                switch phase {

                case .active:
                    print("🟢 ACTIVE")
                    // ❌ ikke resume lenger

                case .background:
                    print("🔴 BACKGROUND")
                    // ❌ ikke pause lenger

                case .inactive:
                    break

                @unknown default:
                    break
                }
            }
    }
}
