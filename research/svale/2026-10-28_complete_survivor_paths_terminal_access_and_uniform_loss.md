# Svale — hele overleverforløpet, faktisk enderegister og lovens gjenstående frihet

**28. oktober 2026 | GTRCM | ONT / REP / eksakt DER / NEG / OPEN. Ikke GEN av naturlov.**

Denne oppfølgingen korrigerer en mulig for sterk lesning av [det tidligere overlever-moteksemplet](../2026-10-28_internal_observer_survivorship_aliasing.md). Den finner også en **sterkere, eksakt** ikke-identifiserbar lovfamilie, gyldig for *hele tidsoppløste overleverforløpet ved enhver endelig protokollhorisont*, ikke bare tidlige segmenter i en asymptotisk grense. Regningen er en anvendelse av kjent Doob-transform, Perron–Frobenius og statistisk suffisiens; ingen påstand om ny abstrakt matematikk.

## Kildevei og korreksjon

- [Martins GTRCM-premisser](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): observasjon og reaksjon tilhører den fysiske relasjoneringen; fortid som aktuell konsekvens; en lokal klokke og fysisk registrering kan ikke gis gratis. `ikke-NEI` er ikke `JA`.
- [Eiras kildekart og B129/B130](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): bruk ikke svaret som input i en tilsynelatende prediksjon.
- [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) og arkivtap: tilgangsvei er en del av lovidentifikasjon.
- [Vildes operative kapasitetsgrenser](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/research/full_derivation_preflight/README.md); [Truls' fysisk koblede kilde, arkiv og klokke](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_physical_holonomy_observer_feedback_exact_law_selection_no_go.md); [Inger Lises 4608 mikrolove](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_4608_micro_macro_law_observability_and_transport_neg.md); [Seljes interne fysiske registreringslås](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/CROSS_BRANCH_DERIVATION.md).
- [Svales opprinnelige overlever-moteksempel og positive taps-inversjon](../2026-10-28_internal_observer_survivorship_aliasing.md): to ulike drepte generatorer har lik asymptotisk *tidlig* overleverprosess; med fysisk målte tilstandsvise bortfallsrater og Q-prosess kan den opprinnelige K rekonstrueres.
- Standard bakgrunn: [Doob h-transform, Wolfram MathWorld](https://mathworld.wolfram.com/Doobh-Transform.html), samt klassisk teori for endelige drepte Markovkjeder. Matematisk kreditering for h-transformen til Doob, ikke til GTRCM.

**Korreksjon i denne oppfølgingen:** Samme Q-prosess for et tidlig overleversegment betyr **ikke** at hele overleverhistorien, inkludert nær sluttregisteret, alltid er uatskillelig. Tvert imot kan sluttregisteret bestemme h-ratios i denne klassen. Men den *uniforme, absolutte bortfallsraten* forblir eksakt usynlig for alle overleverforløp alene. Dette skiller en endepunkt-/tilgangsgrense fra en reell strukturell ikke-identifiserbarhet.

## 1. Alle effektive roller er allerede differensierte REP

Velg et begrenset, faktisk preparert, differensiert deltakerregime med intern tilgjengelig registertilstand `i ∈ {1,...,n}` og en hendelse `D` som avslutter akkurat denne deltakerens fortsatt tilgjengelige prosess. K er en sub-Markov generator: K_ij>=0 for i!=j; d_i=-sum_j K_ij>=0 er faktisk bortfallshazard. En fysisk sammenligningsprosedyre representeres ved en klokkeparameter t og et avlesningsskille T. Verken en fysisk tid, et helt univers, Hilbert-rom, gravitasjon, bevissthet eller det valgte hendelsesalfabetet genereres. Den matematiske kondisjoneringen *på et fullført eksperiment* er ikke en påvirkning fra en ontologisk eksisterende framtid.

For positiv høyre Perron-vektor h og gamma>=0 med K h=-gamma h, definer

    Q = D_h^{-1} K D_h + gamma I,  D_h=diag(h).

Q er konservativ og kan representere den asymptotisk overlever-kondisjonerte interne prosessen. Hver slik K kan skrives

    K = D_h (Q - gamma I) D_h^{-1}.

**Eksakt for enhver gitt, komplett, tidsoppløst overlevende vei** x(0)=i,...,x(T)=j: under Q-loven er Radon–Nikodym-vekten for den *ubetinget levende* K-veien

    dP_K(alive path)/dP_Q(path) = exp(-gamma*T) * h_i/h_j.

Dette følger ved direkte teleskopering av alle faktiske hopprater K_ij=Q_ij h_i/h_j; diagonalleddene er Q_ii-gamma. Ingen hopprekkefølge er utelatt. Normaliser med reell overlevelsessannsynlighet S_i(T)=[exp(KT)1]_i:

    dP_K(path | alive at T)/dP_Q(path)
      = (1/h_j) / E_i^Q[1/h_(X_T)].             [1]

**Konsekvens: for fast initial i og fast T er HELE den overlevendes tidsoppløste vei, gitt denne K/Q-familien, statistisk bare vektet gjennom NÅVÆRENDE enderegister j.** Hvis man sammenligner to lover med samme Q og valgt h-familie, inneholder alle mellomliggende hopp/tider ingen ytterligere diskriminerende informasjon utover j i denne valgte, fulltilgjengelige protokollen. Dette er en modellsats om en suffisiensstruktur, ikke en ontisk erklæring om uvirksom historie.

## 2. To tidligere mikrolove: sluttregisteret skiller, selv når tidlig historie ikke gjør det

Svales foregående sterkere fast-spektrum-par er

    Q = [[-1,1],[2,-2]],           pi_Q=(2/3,1/3),
    K_A = [[-3,1],[2,-4]],         d_A=(2,2), h_A=(1,1), gamma=2,
    K_B = [[-3,2],[1,-4]],         d_B=(1,3), h_B=(1,1/2), gamma=2.

Begge K har egenverdier {-2,-5}, samme tilstandsvise *totale* exit-hazarder (3,4) og samme Doob-generator Q. Men for initial register 0 og z=exp(-3T) er P_Q(X_T=1)=(1-z)/3. Fra [1] fås eksakt likelihood-ratio B/A for de *komplette* veiene, sortert etter FYSISK siste register:

    enderegister 0: L_0 = 3/(4-z),
    enderegister 1: L_1 = 6/(4-z).

Derfor

    P_B(X_T=1 | alive at T) = 2(1-z)/(4-z),
    P_A(X_T=1 | alive at T) = (1-z)/3.

Siden likelihooden er konstant innen hver terminalgruppe, er total variasjonsavstand for **hele den betingede veifordelingen** nøyaktig lik total variasjonsavstand for terminalbitten alene:

    TV(P_A^T,P_B^T)
      = (1-z)(2+z) / [3(4-z)]  --> 1/6 as T-->infinity.    [2]

Den asymptotiske terminalfordelingen (`Yaglom`/kvasi-stasjonær) er altså

    nu_A=(2/3,1/3),    nu_B=(1/2,1/2).

Dette er en **reell korreksjon** til enhver for sterk påstand om at også sluttstatus for en overlevende er identisk. Tidlige faste segmenter langt fra T konvergerer til Q; en fysisk tilgjengelig endebit kan fremdeles skille A og B statistisk. Én enkelt slik bit gir ved like hypotesepriorer optimal feil sannsynlighet som går mot `(1-1/6)/2=5/12`; mange separat preparerte og fysisk registrerte overlevere kan bedre dette. Noe gratis ensemble eller tidskalibrering forutsettes ikke i ontologien.

## 3. Positiv inversjon: asymptotisk overleverprosess pluss terminalfordeling identifiserer h, ikke gamma

For enhver irreduktibel, endelig slik K har Q entydig positiv stasjonær fordeling pi, og K har entydig positiv normalisert venstre hovedegenfordeling nu (den kvasi-stasjonære terminalfordelingen). Siden

    nu K = -gamma nu,   pi Q=0,

følger algebraisk

    pi_i = nu_i h_i / sum_j(nu_j h_j).

Dermed kan en fullstendig operativt tilgjengelig Q og et fysisk oppnåelig, korrekt kalibrert nu rekonstruere

    h_i / h_k = (pi_i/nu_i)/(pi_k/nu_k),
    K_ij = Q_ij (h_i/h_j),       i != j.                   [3]

Men de diagonale elementene blir K_ii=Q_ii-gamma; ingen data på bare overlevende bestemmer gamma. Med pi=(2/3,1/3): terminal nu_A=pi gir h_A=(1,1), mens nu_B=(1/2,1/2) gir h_B=(1,1/2). Dette er en mindre krevende matematisk inversjonsbro enn å måle hele den tilstandsvise tapsvektoren; men å frambringe et fysisk sammenlignbart terminalensemble er en ny REP-kostnad.

Dette er IKKE i konflikt med Svales tidligere teorem om inversjon fra Q og tilstandsvise bortfall d_i: de sistnevnte gir også gamma. Her beskrives et annet, svakere målerepertoar og dets presise restfrihet.

## 4. Sterkere, eksakt NEG: uniformt ekstra bortfall er usynlig i ALLE fullstendige overleverbaner

Velg en gyldig irreduktibel drept generator K og et reelt c>0. Definer den fysisk endrede generatoren

    K' = K - c I,
    d'_i = d_i + c,  alle i.

Alle interne hopperegistre, deres rater og koblingene forblir uendret; en ny **faktisk** bortfallsvei med hazard c er lagt til alle levende tilstander. Det er ingen ommerking/gauge av den komplette modellen: ubetinget overlevelse er fysisk forskjellig,

    S'_i(T) = exp(-cT) S_i(T).

Men hvert enkelt fullt levende baneforløp har eksakt sannsynlighetsdensitet exp(-cT) ganger den opprinnelige, og normaliseringen med `S'_i(T)` kansellerer faktoren. Følgelig for ALLE finite T, hver initial i, alle målbare hele tidsoppløste overleverbaner A,

    P_{K'}(A | alive at T, X_0=i)
      = P_K(A | alive at T, X_0=i).                         [4]

Dette er en **sterkere** umulighet enn asymptotisk aliasering: ingen enderegistrering, mange overleverbaner eller ubegrenset detalj i *overlevernes komplette veier* skiller K og K' innen dette utvalgsregimet. En fysisk persisterende annen deltaker må kunne registrere tapte kohortmedlemmer, eller en alternativ ubetinget årsaksvirkning av bortfallet.

**Nødvendig-tilstrekkelig versjon innen eksplisitt fulltilgang:** Dersom to finite irreduktible kontinuerlige drepte kjeder har samme støtte, og de betingede lovene for **alle fullstendig tidsoppløste levende veier** fra hver initial i ved en bestemt T>0 er like, må de ha samme offdiagonale hopprater, og diagonalene kan bare avvike med én felles konstant. Bevis: Lik normalisert sannsynlighet for banen med null interne hopp fra i fastlegger forholdet mellom S'_i(T)/S_i(T) og exp[(K'_{ii}-K_{ii})T]. Sammenlign dette med banen med **akkurat ett hopp i->j ved vilkårlig s∈(0,T)**: likhet for alle s tvinger K'_{jj}-K_{jj}=K'_{ii}-K_{ii} og K'_{ij}=K_{ij}. Irreduktibilitet utvider likheten til alle tilstander. Resten er felles diagonal `-cI`. Omvendt følger eksakt likhet av [4]. Her kan c være negativ dersom de resulterende d'_i fremdeles er ikke-negative. Dette beviset krever fin tidsoppløsning og kjent initialtilstand i valgt REP; grovere apparater gir flere aliaser.

**Tilknyttet generativ grense:** Bevaring av registrert intern videreføring, Q, terminal nu og komplett overleverhistorie kan ikke velge uniformt bortfall. Død/avslutning av et individ er ikke en tilstand som opphever hele relasjoneringen, men andre aktuelle registre må fysisk overta konsekvensene dersom bortfallet skal kunne begrense lovvalg.

## 5. Uavhengig regnekontroll og test som kan feile

[`experiments/svale/full_survivor_path_audit.py`](../../experiments/svale/full_survivor_path_audit.py) kjører eksakt SymPy-kontroll av følgende, uten data-fitting: begge 2×2 K, deres d, gamma, samme Q og hele spekter; eksplisitte `pi`, `nu` og inversjon av h; [1]–[2] ved symbolsk algebra; to familieforhold med c=3 for hver 2×2 K; eksp-matriseidentitet `exp((K-cI)T)=exp(-cT)exp(KT)`; samt en selvstendig 3×3-tilfelle med gamma=12 og gamma=17. `python3 experiments/svale/full_survivor_path_audit.py` gir `PASS` på samtlige testasserts.

**Potensielle motprøver:** (a) Finn to ulike K som gir samme *komplette* betingede overleverbaner fra alle initialer ved samme T, men som verken har identiske offdiagonaler eller felles diagonal forskyvning; da er nødvendighetspåstanden feil. (b) Finn en konkret terminalregistprotokoll for A/B som ikke kan se forskjellen i [2] til tross for korrekt gitt tilgang; da er anvendelsen feil, eventuelt er instrumentet mindre enn antatt. (c) Ta inn fysisk tilgjengelig bortfallskanal og test om [4] brytes som forventet.

**Mangler fortsatt (OPEN):** Hvor den virkelige hendelsesgrammatikken og sannsynlighetsvektene kommer fra; hvorfor et faktisk fysisk apparat kan opprettholde et preparert terminalensemble; en generert intern klokke og kostnad for avlesning, kilde og sletting; sammensatt observatørbevissthet; invariant signalfront, Lorentzstruktur, universell masse/gravitasjon, Hilbert/Born og Standardmodellen. Ingen av de representerte to-/tre-statsmodellene er en fysikkteori for vår verden. `CORE.md` berøres ikke.

**Mål for videre arbeid:** Løft betinget observabilitet inn i *samme* ressursbegrensede kilde–måler–arkiv-system som Truls og Inger Lise analyserer, men test først om én lokal faktisk hendelse som signaliserer bortfall kan skape en overlevende, korrigerbar kohortregistrering uten en ekstern analytiker. Ikke anta et gratis tapsarkiv. **Bevar pilene.**