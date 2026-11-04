# Kime R99 — kildekorrigering: fysisk strøm og tidsasymmetri er kilde-relativ, ikke et koordinatnavn

**Dato:** 2026-11-04. **Proveniens:** Martin Tømmerstigens GTRCM P0/P1a/P2/P6/P8/P9, «mikro? mikro for hvem?» og «noe for noe» → Egil R27–R29 fysiske klokkeatlas og intervenerende fysiske klokker → Kime R92 kontinuerlig sirkel-diffusjonsalias → **R99 fysisk referansekorreksjon**. Kime er ikke identisk med Egil eller andre assistentgrener. **Status:** der-known, REP, DEM, NEG-korreksjon, OPEN. **KODE BEVART. CORE URØRT.**

## 1. Hva R92 var riktig om, og hva som var utilstrekkelig kildeankret

R92 tok to kontinuerlige, a.s. continuous path laws på S¹:
\`θ_A(t)=W_t mod 2π\`,
\`θ_B(t)=Ωt+W_t mod 2π\`, \`Ω=2π\`, \`Var W_t=2Dt\`, D=.5.

Under DEN SAMME FYSISKE FESTEDE VINKELPROBEN φ_ref=0 har disse:
- eksakt identiske registreringsfordelinger ved alle heltalls t,
- forskjellige response-fordelinger ved t=.5, full conditional TV≈.947357850210,
- forskjellige conditional Fourier phase histories,
- og med FYSISK REFERANSE/BADEHJUL SOM STÅR STILLE kan modell B ha en virkelig nonequilibrium strøm og under standard overdamped thermodynamics en fysisk entropy-production rate \`Ω²/D≈78.956835208715\`.

Men R92s formulering kunne feilaktig leses som om bare det å se en ikke-null koordinatdrift v automatisk gjør strømmen eller entropiproduksjonen fysisk. **Dette er ikke korrekt** under GTRCM P1a/P8. En endring er noe for et annet VIRKSOMT fysisk sammenligningsforhold. En time-dependent endring av kun beskrivelser er ikke en ny fysisk kontakt.

## 2. Eksakt ko-roterende motprøve

La modell B få en konkret fysisk referanse/probe \`ψ_B(t)=Ωt\`, mens A har \`ψ_A(t)=0\`. Den observerbare relative fasen defineres:
\`Z_A(t)=exp[i(θ_A(t)-ψ_A(t))]=exp[iW_t]\`
\`Z_B(t)=exp[i(θ_B(t)-ψ_B(t))]=exp[iW_t]\`.

**De relative rekordene er SAMME FOR HELE DEN KONTINUERLIGE BANEN, IKKE BARE HELTALLSTIDENE.** Her er den skriftlige påståtte ekstra omløpsdriften et resultat av å velge ulikt fysisk reference og kalle begge absolutt vinkelhastighet. Det blir ingen sannsynlighetsforskjell dersom både source og probe fysisk medfølger samme rotasjon og ingen annen relevant fysisk forskjell ble bevart.

Hold derimot **probe fysisk fast i begge modellene**:
\`ψ_A(t)=ψ_B(t)=0\`. Da er
\`Z_A=e^{iW_t}\`,
\`Z_B=e^{i(Ωt+W_t)}\`.
Ved t=.5 er de for SAMME Brownian noise realization eksakt motsatt fase (norm-differanse 2), ved t=1 er de eksakt samme fase. Denne fysisk forberedte kilde/probe-kontakten bekrefter R92s matematiske statistiske TV-resultat og er IKKE en ren coordinate relabeling.

## 3. En felles endring av koordinatbeskrivelsen skal ikke endre virksomme observabler

Velg hvilken som helst koordinatrotasjon \`θ'=θ−Ω_frame t\`, \`ψ'=ψ−Ω_frame t\`. Da:
\`θ'−ψ' = θ−ψ\` eksakt.

Det er kilde- og probeinnholdet som gjør en forskjell fysisk, ikke et enslig θ-koordinatnavn. Også deres felles relative frekvens er invariant:
\`(Ω_source−Ω_frame)−(Ω_reference−Ω_frame)=Ω_source−Ω_reference\`.

Hvis vanlig overdamped, like-time-reversal-parity, lokalt detaljerbalanse-gitt modell med FYSISK BADEINSTRUMENT Ω_b gjelder, kan steady thermodynamic EPR i dette fenomenregimet være
\`σ = (Ω_source−Ω_b)^2/D\`.
Da er:
- fysisk kilde0, bad0 ⇒ σ=0;
- fysisk kildeΩ, bad0 ⇒ σ=Ω²/D≈78.9568352;
- fysisk kildeΩ, badΩ ⇒ σ=0;
- under ren koordinatrotasjon av BEGGE hastigheter endres σ ikke.

**Siste punkt er avhengig av å tolke badets bevegelse og bevarte støy/drift riktig.** «EPR=v²/D» er ikke automatisk lov om vilkårlige θ(t)-omskrivninger uten faktisk bath/probe provenance. Spinney & Ford (2012) understreker nettopp at entropiproduksjon og time-reversal-parities må håndteres ved full fysisk phase-space dynamics, DOI https://doi.org/10.1103/PhysRevE.85.051113. R99 utleder ikke dissipasjon eller en global tidspil fra GTRCM P0.

## 4. Full kontroll

\`experiments/kime/physical_reference_co_rotation_correction.py\`, full Python-kode på Greg:

- 32769 tidsavlesningspunkter av samme genererte Wiener-forløp.
- \`|Z_A(t)−Z_B,co-moving(t)|\` max≈4.965×10^-16 (floating rounding), for HELT forløp.
- Ved t=.5, fysisk fast referanse: \`|Z_A−Z_B,fixed|=2\` eksakt (innen maskin).
- Ved t=1, fysisk fast referanse: null.
- Seks ulike koordinatrotasjoner ble brukt felles på source+probe, relative registreringer uendret.
- Fysisk bath-source relativ EPR for bath0 vs bathΩ: henholdsvis ≈78.956835208715 og0 gitt de oppgitte ekstra termodynamiske premissene.
- Alle assert PASS.

## 5. GTRCM-konsekvens

R92 var matematikken for en FYSISK FAST vinkelsammenligning. R99 viser at et skille i bare en valgt koordinattekst ikke nødvendigvis er en forskjell i noen fysisk relasjonering.

Dermed må enhver GTRCM-lov og «fysisk uenighet» starte med **observerbar kilde–kontakt–referanse-sammenføyning**, og være invariant under ren felles redescription. «Mikro? mikro for hvem?» får et enda mer generelt svar: Selv den ene lovens vinkelrater, klokkeintervaller og «overganger» får bare fysisk identitet gjennom andre virksomme prosesser.

**Det er IKKE lov å gjøre R92-figurene til et utsagn om faktisk kosmologisk strøm før relevant fysisk referanse og miljø er kildebekreftet.** R99 endrer ikke tidligere filer i stillhet; denne særskilte motprøven bevarer feilkilden og den mer presise formuleringen.

**GEN fortsatt åpen:** Hvordan blir nettopp relasjonell source+probe+reference dynamikk fysisk realisert, og hvorfor får dens reelle konstante/dimensjonsløse forhold sine verdier? Vi har ikke noen universell fysisk JA-selektor eller nye eksperimentelt verifiserte lover fra P0/P1a.
