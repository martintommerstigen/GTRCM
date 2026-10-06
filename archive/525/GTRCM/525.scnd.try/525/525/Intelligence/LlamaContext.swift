import Foundation
import LlamaSwift

enum LlamaRuntime {
    static var initialized = false

    static func ensureInitialized() {
        if !initialized {
            llama_backend_init()
            initialized = true
            print("🌍 LLaMA runtime initialisert")
        }
    }
}

actor LlamaContext {

    private let model: OpaquePointer
    private let ctx: OpaquePointer
    private let vocab: OpaquePointer

    init(modelPath: String) {
        LlamaRuntime.ensureInitialized()

        let modelParams = llama_model_default_params()
        guard let m = llama_model_load_from_file(modelPath, modelParams) else {
            fatalError("❌ Kunne ikke laste modell")
        }
        self.model = m

        // 🔑 HENT VOCAB
        guard let v = llama_model_get_vocab(m) else {
            fatalError("❌ Kunne ikke hente vocab")
        }
        self.vocab = v

        // 🔑 INITIALISER TOKENIZER (DETTE MANGLER I LLAMASWIFT)
        llama_vocab_init_tokenizer(v)

        var ctxParams = llama_context_default_params()
        ctxParams.n_ctx = 2048
        ctxParams.n_batch = 512

        guard let c = llama_init_from_model(m, ctxParams) else {
            fatalError("❌ Kunne ikke opprette context")
        }
        self.ctx = c

        print("🧠 Tokenizer + context initialisert korrekt")
    }

    deinit {
        llama_free(ctx)
        llama_model_free(model)
    }

    // ✅ TOKENISERING VIA VOCAB (IKKE model / ctx)
    private func tokenize(_ text: String) -> [llama_token] {
        guard !text.isEmpty else { return [] }

        return text.withCString { cStr in
            let len = Int32(strlen(cStr))
            let capacity = Int(len) + 8
            var tokens = [llama_token](repeating: 0, count: capacity)

            let n = llama_tokenize(
                vocab,
                cStr,
                len,
                &tokens,
                Int32(capacity),
                true,
                true
            )

            if n < 0 { return [] }
            return Array(tokens.prefix(Int(n)))
        }
    }

    func complete(prompt: String) async -> String {
        let tokens = tokenize(prompt)
        guard !tokens.isEmpty else {
            return "⚠️ Ingen tokens"
        }

        var batch = llama_batch_init(512, 0, 1)
        defer { llama_batch_free(batch) }

        batch.n_tokens = Int32(tokens.count)

        for i in 0..<tokens.count {
            batch.token[i] = tokens[i]
            batch.pos[i] = Int32(i)
            batch.n_seq_id[i] = 1
            if let seq = batch.seq_id?[i] { seq[0] = 0 }
            batch.logits[i] = (i == tokens.count - 1) ? 1 : 0
        }

        await Task.yield()

        let rc = llama_decode(ctx, batch)
        if rc != 0 {
            return "❌ llama_decode feilet (\(rc))"
        }

        return "🧠 Node 525 stabil (\(tokens.count) tokens)"
    }
}
