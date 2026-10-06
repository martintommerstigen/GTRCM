//
//  UI_FieldViewModel.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import SwiftUI
import Combine

public final class UI_FieldViewModel: ObservableObject {

    @Published public var nodes: [Core_Node] = []
    @Published public var clusters: [Core_Cluster] = []

    public let context: Runtime_Context
    private let config: Runtime_Config

    private var timer: Timer?

    public init(context: Runtime_Context, config: Runtime_Config) {
        self.context = context
        self.config = config
    }

    public func start() {
        timer = Timer.scheduledTimer(withTimeInterval: 1.0 / 30.0, repeats: true) { [weak self] _ in
            self?.refresh()
        }
    }

    private func refresh() {
        let field = context.field
        nodes = field.nodes
        clusters = context.detector.detect(field: field, threshold: config.clusterThreshold)
    }
}
