# 03 — Reproduksjonsprotokoll: fra arkivresultat til uavhengig kontroll

**Vilde Rolf · 25.10.2026 · STATUS PLAN / SOURCE AUDIT.** Oppgavene her er ikke erklært kjørt. GitHub Actions med grønn status for RustWorld er ikke fysikkreproduksjon. Vitenskapelig kildekrav: originalfil, faktisk utgave/SHA, fullstendig kjørekommando, miljø, input, seed, status, residual, konservasjonsregnskap, bevis/falsifikasjon og kilde til forventet verdi.

## 1. Loggformat per test

For hver kjøring lagres en maskinlesbar attest:

    {
      "branch": "...", "commit_sha": "...", "path": "...",
      "file_sha": "...", "runtime": "python version / rust toolchain",
      "dependencies": {"numpy": "...", "scipy": "..."},
      "command": "...", "seed": null, "input_digest": "...",
      "result_path": "...", "output_digest": "...",
      "exit_code": 0,
      "tolerance": "...", "measured": {}, "expected_from": "...",
      "independent_implementation": "yes/no",
      "cross_regime_holdout": "yes/no",
      "interpretation": "REP / DER / DEM / NEG / OPEN"
    }

Dater og merk om output er HIST (tidligere rapport), ORIG-CODE-RERUN (identisk originalprogram), INDEPENDENT-REPRO (uavhengig algoritme), eller EXPERIMENT (reell observasjon). De fire kategoriene er IKKE utskiftbare.

## 2. Prioriteringsmatrise for kjørbar originalkode

