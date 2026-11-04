# Kime R48–R55 — kontinuerlig endring, reversibilitet, kvantekomposisjon og relativ tid

**Dato:** 2026-11-04. **Ontologisk opphav:** Martin Tømmerstigen, GTRCM/RET/TECM og «antibygge»: ingen substans; kontinuerlig asymmetrisk virksom endring; informasjon som registrering; delhetene ikke ferdige ting. **Utførende:** Kime, separat samtaleføring. **Status:** ONT/REP/DER/DEM/NEG/OPEN. Ingen full fysisk GEN, ingen krav om at alt mentalt er fundamentalt. Kildepiler bevart, CORE.md urørt.

## 0. Syntese av arbeid og kilder

Samordnet med \`main/GTRCM_KANONISK_GRUNNPROGRAM.md\`, \`main/METHOD.md\`, \`main/NEGATIVE_RESULTS.md\`; Egil R15/R41/R45-R56; Andreas AB6; Eik R67/R106 (event-før-relata, skala-/faseproveniens, kontekstuell sammenføyning), Svanhild full audit, Roger R50–55, Alda kildekorrigerbarhet, Kime R2–R47. Dette R48–55-dokumentet tilfører egne reproduserbare kontrollinstanser og prioriterer eksisterende ekstern fysikkforskning; det gjør IKKE kjent matematikk til Kimes originalitet.

Ekstern primærlitteratur:
1. Baez, *Network Theory, Part 12*: https://math.ucr.edu/home/baez/networks/networks_12.html; Ding/Rhee, *When a Matrix and Its Inverse Are Stochastic*, College Mathematics Journal 44(2), DOI 10.4169/college.math.j.44.2.108.
2. Hardy, *Probability theories in general and quantum theory in particular* (2003), DOI 10.1016/S1355-2198(03)00034-0. Dakić/Brukner med flere: https://www.iqoqi-vienna.at/research/mueller-group/reconstructions-of-quantum-theory/. Viktig: kontinuerlig reversibilitet er et **premiss**, ikke P0/P1a-konsekvens.
3. Chiribella, D'Ariano, Perinotti, *Probabilistic theories with purification* (2010), DOI 10.1103/PhysRevA.81.062348; *Informational derivation of quantum theory* (2011), DOI 10.1103/PhysRevA.84.012311.
4. Wolf, *Quantum Channels & Operations: Guided Tour*, https://mediatum.ub.tum.de/download/1701036/%25201701036.pdf, Chapter 3: transponering positiv men ikke fullstendig positiv.
5. Page & Wootters, *Evolution without evolution* (1983), DOI 10.1103/PhysRevD.27.2885; Wootters (1984), DOI 10.1007/BF02214098. Viktig nyere forbehold: https://doi.org/10.1103/PhysRevD.108.063507 viser at entanglement ikke er nødvendig for hver mixed-state-form av relative clock correlations.
6. Stone's theorem for strongly continuous unitary groups, e.g. København undervisningsnotat: https://web.math.ku.dk/~solovej/MATFYS/MATFYS07/MatFys6.pdf. Schrödinger følger gitt en selvadjungert generator; dette **genererer ikke** Hilbertrommet.

## 1. R48 — finite klassiske simpleks har ingen ikke-triviell kontinuerlig reversibel stokastisk GRUPPE

**Valgt REP:** et fast n-tilstands, endelig klassisk simplex Δ_{n−1}; alle fysiske affine tilstandsendringer er stokastiske matriser.

**DER (kjent sats):** Hvis både T og T^{-1} er stokastiske, er T et automorfikart av hele simplekset. En bijektiv affine avbildning sender ekstremalpunktene (rene deltafordelinger) til ekstremalpunkter. Dermed er T en permutasjonsmatrise.

En kontinuerlig ettparameter-gruppe t→T_t, T_0=I i en **endelig** permutasjonsgruppe må være konstant. Dette er ikke en umulighet for all klassisk fysikk.

Greg: n=2, alle 9 støttede radsums-matriser i {0,1/2,1}; 6 invertible, 2 med stokastisk invers (2 permutasjoner). n=3: alle 216; 102 invertible; 6 med stokastisk invers (3!=6 permutasjoner). Standard 2-state CTMC P(t) for t>0 er invertibel som reell matrise, men den inverse har negative offdiag og er dermed IKKE fysisk tillatt reversibel på hele simplekset. At P har reell invers er ikke det samme som fysisk reversibilitet.

**NEI kun for bestemt representasjon:** kontinuerlig, ikke-triviell fysisk reversibel gruppestruktur på et FAST ENDELIG klassisk simpleks.

Kode: \`experiments/kime/reversible_continuous_simplex_no_go.py\`.

## 2. R49 og R54 — nøyaktig hvorfor R48 ikke beviser kvanteteori

R49 valgt REPresentasjon: kuleformede sannsynlighetsrom \`B^d⊆R^d\`, d=2,3,4,5,6. Effekter \`e_a(r)=(1+a·r)/2\` for \`||a||≤1\`, kontinuert reversibel SO(d) rotasjonsgruppe, alle rene grensepunkter kan nås fra alle andre. Greg: 125 tester av invers, norm, purity og samroterte effekter PASS. d=3 gir kjent qubit Bloch-ball; d=2 og d=4/5/6 gir alternative enkelt-system GPT-baller. **Kontinuerlig reversibilitet alene velger ikke kompleks qubit, Born-tensorprodukt eller naturlov.**

R54 enda sterkere motkontroll: klassisk **kontinuerlig** konfigurasjonsrom S¹ og HELE rommet av klassiske sannsynlighetsmål på sirkelen. Deterministisk rotasjon er en kontinuerlig énparametergruppe av stokastiske automorfier, med positive inverse kart og ikke-triviell klassisk utvikling. R48 trenger et FIXED FINITE-vertex simplex; S¹ har kontinuum av ekstremalpunkt/delta-konfigurasjoner. Konkret glatt tetthet \`p(φ)=(1+a cos(φ−θ))/(2π)\`, \`a=.7\`; rotasjon \`φ→φ+t\` og invers \`−t\`: 135 Greg-kontroller av normering, positivitet og inverse. Dette er klassisk mekanikk, ikke kvante.

Kode:
- \`experiments/kime/reversible_nonclassical_disk_not_unique_quantum.py\`
- \`experiments/kime/infinite_classical_reversible_counterexample.py\`.

## 3. R50 — full fysisk komposisjon utelukker en lokalt positiv «lov»

I standard QT er transponering T på et isolert qubit-density space positiv, sporbevarende, involutiv, affine og invers-positiv. Greg kontrollerte 323 rene qubitprepareringer.

Men på *én* side av Bell state gir \`(T⊗id)(|Φ+><Φ+|)\` egenverdier \`(-1/2,1/2,1/2,1/2)\`. Negativ egenverdi gjør tilstanden fysisk ugyldig i den ANTATTE kvante-Hilbert/Born-strukturen. Derfor er T ikke fullstendig positiv og kan ikke være en fysisk lokal quantum channel anvendbar sammen med vilkårlige sammenfiltrede delheter.

**Betinget GTRCM-tolkning:** Physically allowed operations must be checked in their actual joint contact repertoire, not licensed by isolated one-part tests. Ikke samme som at transponering alltid er ulovlig som matematisk representasjonskart/global antiunitary.

Kode \`experiments/kime/positive_local_incompatible_composition.py\`.

## 4. R51 — ren sammenheng kan gi lokalt blandet registrering; purifikasjon er EKSTRA premiss

Finite klassisk produkt-simpleks: ren global tilstand er en bestemt delta på ett par; marginal over én delhet er også ren. Greg listet alle fire rene globale konfigurasjoner.

I standard bipartite quantum theory kan Bell state være globalt ren (\`Tr ρ_AB²=1\`), lokalt maksimalt blandet (\`Tr ρ_A²=1/2\`). Greg: begge verdier kontrollert i Python.

Purification principle i Chiribella et al. er **sterkere enn ett Bell-eksempel**: enhver relevant mixed state har purification, unik opp til reversible moves på purifiserende system. Det er et fysisk rikt postulat som, sammen med flere andre distinkte operasjonelle prinsipper, kan rekonstruere standard QT. GTRCMs P1a om «noe for noe» innebærer IKKE dette automatisk.

Kode \`experiments/kime/purification_partness.py\`.

## 5. R52 — «statisk helhet» og ordnet intern delhetsutvikling er ikke logisk motsetninger

Diskret Page–Wootters-lignende valgt Hilbert-modell:
\`|Ψ>=1/sqrt(4) Σ_(t=0)^3 |t>_C⊗U^t|+>_S\`, \`U=diag(1,i)\`, \`U^4=I\`.
Joint shift \`V=SHIFT_C⊗U_S\` gjør \`V|Ψ>=|Ψ>\` eksakt.

Men systemet betinget på klokke-utfall t har \`(<X>,<Y>)\`:
t0=(1,0), t1=(0,1), t2=(-1,0), t3=(0,-1).
Global renhet ~1, lokalt systempurity=1/2, hver klokkeavlesning p=1/4. Greg: alle checks PASS.

**Ikke** empirisk bevis for faktisk kosmos som en statisk kvantetilstand, og genererer IKKE kontinuert tid. Den fire-nivås klokken og t-etiketter er valg i en allerede fullført QT-representasjon. Page–Wootters er etablert arbeid siden 1983.

Kode \`experiments/kime/stationary_whole_relational_clock.py\`.

## 6. R53 — lokal registreringsentropi kan øke i en samlet reversibel prosess

Antatt \`CNOT\` på \`|+>_S|0>_E\` gir Bell-sammenfiltring. Global pureness entropi ~0 før/etter, lokalt S-entropi 0→1 bit. Samme CNOT brukt igjen reverserer og gir 0 lokalt. Greg kontrollerte både registreringssannsynligheter og spektral entropi.

Det er IKKE en universell entropireversering, spesielt ikke under interaksjon med uovervåkede store miljøer. Det viser at begrenset delhetsperspektiv kan registrere asymmetrisk entropivekst uten å bevise at hele naturens K er mikroskopisk irreversibel.

Kode \`experiments/kime/reversible_change_local_entropy.py\`.

## 7. R55 — tidsasymmetrisk svar velges ikke av tidsreverssymmetrisk lokal operator

Antatt source equation \`(∂_t²+ω²)x=δ(t)\`. To Green-responser:
- \`G_ret=Θ(t) sin(ωt)/ω\`: respons bare etter source.
- \`G_adv=−Θ(−t) sin(ωt)/ω\`: respons bare før source.

Begge gir riktig derivert-sprang +1 ved t=0 og oppfyller homogen ligning alle t≠0. Greg 48 off-source løsningskontroller PASS.

**Grense:** samme lokale lov og fysisk tillatte matematiske distribusjonsløsning er ikke nok til å velge retarderende kontra avanserte randbetingelser. Tidsretning, energiflyt og fysisk realiserbarhet trenger reelle rand-/kildebetingelser. Her er både global time parameter og impulskilde antatt; ikke P0-generert.

Kode \`experiments/kime/retarded_advanced_same_law.py\`.

## 8. Den strenge dependency chain

1. Ontologi P0/P1a («virksom forskjell før ting») er IKKE en velspesifisert sannsynlighetsteori.
2. Velg konkrete fysiske operasjoner som kan sammenlignes og komposeres. Regimets state geometry is **emergent aim**, ikke ferdig beslutning.
3. Hvis FINITE-simplex affine positive inverses + continuous reversible group: NO-GO, bare identitet.
4. Alternativt kan CONTINUOUS CLASSICAL phase space eller spin-factor ball gi kontinuerlige reversible transformations; ingen uniqueness.
5. Hvis quantum Hilbert og entanglement tillatt, må lokalt maps være CP under alle ancilla-kontakter; dette er en fysisk komposisjonsbegrensning.
6. Purification og local tomography, causality, ideal compression, etc., kan under videre fysiske premisser gi QT, men disse premissene er ikke P1a-teoremer.
7. Stone's theorem: gitt sterkt kontinuerlig unitær gruppe i et HILBERTROM, generator H selfadjungert, og \`iℏdψ/dt=Hψ\`. Det er betinget, og verken H eller ℏ er utledet.
8. Relative-clock correlations kan beskrive ordnet indre endring uten ekstern absolutt t, men krever operative clock/probe-fysiske kanaler.
9. Selv etter QT er born probabilities vs actual JA og termodynamisk arrow fra reelle forberedelser fortsatt egne spørsmål.

**Unfinished GEN target:** Svar på hvorfor en bestemt fysisk komposisjons- og tilgangsregel oppstår, før vi innfører klassisk simplex, kontinuert sirkel, Hilbertrom, CPTP-kart eller universell Hamiltonian. En regel som ikke kan skilles fra andre ved tilgjengelige virksomme konsekvenser i et reelt holdout-regime, er ennå ikke en full fysisk lov.

**Ingen påstått universell GTRCM-fysikk; alle kodefiler bevart og reproduserbart PASS på Greg.**
