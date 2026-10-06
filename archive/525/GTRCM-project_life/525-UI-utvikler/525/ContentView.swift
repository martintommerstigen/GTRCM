//
//ContentView.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import SwiftUI

struct ContentView: View {
    var body: some View {
        Text("Se konsoll")
            .onAppear {
                let engine = DecisionEngine(maxSteps: 10)
                engine.run()
            }
    }
}
