//
//  UdpTransport.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class UdpTransport {

    private var socket: Int32 = -1

    init() {
        socket = Darwin.socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP)

        guard socket >= 0 else {
            fatalError("Failed to create socket")
        }

        var enable: Int32 = 1
        setsockopt(
            socket,
            SOL_SOCKET,
            SO_BROADCAST,
            &enable,
            socklen_t(MemoryLayout<Int32>.size)
        )
    }

    func send(_ data: Data, host: String, port: UInt16) {

        var addr = sockaddr_in()
        addr.sin_len = UInt8(MemoryLayout<sockaddr_in>.size)
        addr.sin_family = sa_family_t(AF_INET)
        addr.sin_port = port.bigEndian

        _ = host.withCString { cstr in
            inet_pton(AF_INET, cstr, &addr.sin_addr)
        }

        let result = data.withUnsafeBytes { ptr in
            withUnsafePointer(to: &addr) { addrPtr in
                addrPtr.withMemoryRebound(to: sockaddr.self, capacity: 1) { sockPtr in
                    sendto(
                        socket,
                        ptr.baseAddress,
                        ptr.count,
                        0,
                        sockPtr,
                        socklen_t(MemoryLayout<sockaddr_in>.size)
                    )
                }
            }
        }

        if result < 0 {
            perror("sendto failed")
        } else {
            print("✅ Sent (result) bytes")
        }
    }

    deinit {
        close(socket)
    }
}
