# RustWorld code-first route — verified historical source map

**12 November 2026.** This is a small **question-first index of exact original code**, not another RustWorld repository, a deployment inventory, a full-history audit or an assertion of Git ancestry. All 12 listed paths were fetched from `martintommerstigen/GTRCM` at the exact `RustWorld` ref and their returned Git blob SHAs recorded in this run. The underlying collection was captured from Greg **6 October 2026**; it does not certify what runs on Greg or the iPhone today.

## Where a new LLM should start

- **What was preserved?** Open the [archive README](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md), then [OVERSIKT](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) and [project-index.json](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/project-index.json). The README reports 516 then-current files and 45 historical source files; OVERSIKT counts 561 source/data files and 45 Cargo manifests. These describe the *preservation snapshot*, not the current machine.
- **Which source implements a named component?** Choose a row below; open its code and adjacent modules at the same ref. Do **not** jump from a filename to a claim that it is installed, compiled or the latest variant.
- **Which branch/version is canonical?** None is established here. Hugin v4/v4_6, Yggdrasil local/networked, Sefirot early/RFP4 and 525 copies coexist. The archive itself says the Hugin names give a reading order, **not documented Git ancestry**.
- **Does it talk to Baton?** This archive is not the current Baton Core. Consult [Baton's separate newcomer guide](https://github.com/martintommerstigen/Baton/blob/docs/eik-repository-onboarding-2026-11-11/docs/START_HERE_NEW_LLM.md) and inspect current installation evidence before making integration claims.

## Direct source anchors (exact Git blob identities)

| Question / component | Exact original | Git blob SHA-1 | What the file actually shows |
|---|---|---|---|
| Archive orientation | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md) | `0852846a7af49832d15fd7b168a016cc34976c98` | The 6 Oct preservation README; not the live installation |
| Cargo and variant map | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) | `0d94b8e13ccd3baefa6b492597bd28f436d464a4` | 45 Cargo manifests, local dependencies and missing relative paths |
| Machine-readable project map | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/project-index.json) | `7323097902ea1ffc803ddbf15fc0d48d9acaaed1` | Crate dependency metadata and duplicate-file groups |
| Hugin RFP4 | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/hugin_4_6/src/main.rs) | `f18d37b93a8aa4176f1c797e003149cb91661645` | eframe application entrypoint; follow app/network/perception/render/simulation modules |
| Yggdrasil networked variant | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/ygdrasil/src/main.rs) | `3cfb7b2a700b3195e82435b2a23893ca288e3a12` | World tick, snapshot and YggdrasilLink broadcast |
| Sefirot RFP4 | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/sefirot_rfp4/src/main.rs) | `ddb38c54a3d0c7bdf8be192cd41189ed4f689007` | Separate Core and NetworkSkin processes/channels in this variant |
| Sefirot older telemetry | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/sefirot/src/main.rs) | `c73b2582d304f1866a0d7e011a49f3193557b78c` | Earlier 2,000-neuron startup and relational broadcast |
| Munin | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/munin/src/main.rs) | `05b72cee0db982e1b94493746f4c27e6f4288e7b` | EternalRoom simulation, observation and relational export |
| RFP4 packet | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/rfp4_node/src/packet.rs) | `a7e1fd161741aace0eb639f9ab9da3cabb13496e` | Ten little-endian f32 fields, 40-byte packet; no cross-version compatibility proven |
| 525 Core | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/DelteFiler/gtrcm/Core/525%20Core/GTRCMCore.swift) | `3077c5af29ce07afb750a1c61f241bf60efb8412` | Preserved Swift Core heartbeat/state variant |
| 525 Core network | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/DelteFiler/gtrcm/Core/525%20Core/CoreListener.swift) | `9fb986af01d9192ec279fc702b88240c1eb57e5d` | NWListener port 5250, newline-delimited JSON; comment 'localhost' is not proof of loopback binding |
| 525 Skin network | [source](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/DelteFiler/gtrcm/Skin%20IOS/525%20Skin/SocketCoreService.swift) | `510db6e1830c1a14b416345cc8607ebf503294f6` | NWConnection to localhost:5250 and JSON newline framing; one preserved copy |

## Three non-obvious traps

1. **Core/Skin boundary is a design rule, not a demonstrated network isolation property.** In this preserved 525 copy, Skin explicitly connects to `localhost:5250`. Core's `CoreListener.swift` constructs `NWListener(using: params, on: 5250)` and prints “localhost”, but the shown code does not explicitly restrict the listener to a loopback interface. Do not infer network exposure *or* loopback-only security from the print string. Verify bindings on the actual running build before making either claim.
2. **RFP protocol labels do not establish binary compatibility.** The preserved `RfpPacketV4` serializes 10 little-endian `f32` values into 40 bytes. Other protocol generations and Baton transports must be checked separately; no end-to-end interop test was performed here.
3. **History is not a release manifest.** `source/` and `history/` preserve variants and original paths; the archive README explicitly says the code was not run or rewritten during capture. Source presence is neither successful compilation nor evidence of a current installed 525, Hugin, Munin, Yggdrasil or Sefirot process.

## Source-verification recipe

For any selected row: open the URL, record `repository=martintommerstigen/GTRCM`, `ref=RustWorld`, exact path, returned Git blob SHA and any subsequent corrections. When deciding what runs **now**, require a separate authorized host/runtime read, installed artifact version, process or build ID, and a reproducible test. If these are unavailable, mark **unverified**, not “running”. This is a curated sample of 12 checked files from a 750-entry Git tree; **no complete branch history was read**.

For research novelty and negative physics results, return to the [GTRCM question-first router](https://github.com/martintommerstigen/GTRCM/blob/docs/eik-g2-g4-repo-navigation-2026-11-11/research/navigation/2026-11-12_QUESTION_FIRST_ROUTER.md); this page concerns historical program source, not fundamental-law derivation.
