//
//  UI_RootView.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import SwiftUI

public struct UI_RootView: View {

    @StateObject private var viewModel: UI_FieldViewModel

    public init(context: Runtime_Context, config: Runtime_Config) {
        _viewModel = StateObject(wrappedValue: UI_FieldViewModel(context: context, config: config))
    }

    public var body: some View {
        UI_FieldView(viewModel: viewModel)
            .onAppear {
                viewModel.start()
            }
    }
}
