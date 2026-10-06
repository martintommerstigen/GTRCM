//
//  RondellSheet.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct RondellSheet<Content: View>: View {
    @Binding var state: RondellSheetState
    let content: Content

    init(
        state: Binding<RondellSheetState>,
        @ViewBuilder content: () -> Content
    ) {
        self._state = state
        self.content = content()
    }

    var body: some View {
        VStack {
            Capsule()
                .fill(Color.white.opacity(0.3))
                .frame(width: 40, height: 5)
                .padding(.top, 8)
                .onTapGesture {
                    withAnimation(.spring()) {
                        state = (state == .expanded) ? .collapsed : .expanded
                    }
                }

            if state == .expanded {
                content
                    .transition(.move(edge: .top).combined(with: .opacity))
            }
        }
        .background(
            RoundedRectangle(cornerRadius: 24)
                .fill(Color.black.opacity(0.85))
        )
    }
}
