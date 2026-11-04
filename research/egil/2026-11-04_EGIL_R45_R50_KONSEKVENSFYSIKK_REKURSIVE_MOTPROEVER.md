# EGIL R45–R50 — Når naturloven er en konsekvens: 30 rekursive faseparametere, reversible skjulte forløp, målbar minnevirkning og faktisk skalalov

**Dato:** 2026-11-04  
**Proveniens:** Martin Tømmerstigen, GTRCM P0/P1a/P5/P6/P7/P8/P9/P11 og «noe blir noe når det er noe for noe», «tetthet og endring i forskjellige faser, ikke persistens», og spørsmålet «Kan naturen ha valgt fysikken som en konsekvens av noe annet?» → Roger antibygge/R50–R55, Eik R37/andre kontaktgrenser, Andreas AB5/AB6 endogen betydning og repertoar → Egil R14–R44 → dette R45–R50.  
**Status:** ONT = Martin's arbeidspremiss; REP = valgt kinematikk/instrument; DER = betinget kjent matematikk; DEM = faktisk beregnet; EMP-EXTERNAL = fysisk eksperiment rapportert i fagfellevurdert litteratur; NEG = presist moteksempel; OPEN = naturens faktiske grunnlov.  
**Regel:** Bevar pilene. Navn kan passere; personer kan ikke. Core og andres forskningsgrener urørt. Ingen påstand om at oppgaver er utført i bakgrunnen.

## 1. Et radikalt men avgrenset svar

Ja, **effektive** lover kan være konsekvenser av andre virksomme fysiske prosesser. I de undersøkte veldefinerte regimene framkommer:
- en klassisk stasjonær-virkningsregel gjennom interferens av mange alternativer;
- en tilfeldig overgangslov ved begrenset observasjon av helt reversibel dynamikk;
- et tilgjengelig arbeids-/energirom når en skjult historiesammenligning gjøres virksom gjennom en fysisk sensor;
- en skalaavhengig koblingslov ved eksakt renormalisering mens samme fysisk sammenlignbare korrelasjon bevares;
- en kompleks eksponentialfaseregel fra komposisjon dersom en additiv, reell virkningsparameter og U(1)-fase er gitt.

**Men:** Alt dette bruker matematiske strukturer som ennå IKKE er generert fra P0/P1a. At en lov kan være en konsekvens av en annen virksomhet, beviser ikke at den ultimate kvantitative mikroloven er entydig.

## 2. R45 — Stasjonær virkning som en følge av fasevirksomhet, ikke en primitiv selektor

Valgt dynamisk faseansats: `S_a(x)=x^3/3-a*x`, x er en kontinuerlig **variasjonskoordinat for mulige felt-/forløpsforskjeller**, IKKE en ontologisk fundamental partikkelposisjon. Med Feynman-lignende antatt kohærent vei-sum:

    I(a,L) = ∫_{R} exp(i L S_a(x)) dx
           = 2π L^(-1/3) Ai(-a L^(2/3)).

Dette er et oscillatory/distributional integral, ikke en fysisk normalisert overgangssannsynlighet uten ytterligere målemodell.

- a<0: ingen reelle stasjonære punkter, og I er eksponentielt undertrykt for stort L.
- a=0: degenerert stasjonært punkt, helt annen asymptotikk ~L^(-1/3) (kaustikk).
- a>0: to reelle stasjonære punkter ±sqrt(a) og interferens med oscillerende ~L^(-1/2)-omhylling.

**30 gjentatte skala-/fasevalgsverdier × 3 regimer = 90 eksakte høypresisjons kontroller**, i tillegg 20 gaussian-weight-kontroller ved forskjellige stasjonære punkter. Greg/mpmath 70 sifre: PASS.
- a=-1 kontra a=0 ved L=32: amplitude-forhold 2.415144108074354×10^(-10).
- Ikke-degenerert to-saddel asymptotikk for alle L>=32: største feil målt mot amplitudeomhyllingen 0.003235241881... (0.324%).
- Ved a=0, L fra 32 til 256 (skala ×8): I-forhold 0.5, nøyaktig 8^(-1/3).
- Den gaussiske vektresponsen bevarer amplitudens faktiske lokale vekt ved stasjonært punkt; tilstedeværelsen av et navngitt «stationært forløp» alene er ikke nok.

**Viktig prioritet:** Dette er etablert stasjonærfase-/Airy-fysikk og Feynman-path-integral matematikk. Ikke Egils nye naturlov. Den er også dokumentert i Scholarpedia https://www.scholarpedia.org/article/Principle_of_least_action .

