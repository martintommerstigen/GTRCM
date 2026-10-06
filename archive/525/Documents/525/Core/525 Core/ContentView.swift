//
//  ContentView.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

struct ContentView: View {
    @ObservedObject var core: GTRCMCore
    
    var body: some View {
        ZStack {
            Color.black.edgesIgnoringSafeArea(.all)
            
            VStack(spacing: 30) {
                // Header
                VStack(spacing: 5) {
                    Text("GTRCM CORE")
                        .font(.system(size: 40, weight: .heavy, design: .monospaced))
                        .foregroundColor(.white)
                    Text("DAEMON ACTIVE")
                        .font(.caption)
                        .foregroundColor(.green)
                        .tracking(2)
                }
                
                Divider().background(Color.white.opacity(0.2))
                
                // Status Monitor
                VStack(alignment: .leading, spacing: 15) {
                    // Her brukes StatusRow
                    StatusRow(label: "ENERGY", value: calculateEnergyProxy(), color: .yellow)
                    StatusRow(label: "ENTROPY", value: core.publicSnapshot.state.entropy, color: .purple)
                    StatusRow(label: "TRUST", value: core.publicSnapshot.state.trustLevel, color: .blue)
                }
                .padding()
                .background(RoundedRectangle(cornerRadius: 15).fill(Color.white.opacity(0.05)))
                .padding(.horizontal)
                
                Spacer()
                
                Text("Service ID: \(core.publicSnapshot.id.uuidString.prefix(8))")
                    .font(.caption2)
                    .foregroundColor(.gray.opacity(0.5))
            }
        }
    }
    
    func calculateEnergyProxy() -> Double {
        return 1.0 - core.publicSnapshot.state.stressLevel
    }
}

// --- VIKTIG: Denne må være med i filen! ---
struct StatusRow: View {
    let label: String
    let value: Double
    let color: Color
    
    var body: some View {
        VStack(spacing: 5) {
            HStack {
                Text(label).font(.caption).bold().foregroundColor(color)
                Spacer()
                Text(String(format: "%.3f", value)).font(.caption).foregroundColor(.gray)
            }
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    Rectangle().fill(Color.gray.opacity(0.2))
                    Rectangle().fill(color).frame(width: geo.size.width * CGFloat(value))
                }
            }
            .frame(height: 4)
            .cornerRadius(2)
        }
    }
}