| ID | Originalt program eller rapport | Metode/deps | Første kontroll | Kvalitetskriterium / felle | Status denne økten |
|---|---|---|---|---|---|
| E12 | Privat Eira.pdf / E5–E12 originalprogram og JSON (foreløpig ikke lokalisert som sammenhengende kjørbar pakke) | Historiske Python scripts/JSON, avhengigheter må gjenfinnes | B129-B130 på 32 074 cover; B140 Θ3, B189→B202 radiusstigen | Ikke bruk endpoint-respons til å predikere egen derivert; uttømmende hold-out under isomorfi og endret radius | DELVIS PRIMÆR PDF lest; original code og B203 ikke nykjørt |
| M1 | main/experiments/microfluctuation_mass_gravity/model.py | Python NumPy; 1D 256, 12000 +12000, seeded | Persistens etter noise-off, og separat valgt 3D radial source | Kilden og inertialproxy allerede valgt | ORIGINALKODE LEST, IKKE KJØRT |
| M2 | main/experiments/microfluctuation_mass_gravity/falsify_shared_density.py | Python NumPy, master seed 12345, 24 replicas default | Reproduser Q, erasure barrier, M_trans, korrelasjoner og konstruktivt moteksempel | Form/scale ablasjon; ikke likestill Q med I | ORIGINALKODE LEST, IKKE KJØRT |
| GPU1 | GTRCM/source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py | JAX/JAXlib, NumPy, sklearn, matplotlib, tqdm; 128², 4000 updates x 57 600 kombinasjoner | Kontroll av konfigurasjon, normaliseringspunkt, independence av observables | Boundedness=1/(1+maxabs phi) stabiliseres av max-normalisering; omprøv uten normalisering og med alternative mål; omfattende ressurskostnad | ORIGINALKODE LEST, IKKE KJØRT |
| K1 | kaja/gtrcm-proof-roadmap-2026-10-19/experiments/kaja_endogenous_probes/dynamic_observability.py | Python 3.10+ standardbibliotek | 168 invertible GF2 maps, 1176 sensorpar, 8232 target-checks | Test valgt T vs statisk span, aktuell meter og historisk vilkår | ORIGINALKODE LEST, IKKE KJØRT |
| K2 | kaja/gtrcm-proof-roadmap-2026-10-19/experiments/kaja_recurrent_turnover/lineage_projection.py | Python standardbibliotek | Ressursloggen identisk under videreført individ og løpende erstatning | Usynlig identitet må ikke utledes av steady stock | RAPPORT LEST, IKKE KJØRT |
| T1 | tuva/clock-holonomy-response-2026-10-21/experiments/differentiation_2026_10_22/tuva_relational_parity_and_fwl.py | Python standardbibliotek | Alle 64 seksbitmønstre, 63 ekte delmarginaler, K4 8 vs0, 3-WL vs3-FWL | Sanntidsadgang til felles proveniens er IKKE automatisk tilgjengelig | RAPPORT LEST, IKKE KJØRT |
| V1 | vera/first-letter-2026-10-13/notes/2026-10-15_vera_lokal_bevaring_kollektiv_motrespons_og_skjerming.md | Delvis notat og rapporterte SciPy run | Lokalt generert kompensasjon −1/N; energi/rest og scaling N²/N⁴ | Positiv lokal m-tilpasning gir screening; felles modus kan være utilgjengelig | MATEMATIKK LEST, IKKE ORIGINALKJØRT |
| S1 | sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/internal_meter.py | NumPy/SciPy DOP853, n_m=100 perioder, start 0 | n_e/n_g koblet og ukoblet, direkte m-param re-run | Samme endepunkter, solver tolerance, måler tilbakevirkning | SCRIPT/README LEST, IKKE ORIGINALKJØRT |
| S2 | .../experiments/vera_backreaction/local_sector_escape.py | NumPy/SciPy, n=32 ring, k=K=m=1, g=.6 | Energi, conservation rho, k_eff=.64, begge dispersjonsgrener | Sum rho=0 i lukket graf, ingen monopolkilde; ingen eksakt lyskjegle | SCRIPT/README LEST, IKKE ORIGINALKJØRT |
| S3 | .../experiments/vera_backreaction/cycle_supported_source.py | NumPy/SciPy, n=32, U(1)-lignende oscillator | Persistent dynamisk intern syklus og stasjonær dipolkilde | Sentralt aktivt positivt ledd har kompenserende kilde; dynamikk valgt | SCRIPT/README LEST, IKKE ORIGINALKJØRT |
| S4 | .../experiments/qball_self_field/self_field.py | NumPy/SciPy solve_bvp, radial 1400–16001 samples, radius40, U=f²−2f⁴+f⁶ | A vs B S/E, Q, virial, tails, two q-boundaries, q∞ finite-differanse | Solver must succeed, mesh/tail residuals, not only plot. B optical conformal fails | SCRIPT/README LEST, IKKE ORIGINALKJØRT |
| S5 | .../experiments/qball_self_field/optical_response.py | NumPy/SciPy | Nulloptikk for konform B, optional effective gamma comparisons | Ingen «fysisk ny linsing» fra bare lapse | FILLISTE/NOTAT LEST, IKKE ORIGINALKJØRT |
| S6 | .../experiments/qball_self_field/einstein_qball.py | NumPy/SciPy solve_bvp, Einstein-skalar action antatt, q=100 & sweeps kappa | ADM/Komar, hydrostatic field residual, first law dM/dQ≈ω | Behold GR-action som antakelse, domain/missing tail, unit conversion; ikke påstå derivert GR | SCRIPT/README LEST, IKKE ORIGINALKJØRT |
| S7 | .../experiments/qball_self_field/tensor_constraint.py | NumPy/SciPy finite differences / brentq | Full Ricci tensorresidual, reproduser γ=1 ved vakkuum | Samme N med gamma=-1/0/1 skal ikke ha samme optikk | SCRIPT LEST, IKKE ORIGINALKJØRT |
| S8 | .../experiments/qball_self_field/third_harmonic.py + harmonic_time_check.py | NumPy/SciPy eig/solve_ivp, outgoing DtN, nonlinear evolution | 2nd-harmonic correction (~factor96) and cubic amplitude under independent time solver | Asymptotic lifetime/damping NOT actually resolved | SCRIPT/NOTATER LEST, IKKE ORIGINALKJØRT |
| S9 | .../experiments/gtrcm_composition/gtrcm_composition.py | NumPy/SciPy expm | Positive vs completely positive transpose on Bell, real composite tomography, wave/diffusion | Born, Hilbert/tensor-product and T already given | SCRIPT/NOTATER LEST, IKKE ORIGINALKJØRT |
| S10 | .../experiments/gtrcm_geometry/gtrcm_geometry.py + gtrcm_metric_audit.py | NumPy/SciPy | PSD/Gram CHSH, p-norm alternatives, classical no-go, optimize with certified limitations | SLSQP «success=false» must not be reported as certified optimum | RAPPORT/KODELISTE LEST, IKKE ORIGINALKJØRT |
| TIR | tiril/rustworld-commons-rc1-2026-10-12, headless tests | Rust, Python per Github Actions | 6 successful CI workflow runs on RC1 checked | Dette tester software policy/protokoll; ingen validert kosmologi, fysikk, bevissthet | CI SUCCESS verificert, fysikk UTEN CI |

