//
//  CoreDashboardView.swift
//  525
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

struct CoreDashboardView: View {
    @ObservedObject var core: GTRCMCore
    
    var body: some View {
        VStack(spacing: 20) {
            Text("GTRCM CORE ACTIVE")
                .font(.largeTitle)
                .bold()
                .foregroundColor(.green)
            
            Divider()
            
            VStack(alignment: .leading, spacing: 10) {
                Text("STATUS:")
                    .font(.caption)
                    .foregroundColor(.gray)
                
                HStack {
                    Text("Trust:")
                    Spacer()
                    Text(String(format: "%.2f", core.currentState.trustLevel))
                }
                HStack {
                    Text("Entropy:")
                    Spacer()
                    Text(String(format: "%.2f", core.currentState.entropy))
                }
                HStack {
                    Text("Energy:")
                    Spacer()
                    Text(String(format: "%.2f", core.currentState.energyReserve))
                }
            }
            .padding()
            .background(Color.gray.opacity(0.1))
            .cornerRadius(10)
            
            Spacer()
            
            Text("Listening for Skin...")
                .font(.caption)
                .italic()
        }
        .padding()
    }
}
