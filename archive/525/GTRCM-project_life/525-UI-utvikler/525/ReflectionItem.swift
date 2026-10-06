//
// ReflectionItem.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct ReflectionItem: Identifiable {

    public let id = UUID()

    public let step: Int
    public let summary: String
    public let rationale: [String]
    public let costs: [String]
    public let avoided: [String]

    public init(
        step: Int,
        summary: String,
        rationale: [String],
        costs: [String],
        avoided: [String]
    ) {
        self.step = step
        self.summary = summary
        self.rationale = rationale
        self.costs = costs
        self.avoided = avoided
    }
}