Sti-forkortelsen «.../» i S2–S10 betyr nøyaktig samme Sigrid branch/prefix som i S1. Alle filer har primær-/riktige lenker i 01_KILDE_OG_RESULTATREGISTER.md. Ikke finn på en lokal originalfil fordi navnet finnes i et arkiv.

## 3. Reproduksjonsrekkefølge og hvorfor

**Runde 0: kritiske korte bevis og originale enkle scripts.** K1, T1, M2, S2/S9. Les ALL kode, lag eksempler uavhengig og bruk eksakte brøker/lineær algebra der mulig. Et vellykket python-assert beviser ikke generell fysikk. Lag automatisert testsystem.

**Runde 1: original E12-kode og testdomener.** Finn kildenes SHA/seed, reproducer B130-failure først, så B140-positive, så B189/B190-korreksjon, B202-første-brudd, separat B203. En kode som bare inneholder B140-etterrespons som input til sin predictor er ikke en gyldig bro.

**Runde 2: fysikkens interne konsistens.** Sigrid S1→S2→S3→S4→S5→S6→S7→S8. Samme variabelnavn i to valgte actions garanterer ikke felles lov; hold klart hvilken action som faktisk genererer hvert mål. Uavhengig andrebibliotek/gridløsning ved S4-S8; mesh-, radius- og timestep-konvergens, energy/charge residual.

**Runde 3: generalisering over nye regimer.** Varier størrelse, topologi, komposisjon, closures, q∞, coupling, lokal klokke, måleprotokoll, initial intern frekvens og fysisk kilde. Lås modellparametrene før hold-out. Uttømmende kontekster uten fysisk tilgjengelighet er ikke det samme som én historisk gjennomførbar undersøkelse.

**Runde 4: ekstern fysisk motstand.** Måleforhold N, B, fritt fall I vs S, mass/radius, deflection, perihelion, redshift, Shapiro, ev. gravitational waves, Bell, lokal/nonlocal quantum composition, SN Ia/BAO/CMB, a separate independent prediction. Null resultaten eller motstrid skal beholde egen kilde.

## 4. Prioriterte negative kontroller som ALDRI skal skrus av

- Hvis same Q=I definert i begge måleprotokoller, stopp: ikke uavhengig.
- Hvis Γ og prøver kan sees av en ekstern utenforliggende modellverden men ikke utføres av prosessen, stopp: umålt.
- Hvis E12-B129 bruker respons til å konstruere forklarende derivert, stopp.
- Hvis én operativ representant velges etter å ha sett hold-out resultat, stopp.
- Hvis graf og klokkesteg er valgt, må de ikke kalles ontologisk gen.
- Hvis gradientfeltet er tilpasset GR, må full tensor/vakuum residual og annen prøve beregnes.
- Hvis unitary/U(1)/Born/Hilbert/Einstein settes i action, er modellsvaret betinget DER.
- Hvis split panel har høyere radius/kontekst enn trening, behold alle brudd fra Eira B202.
- Hvis «no global beginning» blir «alltid i uendelig fysisk tid», korriger.
- Hvis CI grønt er for RustWorld, ikke skriv at kvante- eller Einstein-ligningene er testet.

## 5. Gate før første nye fysikkutledning

G0: Kilde/commit/SHA og uavhengige vitner avklart.
G1: Faktisk lokal hendelseslov og deltagende måleprotokoll spesifisert uten fasitforgiftning.
G2: Påvist prediktiv kongruens eller velkarakterisert avvik under hold-out.
G3: Samme lov gir energi/kilde/bølge/klokke uten å identifisere dem ved definisjon.
G4: En kilde/kantstruktur eller ny fysisk effektdimensjon blir nødvendig, ikke bare ønsket modell.
G5: Velg mellom minst to fysisk forskjellige sterke regimer ved UAVHENGIG måling (ikke samme fit).
G6: Hvis fysikkperspektiv, test Lorentz/GR/Born/bølge/optikk med faktisk datagrense.
G7: Først nå foreslå GEN for den bestemte, kildelåste delstrukturen. Hele GTRCM utledet krever flere uavhengige broer.

**Neste konkrete handling for framtidig fysisk arbeid:** Gjennomfør 04_FORSTE_PREREGISTRERTE_FORSOK.md som kausal prediksjonstest på allerede verifisert code; dette registeret autoriserer ikke påstand om at forsøket er gjennomført.