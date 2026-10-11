// swift-tools-version: 6.0
import PackageDescription

let package = Package(
  name: "Minimal525",
  platforms: [.macOS(.v13), .iOS(.v16)],
  products: [
    .library(name: "Minimal525", targets: ["Minimal525"]),
    .executable(name: "525-sensorimotor-lab", targets: ["SensorimotorDemo"])
  ],
  targets: [
    .target(name: "Minimal525"),
    .executableTarget(name: "SensorimotorDemo", dependencies: ["Minimal525"]),
    .testTarget(name: "Minimal525Tests", dependencies: ["Minimal525"])
  ]
)
