//
//  ReflectionView.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Viser systemets egne refleksjoner
//  Ingen kontroll. Ingen input.
//  Kun observasjon.
//


import SwiftUI

public struct ReflectionView: View {

    @StateObject private var viewModel = ReflectionViewModel()
    private let ledger: ConsequenceLedger

    public init(ledger: ConsequenceLedger) {
        self.ledger = ledger
    }

    public var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {

                header

                if viewModel.isRunning {
                    runningIndicator
                }

                reflectionsList
            }
            .padding()
        }
        .onAppear {
            viewModel.processLedgerIfNeeded(ledger)
        }
    }

    // MARK: - Header

    private var header: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("Refleksjoner")
                .font(.title2)
                .fontWeight(.semibold)

            Text("Systemets egen observasjon av det som skjedde")
                .font(.subheadline)
                .foregroundColor(.secondary)
        }
    }

    // MARK: - Running indicator

    private var runningIndicator: some View {
        HStack(spacing: 8) {
            ProgressView()
                .scaleEffect(0.8)

            Text("Motoren reflekterer…")
                .font(.footnote)
                .foregroundColor(.secondary)
        }
        .padding(.vertical, 8)
    }

    // MARK: - Reflections list

    private var reflectionsList: some View {
        VStack(alignment: .leading, spacing: 12) {
            ForEach(viewModel.reflections) { reflection in
                ReflectionRow(reflection: reflection)
            }
        }
        .padding(.top, 8)
    }
}

// MARK: - Single reflection row

private struct ReflectionRow: View {

    let reflection: ReflectionItem

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(reflection.summary)
                .font(.body)
                .fixedSize(horizontal: false, vertical: true)
        }
        .padding(12)
        .background(
            RoundedRectangle(cornerRadius: 12)
                .fill(Color(.secondarySystemBackground))
        )
    }
}