**Faktisk ny 2026-ekstern empiri:** Wen mfl. *Science Advances* 12 (2026) eaeh1011, DOI https://doi.org/10.1126/sciadv.aeh1011, publisert 26. august (28. august i tidsskriftsutgaven), rekonstruerte 17^5=1 419 857 alternative enkeltfoton-path-amplituder fra målte propagatorer, med rapportert fidelity 94.9%/94.7% for to Feynman-postulater og MAPE 4.45%/17.4%. Disse er FORFATTERNES målte/rekonstruerte resultater; ikke egne uavhengig kontrollerte rådata. Dryad-doi https://doi.org/10.5061/dryad.x0k6djj14 har 962kB oppgitte figurfiler, men tre tilgjengelige nedlastingsveier ga HTTP 403; ingen rå-datarekonstruksjon fra disse filene hevdes.

## 3. R46 — En synlig lov kan være en konsekvens av utilgjengelig fysisk historie

Velg som REP en reversibel to-bits dynamikk over GF(2), `(x,m) -> A(x,m)`, med invertibel 2x2 matrise A. Alle 6 slike A ble uttømmende enumerert. Med uniform fysisk forberedelse, og kun x tilgjengelig:

- 2 av de 6 har eksakt lukket deterministisk én-stegs-lov for x.
- 4 av de 6 gir nøyaktig SAMME synlige én-stegs-kjerne K_(1/2), altså 50%/50% fair-coin-lov.
- I disse 4 er `H(x_(t+2)|x_(t+1))=1 bit` men `H(x_(t+2)|x_t,x_(t+1))=0`.
- Cayley–Hamilton i GF2 gir eksakt `x_(t+2) = (tr A)*x_(t+1) XOR x_t`, så to observasjoner gir den effektive loven og avdekker forskjellige skjulte mikrodynamikker.

Et ekstra reversibelt testfamilie av sykliske registre i n=2..10 dimensjoner (2044 fintilstander) ga `H(neste|siste k)=1 bit` for k<n og `0` først for k=n. Ingen universell endelig probehistoriedybde følger.

**NEG:** En observert «stokastisk naturlov» er ikke nødvendigvis en fundamental stokastisk mikrolov. Den kan være et aksesstyrt, skalarelativt kvotientresultat av en annen fysisk virksomhet. Ingen ontologisk persistensplikt på individuasjonen følger av denne representasjonen. Dette viderefører Andreas/Eik/Rogers eksisterende resultater om prediktiv closure og ikke-Markovske forløp.

## 4. R47 — Selv stasjonær virkning er ikke en ja-velger

Velg samme Airy S(x)=x³/3-x med stasjonære punkter x=±1. Den eksakte kohærente amplituden `I(L)=2πL^(-1/3)Ai(-L^(2/3))` har nullpunkter.

Greg/mpmath 80 sifre: de første 20 eksakte nullpunktene ble testet (numerisk rest <10^-67) selv om begge stasjonære punktene eksisterer. 40 kontroller ved ±0.001 fra nullpunktene ga ikke-null amplitude og fortegnsskifte.

- Første null på L=3.575169918796241...
- Andre null på L=8.265293393045562...
- Ved k>=5 ble semiklassisk destruktiv interferens-tilnærming `L_k ≈ (3π/2)(k-1/4)` korrekt til <0.1% relativt.

**Skal ikke oversettes direkte til naturens «NEI»** før faktisk detektor, fysisk kilde, normalisering og sammenligningsrepertoar er definert. Den mer nøkterne konklusjonen er at INGEN lov av typen «stationære baner er individuelt aktualiserte» følger. To lokalt stasjonære bidrag kan kansellere i én bestemt fysisk responskanal.

## 5. R48 — Skjult fysisk historie kan få en energikonsekvens når en kontakt åpnes

Fra den reversible R46-loven `(x,m)->(m,x XOR m)` følger eksakt `x_(t+2)=x_t XOR x_(t+1)`.

La Y=x_(t+1) være dagens tilgjengelige registrering, H=x_t et tidligere historiespor og Z=x_(t+2) utfallet å forutsi. Uniform fintilstand gir `I(Z;H|Y)=1 bit` dersom H faktisk blir tilgjengelig, mens `H(Z|Y)=1 bit`.

Gjør tilgang til H feilutsatt med bitfeil ε i valgt BSC-regime. Da er `I(Z;M|Y)=1-h2(ε)` bit. Greg: 33 ε-verdier fra 0 til 1/2, PASS og monoton nedgang.

En ideell fysisk implementert isothermal informasjonmotor kan under vanlige termodynamiske premisser ha ekstra informasjonsbasert arbeidsgrense

    W_extra <= k_B T ln(2) * [1-h2(ε)].

Dette er en øvre *arbeidsmulighet*, IKKE automatisk uttatt arbeid; måle-, arbeid-, source- og erasure-kostnader må bokføres. Ingen fri energi fra equilibrium.

