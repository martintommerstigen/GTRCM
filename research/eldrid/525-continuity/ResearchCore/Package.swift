// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "ContinuityKernel",
    platforms: [.macOS(.v13), .iOS(.v17)],
    products: [.library(name: "ContinuityKernel", targets: ["ContinuityKernel"])],
    targets: [
        .target(name: "ContinuityKernel"),
        .testTarget(name: "ContinuityKernelTests", dependencies: ["ContinuityKernel"])
    ]
)
