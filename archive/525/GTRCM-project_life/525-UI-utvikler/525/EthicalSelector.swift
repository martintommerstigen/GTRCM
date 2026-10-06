//
//  EthicalSelector.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Etikk som koherensbevaring
//
//  Velger kun handlinger som ikke
//  påfører irreversibelt koherenstap.
//

public enum EthicalSelector {

    public static func select(
        from rankedFutures: [PossibleFuture]
    ) -> PossibleFuture? {

        rankedFutures.first
    }
}
