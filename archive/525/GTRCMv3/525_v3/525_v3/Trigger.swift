//
//  Trigger.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 24/03/2026.
//

import Network

func triggerLocalNetworkPermission() {
    let connection = NWConnection(
        host: "10.0.0.235",
        port: 52525,
        using: .tcp
    )

    connection.stateUpdateHandler = { state in
        print("TCP STATE:", state)
    }

    connection.start(queue: .main)
}
