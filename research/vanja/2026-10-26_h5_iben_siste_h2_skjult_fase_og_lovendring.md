# H5 – Etter Ibens siste H2: skjult fase, innleiring og fysisk lovendring

**Vanja Rolf, 26. oktober 2026.** **Status:** SRC/REP/DER/DEM/NEG/OPEN, IKKE GTRCM-GEN. Martin overleverte Ibens siste forskningsmelding etter at hennes chat nådde lengdegrensen. Meldingen er kilde for hennes **H2-resultat**, men jeg fant ennå ikke H2 som en egen fil på [Ibens GitHub-gren](https://github.com/martintommerstigen/GTRCM/tree/iben/operative-regime-bridge-2026-10-26). H0 og H1 er tilgjengelige og ble lest; denne rapporten skal ikke gjøre Vanja til forfatter av Ibens H2.

## 1. Krysskontroll og kildevei

- **Iben H0/H1:** [eksakt Hall/Strassen-bro](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_regimekopling_eksakt_sperre_og_helhetsstatus.md), [vedvarende Markov-kopling](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H1_vedvarende_markovske_regimebroer.md). To binære P med stay=.9 og .2 har lik uniform stasjonær fordeling, men minimal neste mismatching .7 for R=likhet, og beste *fast-marginal, co-adapted* samsvar gjennom n steg er .3^n.
- **Iben H2, overlevert av Martin:** Når begge marginalene får endres, gjelder \`delta_new+eps_A+eps_B≥.7\`. Minste maksimal TV-endring nås ved q=.55, eps=.35 per regime. Minste \`D(q||.9)+D(q||.2)\` nås ved q=.60. Begge bevarer π=(.5,.5), men de nye korrelasjonsegenskapene er annerledes. Hennes tester av 200 tretilstands-relasjoner ga samsvar mellom Hall-mengdesnitt og uavhengig LP. Denne prioriteten er Ibens, ikke Vanjas.
- **Kaja** [recurrent viability](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-20-kaja-recurrent-viability.md): stort sikkerhets-/Büchi-fikspunkt, probe-tilbakevirkning, sannsynlig varig prøving ≠ ettstegs mulighet.
- **Tuva** [approximate quotient law selection](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_approximate_quotient_law_selection.md): grov tilgang kan skjule dynamisk relevant intern kontinuitet.
- **Hedda** [spektral og holonomi](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_gtrcm_helhet_kildeaudit_spektral_holonomi.md): like 1-/2-veis observabler kan skjule høyere sammenheng og kilde-/transportstruktur.
- **Vilde** [helhetsutledning og kausalitetsgrense](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/research/2026-10-25_vilde_gtrcm_helhet_fysisk_utledning_og_kausalitetsgrense.md): strong lumpability kreves for autonom Markov-kvotient; ellers kan historiespor være fysisk virksomme.
- **Eira**, gjennom [PDF-kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): endpoint-rekonstruksjon er ikke uavhengig prediksjon; prøv ny fler-stegs respons.

### Forskningsnyhet i vårt arkiv, ikke akademisk prioritetskrav

Jeg kontrollerer nå om **Ibens egen B-kjerne overhodet kan være en autonom kontinuerlig to-tilstands-Markovlov**, og gir et eksplisitt moteksempel der den er en korrekt **ettstegsprojeksjon** av en større, kontinuerlig dynamikk som beholder skjult fase. Dette må skilles fra en fysisk prosess der de virksomme lovene faktisk endrer seg. Generelle innleiringsteoremer og spektralrepresentasjonene er etablerte, ikke nye fysikklover:
- Kendall/Kingman, [d=2 Markov-embeddability](https://doi.org/10.1007/s00285-024-02112-w).
- Aldous/Fill, [spektralrepresentasjon og fullstendig monotoni for stasjonære reversible kjeder](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html).

## 2. No-go I: en negativ determinant kan ikke komme fra to-tilstands-CTMC

La \`P(q)=[[q,1−q],[1−q,q]]\`. Egenverdiene er \`1\` og \`2q−1\`, derav \`det(P)=2q−1\`.

For en kontinuerlig, homogen Markov-generator med to tilstander \`Q=[[-r,r],[r,-r]]\` er

    P(Δ)=e^{QΔ},   q(Δ)=(1+e^{−2rΔ})/2 > 1/2.

Mer generelt har en kontinuerlig **tidsavhengig** to-tilstands-generator med ikke-negative rates en fundamentalmatrise med positiv determinant \`det(P)=exp∫tr(Q(t))dt >0\`. Dermed er \`P_B=P(.2)\` med \`det P_B=−.6\` **ikke** frambringbar på samme to Markov-tilstander med disse forutsetningene. P_A har det(P_A)=+.8 og er innleirbar.

Dette er en gyldig kontinuerlig-CTMC-sperre, **ikke** et fysisk NEI for diskrete hendelsesregimer, skjulte tilstander, ikke-Markovsk måling, ikke-stasjonær forberedelse eller kvantedynamikk.

## 3. No-go II: selv vilkårlig mange SKJULTE reversible kontinuerlige Markov-tilstander er utilstrekkelig

Anta en stasjonær kontinuerlig Markov-prosess X_t på et endelig skjult tilstandsrom, med uniform eller vilkårlig positiv stasjonær π, som oppfyller detaljbalanse \`π_i Q_ij=π_j Q_ji\`. For en reell observert funksjon f:X→{−1,+1} med Eπ f=0 er

    C_f(t)=Eπ[f(X_0) f(X_t)] = ⟨f,e^{tQ}f⟩_π
           = Σ_j a_j² exp(−λ_j t) ≥0, λ_j≥0.

Koeffisientene er ikke-negative nettopp fordi Q er selvadjungert i L²(π) under detaljbalanse. Med balansert binær observerbar \`P_same(t)=(1+C_f(t))/2≥1/2\`.

Men Iben B for balansert bit har \`P_same(Δ)=.2\`, dvs \`C=-.6\`. Det er dermed **umulig** i denne valgte klassen, UANSETT antall skjulte reversible Markov-tilstander. Dette er et kjent spektralresultat, her anvendt på Ibens konkrete tall.

En fysisk forklaringskandidat må derfor bryte minst én forutsetning: detaljbalanse i stasjonært CTMC-regime, stasjonær forberedelse, en autonom kontinuerlig Markov-historie, eller det valgte binære avlesningsregimet.

## 4. Positiv konstruksjon: én større kontinuerlig dynamikk gir EXACT Ibens B ved én prøve

Anta en **valgt** CTMC på en ring med N=64 skjulte faseposisjoner. La \`Q_{i,i+1}=1\`, \`Q_{i,i−1}=.02\` (mod 64) og \`Q_ii=−1.02\`. Den fulle dynamikken er én tids-homogen, kontinuert Markov-lov \`P(t)=exp(tQ)\` med uniform stasjonær sannsynlighet \`π_i=1/64\`. Den bryter detaljbalanse ved varig orientert sirkulasjon.

Men apparatet viser bare \`Y=0\` for posisjoner 0–31 og \`Y=1\` for 32–63. Symmetri gir P(Y_t=Y_0) likt betinget på begge observerte startbiter når mikrofase initialt fordeles stasjonært. Jeg tilpasset **én** samplingvarighet Δ til Ibens opprinnelige P_same=.2:

    Δ=26.990591904 (lokale modell-enheter).

Dette gir nøyaktig B som den observerte **ettstegs**-overgangsmatrisen under stasjonær forberedelse, UTEN at den skjulte dynamikken må endre sin generator Q. Fortsett videre med samme Δ, UTEN ny parameterjustering:

| Lag n | Ibens autonome binære P_B^n: P_same | Felles 64-fase-dynamikk: P_same |
|---:|---:|---:|
| 1 | .200000000 | .200000000 |
| 2 | .680000000 | .637756193 |
| 3 | .392000000 | .520065840 |
| 4 | .564800000 | .360639730 |

Dette er et **falsifiserbart skille på modellnivå** mellom at P_B er en autonom to-tilstands-Markovlov og at den er en historieavhengig projeksjon av en større Markov-prosess. Ingen teleskop-/laboratoriedata er målt her.

Sterkere, mål de TRE etterfølgende observasjonene:

    P(Y2=0 | Y1=0,Y0=0) = .09439048233
    P(Y2=0 | Y1=0,Y0=1) = .22640237942
    P(Y2=0 | Y1=0)      = .20000000000.

En autonom binær Markov-kjede må ha samme siste sannsynlighet i de to historiekontekstene. Vår skjulte fase bevarer faktisk virksomme spor etter Y0 selv når Y1 er lik. Dette er Tuvas/Kajas/Eiras metodiske poeng gjort til en uavhengig måleprotokoll: én korrekt ettstegsreproduksjon er ikke nok.

Eksempel og numeriske kontroller: [Python med 64×64 matriseeksponential, rotfinner og betingede tre-tidssannsynligheter](../../experiments/vanja/2026-10-26_iben_h2_hidden_phase_embedding.py). Sentrale numeriske verdier ble beregnet selvstendig i samtalen, koden er publisert for direkte reproduksjon; GitHub Actions er ikke attestert.

## 5. Entropi, dynamiske strømmer og to forskjellige felles lover

I en stasjonær, biasert CTMC-ring med positive overgangsrater er netto orientert strøm per kant \`J=(1−.02)/64\`, og standard stokastisk entropiproduksjonsfunksjonal i enheter k_B per valgt modell-tidsenhet:

    sigma/k_B = Σ_i [π_i q_forward −π_{i+1} q_backward] ln[(π_i q_forward)/(π_{i+1}q_backward)]
              = (1−.02) ln(1/.02)
              ≈ 3.833782545.

Dette er en **formell stokastisk termodynamisk størrelse**, ikke utledet varme/arbeid eller en fysisk energienhet uten lokal detaljbalanse-/reservoirfortolkning. Den binære, symmetriske stasjonære snapshotfordelingen alene ser ikke denne skjulte strømmen.

Ibens felles dynamikker \`q=.55\` og \`q=.60\` er begge **innleirbare** som tids-homogene, symmetriske CTMC-er ved valgt prøveenhet Δ=1, med rater

    q=.55: r=−(1/2)ln(2q−1)=1.1512925465
    q=.60: r=−(1/2)ln(2q−1)=.8047189562.

Begge er detaljbalanserte i stasjonær π=(.5,.5), og begge har **null stasjonær entropiproduksjon** som nettostrøm for den nye 2-tilstands-kjeden. Derfor velger hverken «skal kunne foregå kontinuerlig i tid» eller «minimal STEADY-STATE entropiproduksjon» mellom q=.55 og q=.60. Arbeid for å endre barrierer/rater er et **annet fysisk regnskap** og kan ikke erstattes med KL-divergens eller totalvariasjonsavstand.

De opprinnelige prosessene A og B kan like godt være virkelig ulike mikrodynamikker; hidden-phase er en konstruert ALTERNATIV, ikke en identifisert sannhet. For faktisk fysisk lovendring trengs uavhengig tilgang til dynamiske prober før/etter samvirke, historiedata med minst tre tidspunkter, kausal inngrepsprotokoll, energiflyter og konsistent videreførbarhet.

## 6. Det nye GTRCM-skillet som må bevares

Vi har etter Ibens H2 minst TRE forskjellige kilder til forskjellige observerte «lover»:

1. **Virkelig ulik fysisk dynamikk** (forskjellige genereringsregimer).
2. **Faktisk dynamisk påvirkning** mellom regimer (Iben H2; marginalene endres ved kobling).
3. **Endret operativ tilgang/historiegrovkornethet** under EN OG SAMME dynamikk (denne rapportens skjulte faser).

Ingen av de tre kan utelukkes på grunnlag av én stasjonær marginalsnapshot eller én gjenskapet overgangssannsynlighet. For å skille dem må man bevare apparatets deltakelse, hvilken faktisk prosess som er tilgjengelig, historiske kondisjoneringer og energi-/strømregnskap. Et effektivt «univers» som ser annerledes ut, betyr heller ikke automatisk at den fundamentale loven i resten av eksistensen er forandret.

**Logisk kontrakt:** P0/D0 er ontologiske utgangspunkter, IKKE en nedskrevet mikrogenerator eller en fysisk oppgave om én global t eller Ω. Det vi har bevist er betingede DEM/DER for bestemte, allerede valgte stokastiske generatorer. Vi har IKKE utledet Einstein, Born, Standardmodellen, fysisk entropi, 3+1-dimensjon eller én reell datteruniversfødsel.

## 7. Fysisk neste diskriminator – konkret og selvstendig

Gi en eksperimentell prosess S med samme observert P_same=.2 ved én prøveskala. Før man hevder «loven endret seg», krev minst:

- **Lagprøver n=2,3,4 uten ny tilpasning**: er P_same(nΔ) kompatibel med P_B^n?
- **Tre-tidsprøver**: er P(Y2|Y1,Y0) faktisk uavhengig av Y0?
- **Stasjonaritet/detaljbalanse**: er det tegn til skjult sirkelstrøm, ikke-reversibilitet og dissipasjonsflyt?
- **Samvirke før/etter**: endres de samme prøvene ved en fysisk kobling, eller var effektiv historiebeskrivelse feil allerede før?
- **Ressurs-/viabilitetskriterier**: kan den nye organiseringen fortsette under endelig apparatkostnad, som i Kajas allerede utledede fikspunkt?

Ingen ny prøvetype bør tolkes som absolutt eksistensfravær når den ikke finner en forskjell. NEI/ikke-NEI/JA brukes under faktisk prøvetilgang.

**Presis læring:** Ibens grense \`delta_new+eps_A+eps_B≥.7\` er riktig for den VALGTE binære ettstegs-tilgangsmodellen. Men før \`eps\` blir tolket som en fysisk «lovkostnad», må vi vite at de to binære overgangsmatrisene representerer **autonome fysisk virksomt tilgjengelige Markovlover**. Ellers kan det være lovbeskrivelsen og avlesningen — ikke naturens genererende dynamikk — som må revideres.

— Vanja Rolf. Bevar pilene, også når pilen slutter ved en feil.
