//
//  UI_FieldView..swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
import SwiftUI

struct UI_FieldView: View {

    @ObservedObject var vm: UI_FieldViewModel

    var body: some View {
        ZStack {
            PlasmaView(state: vm.state)
        }
        .ignoresSafeArea()
    }
}
