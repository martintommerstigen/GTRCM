// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "CoreSkin525",
    platforms: [.macOS(.v13), .iOS(.v16)],
    products: [
        .library(name: "CoreSkin525", targets: ["CoreSkin525"]),
        .executable(name: "525lab", targets: ["Lab525"])
    ],
    targets: [
        .target(name: "CoreSkin525"),
        .executableTarget(name: "Lab525", dependencies: ["CoreSkin525"]),
        .testTarget(name: "CoreSkin525Tests", dependencies: ["CoreSkin525"])
    ]
)
