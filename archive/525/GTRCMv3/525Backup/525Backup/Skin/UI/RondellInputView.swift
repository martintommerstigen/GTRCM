//
//  RondellInputView.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import SwiftUI

struct RondellInputView: View {

    @State private var text: String = ""
    @State private var intensity: Double = 0.5
    @State private var sent: Bool = false

    // intensity = energi / puls
    // text = struktur / koherensforslag
    let onSend: (String, Double) -> Void
    let onReset: () -> Void

    var body: some View {
        VStack(spacing: 24) {

            // --- STRUKTURKANAL (Koherens) ---
            ZStack(alignment: .topLeading) {
                if text.isEmpty && !sent {
                    Text("Formuler en tanke…")
                        .foregroundColor(.white.opacity(0.25))
                        .padding(12)
                }

                if sent {
                    ScrollView {
                        Text(text)
                            .foregroundColor(.white.opacity(0.8))
                            .padding(12)
                    }
                    .frame(height: 120)
                } else {
                    TextEditor(text: $text)
                        .foregroundColor(.white)
                        .scrollContentBackground(.hidden)
                        .padding(8)
                        .frame(height: 120)
                }
            }
            .background(Color.white.opacity(sent ? 0.08 : 0.04))
            .overlay(
                RoundedRectangle(cornerRadius: 16)
                    .stroke(sent ? Color.white.opacity(0.3) : Color.white.opacity(0.1), lineWidth: sent ? 2 : 1)
            )
            .cornerRadius(16)

            // --- ENERGIKANAL (Puls / Drivkraft) ---
            VStack(alignment: .leading, spacing: 6) {
                HStack {
                    Text("INTENSITET")
                        .font(.caption2)
                        .bold()
                        .foregroundColor(.white.opacity(0.7))
                    Spacer()
                    Text(String(format: "%.2f", intensity))
                        .font(.caption2)
                        .foregroundColor(.white.opacity(0.4))
                }

                Slider(value: $intensity, in: 0...1)
                    .accentColor(sent ? .white : .white.opacity(0.6))
            }

            // --- SEND / RESET ---
            if !sent {
                Button(action: {
                    sent = true
                    onSend(text, intensity)
                }) {
                    Text("SEND")
                        .font(.headline)
                        .frame(maxWidth: .infinity)
                        .padding()
                        .background(
                            LinearGradient(
                                colors: [
                                    Color.white.opacity(0.2),
                                    Color.white.opacity(text.isEmpty ? 0.05 : 0.3)
                                ],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            )
                        )
                        .cornerRadius(14)
                }
                .disabled(text.isEmpty)
            } else {
                Text("Swipe horisontalt for å nullstille")
                    .font(.caption)
                    .foregroundColor(.white.opacity(0.4))
            }
        }
        .padding()
        .gesture(
            DragGesture().onEnded { g in
                if sent && abs(g.translation.width) > 60 {
                    text = ""
                    sent = false
                    onReset()
                }
            }
        )
    }
}
