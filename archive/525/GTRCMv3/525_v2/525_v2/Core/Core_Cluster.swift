//
//  Core_Cluster.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public struct Core_Cluster {
    public let indices: Set<Int>
    public let coherence: Float
}

public final class Core_ClusterDetector {

    public init() {}

    public func detect(field: Core_Field, threshold: Float) -> [Core_Cluster] {

        var visited = Set<Int>()
        var clusters: [Core_Cluster] = []

        for i in field.nodes.indices {
            if visited.contains(i) { continue }

            var stack = [i]
            var group = Set<Int>()

            while let current = stack.popLast() {
                if visited.contains(current) { continue }
                visited.insert(current)
                group.insert(current)

                for inter in field.interactions {
                    let neighbor: Int?

                    if inter.i == current { neighbor = inter.j }
                    else if inter.j == current { neighbor = inter.i }
                    else { neighbor = nil }

                    if let j = neighbor {
                        let c = Core_Coherence.compute(
                            field.nodes[current].tensor,
                            field.nodes[j].tensor
                        )

                        if c > threshold {
                            stack.append(j)
                        }
                    }
                }
            }

            if group.count > 1 {
                let avg = group.map { field.nodes[$0].coherence }.reduce(0, +) / Float(group.count)
                clusters.append(Core_Cluster(indices: group, coherence: avg))
            }
        }

        return clusters
    }
}
