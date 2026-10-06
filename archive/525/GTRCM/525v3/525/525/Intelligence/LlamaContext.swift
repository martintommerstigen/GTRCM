//
//  LlamaContext.swift
//  525
//import Foundation
import Foundation
import llama

actor LlamaContext {

    private let model: OpaquePointer
    private let context: OpaquePointer

    init(modelPath: String) throws {
        llama_backend_init()

        let mparams = llama_model_default_params()
        guard let m = llama_model_load_from_file(modelPath, mparams) else {
            throw NSError(domain: "Llama", code: 1)
        }
        self.model = m

        var cparams = llama_context_default_params()
        cparams.n_ctx = 2048

        guard let ctx = llama_init_from_model(m, cparams) else {
            throw NSError(domain: "Llama", code: 2)
        }
        self.context = ctx
    }
}
//  Created by Martin Tømmerstigen on 20/01/2026.
//