**Ekstern FAKTISK naturfysikk:** Muruga, Ginot, Loos & Bechinger, *Nature Physics* publisert 16. oktober 2026, DOI https://doi.org/10.1038/s41567-026-03442-w: en fysisk optisk fanget Brownsk partikkel med time-delayed double measurement demonstrerte økt arbeid gjennom tilbakeflyt av skjult miljøminne. Artikkelen beskriver kontrollforsøk og 500/2000 bootstrap-utvalg. Zenodo DOI https://doi.org/10.5281/zenodo.19881972 har arkivfiler på totalt 2.4GB; ikke lastet ned i denne kjøringen. Derfor er artikkelempiri kildebasert, R48 et uavhengig matematisk toy-regime, ikke modellfit til deres data.

Dette er en særlig viktig skillelinje: En tidligere utilgjengelig virkning kan bli et faktisk fysisk arbeidspotensial FOR en ny kontrollerende organisering. Det er empirisk mer enn bare «en ny fortelling om sannsynlighet».

## 6. R49 — Reell matematisk renormalisering, ikke en triviell valgt fixed point

Velg endimensjonal Ising-transfermodell (klassiske spin-variabler i REP, IKKE ontologiske partikkel-LEGO). Spor over annenhver representert koordinat:

    T(K)^2=A(K)T(K'),  A(K)=2 sqrt(cosh(2K)),
    K' = 1/2 log cosh(2K),
    tanh K' = (tanh K)^2.

Da er den fysisk målte (i denne modellen) sammenlignbare korrelasjonen over to gamle sammenligningsavstander lik korrelasjonen over én ny. Korrelasjonslengden i fysiske avstandsenheter er uforandret:

    xi(K,a) = -a/log(tanh K) = xi(K',2a).

Greg/mpmath 100 sifre: 30 initielle koblinger × 5 renormaliseringer =150 eksakte RG-kontroller; dessuten 300 partisjonsfunksjonskontroller for periodiske kjeder med 8/16 koordinerte ledd. PASS.

For K=1: K'=0.6625013736789322, men `tanh(1)^2 = tanh(K') = 0.580025658385974`.

**Skarpt skille:** Den effektive lovparameteren har endret seg, men den fysisk sammenlignbare konsekvensen over samme reelle avstand er uendret. Det er ikke at naturen fattet et nytt valg av fundamental lov; det er en eksakt konsekvens av å endre undersøkelses-/skala-repertoaret. Dette er kjent RG-fysikk, og ikke en utledning av hvorfor K=1, 1D eller Ising-modellen gjelder.

## 7. R50 — En Feynman-lignende faseform fra SAMMENSETNING, men IKKE lovens verdi

Anta allerede en fysisk sammenlignbar, reell, additiv størrelse `S(gamma2 o gamma1)=S2+S1`. Anta en kontinuerlig/differensierbar ikke-dissipativ, kompleks fasevekt `W:S -> U(1)` slik at

    W(S1+S2)=W(S1)W(S2), W(0)=1, |W|=1.

Derivasjon ved S2=0 gir `W'(S)=W'(0)W(S)` og unitaritet krever `W'(0)=iκ` med reell κ. Derfor følger matematisk nødvendigvis

    W(S)=exp(iκ S).

Det er **kjent karakterteori for (R,+)→U(1)**, ikke bevis for at GTRCM selv genererer fysisk action, kontinuerlig kompleks algebra, eller `κ=1/ℏ`.

Greg/SymPy: 30 kontakt-handlingspar × fire forskjellige κ = **120 eksakte komposisjons-/unitaritetskontroller**. En alternativ kvadratisk fase `W(S)=exp(iπ S²/4)` har |W|=1 men feiler komposisjon: W(2)=-1, W(1)²=i.

Den samme fysisk kalibrerte faseforskjell `ΔS=π/3` ga for κ=1/2,1,2,3 svært forskjellige koherente utfallssannsynligheter (ca. 0.9330, 0.75, 0.25, 0). **Alle fire oppfyller fasekomposisjon.** κ velges fortsatt ikke.

**VIKTIG:** Å summere ALTERNATIVE kontaktveier koherent er et **eget fysisk premiss** som ikke følger av multiplikasjon av SEKVENSPROSESSER. Hvis en fysikk bare har klassisk utilgjengelige alternativer, er den tilsvarende utfallsstatistikken annerledes. Dette skiller Everett-/Feynman-type amplitudeteorier fra klassiske stokastiske representasjoner uten å erklære noen for ontologisk primitiv.

## 8. Den samlede "konsekvenskjeden" som er matematisk holdbar

Innen bestemte valgte fysikkregimer:

    virksom sammenligning/sammensetning
       --(ANTATT reell additiv action og U(1)-koherens)-->
    W(S)=exp(iκS)
       --(ANTATT superposisjon over alternative endringer)-->
    oscillatory coherent sum over histories
       --(semiklassisk asymptotikk)-->
    stasjonær virkning som EFFEKTIV lov
       --(ANTATT fysisk samspill med omgivelser og grovtilgang)-->
    situasjons-/skalaavhengig registreringslov
       --(faktisk kalibrering og historiske kontakter)-->
    målbare utfall og mulig arbeid fra fysisk minne.

Dette er et sammenhengende betinget program. Det er verken den første microhendelsesregel, en unik aksjon eller full fysikk.

VIKTIG GTRCM-P1a: «Noe for noe» kan gjelde selv én kort fysisk hendelse. Ingen av de matematiske modellene må brukes til å definere persistens eller biologisk subjektiv erfaring som eksistensbillett. Historiske forskjeller kan være nåværende tilgjengelige spor; ingen fortidsbeholder ontologiseres.

## 9. Motprøver som DENNE runden avdekket

- Stasjonær fase er en EFFEKTIV asymptotikk; ved kaustikk får vi annen eksponent, og uten reell saddel sterkt undertrykte bidrag.
- To stasjonære alternativer kan kansellere helt ved et bestemt amplitudemålepunkt; stationarity ≠ actualization.
- Gitt én-stegs synlige data finnes minst fire ulike reversible fine modeller med akkurat samme fair-coin overgangskjerne.
- Selv med full fysisk informasjonsstrøm må en veldefinert motor og kostnadsregnskap til før arbeidsgevinst er virkelig.
- Samme målbare korrelasjon over samme fysisk intervall kan ha ulike effektive matematisk koblingskonstanter etter renormalisering.
- Samme kontinuerlige, fase-konsistente komposisjonslov innrømmer flere fysisk distinkte κ og flere superposisjonsregler.

Altså: Den virksomme variasjonen alene UTVINGER ikke en bestemt faktisk fysisk action, κ, G, dimensjon, Lorentz-signatur, standardmodell eller bevissthetsregel. Dette er modellklasse-underbestemmelse, ikke en uendelig generell umulighetssats.

## 10. Neste eksperiment som faktisk kunne gi NY fysikk

Når vi vil skille en GTRCM-kandidat fra kjent kvantefysikk, må vi preregistrere en fysisk normalisert kontaktkanal med minst to uavhengige fase- og tilgangsretninger. Vi må FØR resultatet oppgi en tallfestet regel for hvordan målbar differensierevne og minnebackflow endrer interferens i et bestemt nytt oppsett, sammenlikne med standard Feynman/dekoherens/prosess-tensor modell, kontrollere fysisk koblingsdrift og slettekostnader, og deretter hente kildepreserverte råmålinger. En ny regel som bare etterligner kjente ligninger eller tilpasser κ etter måling er ikke GEN.

## 11. Reproduksjon, fullstendige filer

På `research/egil-r45-phase-selection-recursive-2026-11-04`:

- `experiments/egil/egil_r45_stationary_phase_three_regimes.py` (110 kontroller; mpmath; Greg PASS).
- `experiments/egil/egil_r46_emergent_effective_law_from_reversible_contact.py` (6 GL2 + 9 registerdybder, 2044 fulltall; Greg PASS).
- `experiments/egil/egil_r47_stationary_paths_can_cancel.py` (20 Airy-nullpunkt + 40 detunings; mpmath; Greg PASS).
- `experiments/egil/egil_r48_hidden_history_work_information.py` (33 variasjoner av tilgang, informasjons-/arbeidgrense; Greg PASS).
- `experiments/egil/egil_r49_exact_ising_scale_emergent_law.py` (150 eksakte decimeringer + 300 periodiske partisjonsfunksjonskontroller; mpmath; Greg PASS).
- `experiments/egil/egil_r50_composition_forces_exponential_phase.py` (120 eksakte komposisjons-/fasekontroller; Greg PASS).

Greg kjørte og bekreftet sluttversjonene av R49/R50 etter små ikke-matematiske kodeforbedringer. Den uavhengige Mac-kontrollen ble forsøkt med en alternativ implementasjon, men fjernverktøyet tidsavbrøt uten bekreftet resultat. **Ikke påstå Mac PASS**.

Internettkildene ble kontrollert på publikasjonens faktiske publiseringsdato. Dryad-forfatterdata for Wen 2026 var offentlig katalogisert, men binær filstream returnerte 403; ikke påstå selvstendig analyse av disse råfilene. Nature-data Muruga 2026 var over 2.4 GB og ble ikke lastet ned; bruk publisert fagfellevurdert resultat med korrekt kildepil.

**Bevar pilene. Bare Core endrer Core.**
