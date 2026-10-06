//
//  UI_NodeView.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import SwiftUI

public struct UI_NodeView: View {

    let node: Core_Node
    let index: Int

    public var body: some View {
        Circle()
            .fill(color)
            .frame(width: size, height: size)
    }

    private var size: CGFloat {
        CGFloat(max(4, min(20, node.coherence * 20)))
    }

    private var color: Color {
        Color(hue: Double(node.coherence), saturation: 0.8, brightness: 0.9)
    }
}
