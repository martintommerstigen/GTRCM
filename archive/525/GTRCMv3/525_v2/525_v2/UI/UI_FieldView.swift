//
//  UI_FieldView.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import SwiftUI

public struct UI_FieldView: View {

    @ObservedObject var viewModel: UI_FieldViewModel

    public init(viewModel: UI_FieldViewModel) {
        self.viewModel = viewModel
    }

    public var body: some View {
        GeometryReader { geo in
            ZStack {

                Color.black.ignoresSafeArea()

                ForEach(Array(viewModel.nodes.enumerated()), id: \.offset) { (index, node) in

                    let pos = position(for: node, in: geo.size)

                    UI_NodeView(node: node, index: index)
                        .position(pos)
                }

                VStack {
                    Spacer()

                    Text("Nodes: \(viewModel.nodes.count)")
                        .foregroundColor(.white)

                    Text("Clusters: \(viewModel.clusters.count)")
                        .foregroundColor(.white)
                }
                .padding()
            }
        }
    }

    // -------------------------------------
    // REAL POSITION (BASED ON TENSOR)
    // -------------------------------------

    private func position(for node: Core_Node, in size: CGSize) -> CGPoint {

        let t = node.tensor.v

        // bruk første 2 dimensjoner som posisjon
        let x = CGFloat(t[0])
        let y = CGFloat(t[1])

        // skaler inn i skjermen
        let scale: CGFloat = 100

        let px = size.width / 2 + x * scale
        let py = size.height / 2 + y * scale

        return CGPoint(x: px, y: py)
    }
}
