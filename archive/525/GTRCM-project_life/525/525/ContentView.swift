//
//ContentView.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//


import SwiftUI

struct ContentView: View {

    var body: some View {

        // MIDLERTIDIG snapshot - kun for visuell testing
                let snapshot = CoreSnapshot(
                    state: SystemState(),
                    lifePhase: .mechanical,
                    onSignal: { _ in
                        // Gjør ingenting i preview/test-modus
                        print("Signal sent from ContentView (Ignored)")
                    }
                )
        }
    }
