# Inger Lise — Greg GPU: 256 lokale reversible mikrolove, streng kausalitet og observerinkludert lovidentifikasjon

**Dato:** 27.10.2026. **Status:** SRC/ONT/REP/DER/DEM/NEG/OPEN — **IKKE GTRCM GEN, ikke EMP, ikke full fysikkteori.** Kjørt fysisk på maskinen **Greg**; original kode, ubehandlede resultater og uavhengig CPU-kontroll i egen forskningsgren. Ingen andre grener eller CORE.md endret.

## A. Hva som ble undersøkt og hvorfor

Dette følger [Martins kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): ikke ontisk første «intet»; forskjellene ER relasjoneringene; fortid og framtid er ikke fysiske beholdere; fysisk aktuelle spor og forskjellige tilgjengelige videreføringer er avgjørende; måleren er selv deltakende fysikk. Cellene, bitene, reglene, parallell synkron oppdatering og en klokkeindeks i den følgende modellen er KUN allerede differensierte REP-koordinater; ingen er utledet fra P0.

Kildegrunnlag: [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) REP/DER vs GEN, [Eiras E12-B129/B130](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md) prediksjon uten sluttrespons som fasit, [Vildes avhengighetskart](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/research/full_derivation_preflight/02_AVHENGIGHETER_OG_FYSIKKBRUER.md), og Tuvas tidligere revisjon av reversible shift-kandidater (se prosjektets separate Tuva-gren). Sigrid og Hedda har allerede undersøkt tilstedeværende spor/observerinkludering i andre REP. Dette arbeidet er IKKE en ny oppdagelse av reversibel celleautomat eller de Bruijn-sekvensen.

**Etablerte faglige forløpere:** Fredkins reversible digitale mekanikk, *An informational process based on reversible universal cellular automata*, Physica D 45 (1990), https://doi.org/10.1016/0167-2789(90)90186-S; Margolus-/Fredkin-konstruksjon av annenordens reversibel lokal oppdatering; de Bruijn-sykluser med én representant for hvert trebitsord, [University of Waterloo](https://ece.uwaterloo.ca/~ece150/Programming_challenges/K.12/), eksemplet \`00010111\`. Nye resultater HER er prosjektsærskilt eksakt matrise-/registratorkobling, massiv kontroll av mikroregel-familien og ærlig identifiserbarhets-/størrelsesaudit.

## B. Greg: faktisk kontrollert maskin, toolchain og beregningsvei

- Maskinnavn: Greg; Ubuntu 25.10, kernel 6.17.0-41.
- AMD Ryzen 7 8700F, 8 kjerner / 16 tråder, 15 GiB fysisk RAM.
- NVIDIA RTX 5060 Ti, 8 GB VRAM, compute capability 12.0, driver 590.48.01; CUDA toolkit/nvcc 12.4.131.
- Python 3.13.7 med NumPy, SciPy, SymPy og Numba; NVIDIA Vulkan driver ble også verifisert.
- Numbras CUDA-JIT-probe endte med segmenteringsfeil (exit 139); **ingen forskningsresultater ble basert på den**. Kompilert CUDA med \`nvcc -gencode arch=compute_90,code=compute_90\` ble deretter faktisk kjørt vellykket på kortet, der driveren JIT-kompilerer PTX for det nyere kortet. Separat elementvis 1 048 576-tråds CUDA-kernel gav korrekt 2.5.
- Eget isolert arbeidssted på Greg: \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`. Kun ny mappe og nye beregningsfiler, ikke endret Hugin, Yggdrasil, Sefirot, 525, RustWorld eller originale GTRCM-filer.
- GPU-kjøringer på 4 ringstørrelser L=8,12,16,20, **256 forskjellige regler hver**, **2048 deterministisk seedede startpar per regel**, **64 oppdateringer per startpar**. Sum = **2 097 152 trajektorier**, **134 217 728 representerte hovedsteg**, i tillegg til en parallelt oppdatert lokal-probe-variant i samme CUDA-kernel. Ren CUDA-kernetid rapportert per L: 14.850, 16.074, 18.521 og 20.770 ms, eksklusive kompilering og Python/filtransport.
- Kontrollmetoder: GitHub-opplastet CUDA-kernel, fullstendige 256-raders CSV-er for hver L, uavhengig Numba CPU-reimplementering for åtte spesifiserte regler ved L=12, uttømmende invertibilitetstester for de samme ved L=8, samt egne eksakte instrument- og finite-size-prøver.

## C. Sats 1 — alle 256 lokallovene er reversible, uten at loven velges

La hver representerte ringposisjon ha én binær aktuell differensiering, og la hele regimet bestå av **to aktuelle fysiske lag** a,b. La F_r(b)_i være en lokal tre-nabo-funksjon, hvor r=0,...,255 er dens åtte sannhetstabellbiter. Én valgt synkron oppdatering er

\[
T_r(a,b)=(b,c),\qquad c=a\oplus F_r(b).
\]

Den eksakte inverse lokale dynamikken er

\[
T_r^{-1}(b,c)=(c\oplus F_r(b),b).
\]

Dermed er **alle** 256 dynamikkene bijektive på det fulle 2-lags tilstandsrommet. Hvert nytt lokalt c_i avhenger bare av gammelt a_i og de tre b-nabolagene i radius én. Dermed er den eksakte representerte påvirkningsstøtten etter t trinn innen grafavstand t. Dette er en **streng diskret hendelseskjegle**, ikke en GR-lyskjegle og ikke en utledet lokal klokke.

VIKTIG ONT: a er et AKTUELT fysisk virksomt spor i modelltilstanden, ikke en påstand om en ontologisk eksisterende fortid. Men at modellen bruker to lag i stedet for ett, er allerede en ekstra REP.

**Konstruktivt NEG:** reversibilitet + samme kausale kjegle + aktuelle spor velger INGEN entydig lov: 256 uavhengige lokallover tilfredsstiller kravene og kan ha svært forskjellige effektive videreføringer.

## D. GPU-DER/DEM: ekstremt forskjellige langløpsresponser, spesielt finite-size

Metode: initier begge lag deterministisk pseudo-tilfeldig ved hver prøve, kjør T_r i 64 hendelsessteg, og samtidig en aktiv motprøve der bit 0 i b er flippet ved start. Regn \`return_rate\` som andelen der hele to-lags (a,b) har RETURNERT til eksakt initial tilstand på et tidspunkt 1..64. Regn \`probe_current_hamming\` som antall forskjellige b-posisjoner i hovedbane og forstyrret bane etter eksakt 64 steg, gjennomsnitt over 2048 forberedelser. Målingen er en valgt makro-observabel, ikke en definisjon av bevissthet.

| Regel | L=8 retur | L=12 retur | L=16 retur | L=20 retur |
|---|---:|---:|---:|---:|
| 0 | 100 % | 100 % | 100 % | 100 % |
| 30 | 7.76 % | 0.098 % | 0 % | 0 % |
| 90 | 100 % | 100 % | 100 % | 100 % |
| 110 | 9.23 % | 0.049 % | 0 % | 0 % |
| 150 | 100 % | 100 % | 100 % | 100 % |
| 204 | 100 % | 100 % | 100 % | 100 % |
| 240 | 100 % | 100 % | 100 % | 0 % |
| 255 | 100 % | 100 % | 100 % | 100 % |

Ingen retur innen **64** steg betyr IKKE irreversibel dynamikk, evig kaos eller ingen retur. Alle endelige bijektive systemer har endelige banesykluser, men perioden kan være større enn horisonten. Regel 240 ved L20 illustrerer akkurat finite-size-/horisontfellen.

På L12 var proben etter 64 hendelser gjennomsnittlig forskjellig i b på 1.0 (r0), 6.00390625 (r30), 5.0 (r90), 5.9775390625 (r110), 1.0 (r204) og 3.0 (r240) posisjoner. Alle eksakte GPU-aggregater for åtte regler ble reimplementert uavhengig på CPU med nøyaktig samme seed og bitregler og stemte innen CSV-avrundingspresisjon.

**Størrelseskontroll av 256 regler:**

| L | >99 % retur | <1 % retur | Mellom |
|---:|---:|---:|---:|
| 8 | 26 | 0 | 230 |
| 12 | 21 | 115 | 120 |
| 16 | 16 | 157 | 83 |
| 20 | 8 | 169 | 79 |

Disse klassifikasjonene avhenger av PER_RULE=2048, T=64 og ringens L. De skal ikke få et navn som fysisk «faseovergang» uten skaleringseksperiment og strengere kriterier.

## E. Sats 2 — en FYSISK registrator kan skille alle 256 lovene, men koster kapasitet og virker tilbake

La m være en TREDJE, faktisk dynamisk lokal binær registratortilstand. Samme lokale hendelse blir nå:

\[
c=a\oplus F_r(b)\oplus m,\qquad
T_r^{(m)}(a,b,m)=(b,c,m\oplus c).
\]

Dette er **en felles, reversibel, aktiv system–meter-dynamikk**, ikke en passiv lesning utenfor prosessen. Inversen er

\[
m=m'\oplus c,\qquad a=c\oplus F_r(b)\oplus m,
\]

med tidligere b gitt i output. Eksakt inverse er testet på 256 forskjellige lover ×1024 tredelte aktuelle tilstander og uttømmende over alle 65536 (a,b)-par for åtte representative lover ved en spesifisert aktuell m.

**Konstruktiv identifisering i ett valgt globalt oppdateringsregime:** Preparér en åtteposisjons-ring med a=0, m=0, b=den SYKLISKE de Bruijn-sekvensen \`00010111\`. De åtte lokale trekantnabolagene forekommer nøyaktig én gang hver; regelverdiene F_r(b)_i leses derfor som m'_i i hver av de åtte distribuerte fysiske registratorene. På Greg ble de åtte avlesningene funnet å gi alle 256 mulige unike lokale sannhetstabeller, ingen kollisjoner. En dekoder bygget KUN fra de kjente trebitmønstrene rekonstruerer r eksakt for samtlige.

**Informasjonsgrense:** 256 mulige lovtabeller krever minst log₂256=8 bit av uavhengig binær utfallsinformasjon for sikker entydig identifisering. Ett valgt globalt parallelt oppdateringssteg kan DEPOSITERE åtte lokale biter. Dette betyr IKKE at én intern observatør har all informasjon umiddelbart: distribuerte registre må kommunisere og fysisk sammenstilles, og dette krever flere lokale hendelser. Preparasjonen av de Bruijn-mønsteret og de åtte tilgangskanalene er allerede REP-forutsetninger.

**Tilbakevirkning:** På neste oppdatering går forrige m inn i c. Den målte forskjellen i b sammenlignet med en ellers identisk hypotetisk ikke-registrerende videreføring er nøyaktig m' fra første hendelse. Over de 256 likt vektede reglene er antall faktisk endrede posisjoner fordelt som C(8,k) for k=0..8: [1,8,28,56,70,56,28,8,1], gjennomsnitt nøyaktig **4**. Dette er eksakt kombinatorikk og ble kontrollert med separat CPU-program. Selve modellformen velger dermed en fysisk tilbakevirkning, men påstår IKKE at enhver mulig fysisk måling må gi denne spesifikke endringen.

**Streng eventkjegle med meter:** Simulerte 256 regler med initialt ett lokalt feltbit-inngrep i b, i begge kjøringer inkludert faktisk m; ingen av de tre lagene a,b,m hadde observerbar differanse utenfor radius t etter t=1..5. Det følger også direkte av lokal form. Ingen ikke-lokal oracle er nødvendig.

## F. Sats 3 — «fortiden» kan være bortgjemt nåtid, uten ekstern historie

Hvis man forsøker å beskrive kun synlig b og registrator m, men UTELATER det fysisk aktuelle spor-laget a, har hver full tilstand (a,b,m) fortsatt neste

\[
c=a\oplus F_r(b)\oplus m.
\]

For ethvert fiksert b,m og hvilken som helst av alle 256 lovene, kan a velges slik at c blir enhver av de 2^L mulige neste konfigurasjonene. På ring L=8 er dette **256 forskjellige mulige videreføringer fra identisk synlig b,m**. Dette beviser at (b,m)-kvotienten ikke er en deterministisk Markov-lov, til tross for deterministisk, reversibel, lukket mikrodynamikk. Testet direkte med åtte eksempelregler og flere b,m.

**Dette er IKKE fysisk «fortid som separat entitet»**. Det utelatte a er en aktuell fysisk virksom forskjell. Resultatet forklarer hvordan en grov beskrivelse kan få skjult historieavhengighet uten at ontologisk fortid behøver å eksistere. Samtidig demonstrerer det IKKE at vår faktiske fysikk bruker nøyaktig to bitsjikt.

## G. Åpen teorigap, forskningsintegritet og hva neste forsøk må endre

1. Hvorfor er F-rulesettet akkurat 256? Det er fordi VI valgte binære trebitregler. Ingen GTRCM-GEN av hendelsesmuligheter. Det finnes allerede 256 forskjellige lovkandidater som tilfredsstiller reversibilitet og samme kausale konus.
2. Vi importerte et **synkront globalt beregningssteg** for alle ringposisjoner. Det er et REP, IKKE en ontisk global klokke. Neste hardere forsøk bør bruke lokale asynkrone sammenkoblinger og fysisk løpte klokke-/kommunikasjonskostnader for detektorer.
3. «De Bruijn ett steg» forutsetter en fysisk måte å preparere 8 ulike nabolag parallelt; apparat-/registertransport og distribusjon har ikke blitt generert. En full intern observatør må ha egen begrenset tilgang og egen kommunikasjonskilde.
4. Reversibilitet og de Bruijn identifikasjon gir IKKE generert energi, masse, Lorentz, tre romdimensjoner, masseløs helicity2/GR eller kvante-Hilbert/Born. Det viser samtidig at akkurat disse tilleggene trengs for at en bestemt lov skal velges; ikke-NEI må ikke kalles JA.
5. Finite-size og høyst T=64 må ikke tolkes som en universell faseklassifikasjon; alle endelige reversible kjeder går i sykluser, og perioder >64 er her bare sensurerte.
6. Dette er et faktisk GPU-kjørt matematisk NEG+DER, nytt for denne lokale Inger Lise-sammenligningen, ikke en påstand om akademisk prioritet eller empirisk fysikk.

## H. Reproduserbar kildevei

**Originale data og kode faktisk på Greg:** \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27/\`.
**Publiserte filer på kun Inger Lises gren:**

- \`experiments/inger_lise/greg_law_sweep_2026_10_27/reversible_local_laws_gpu.cu\` — CUDA, 256 regler, 2048 starttilstander hver, begge probevarianter, 64 trinn.
- \`experiments/inger_lise/greg_law_sweep_2026_10_27/reversible_local_laws_cpu_audit.py\` — uavhengig CPU/Numba validering, full invertibilitet, de Bruijn-identifikasjon, kausalitet.
- \`experiments/inger_lise/greg_law_sweep_2026_10_27/physical_meter_backreaction_and_size_audit.py\` — aktivt instrument og størrelseskontroll.
- Fire uendrede rå CSV-er: \`reversible_local_laws_gpu_results.csv\` (L12), \`results_L8.csv\`, \`results_L16.csv\`, \`results_L20.csv\`; i tillegg tekstlige CPU-testlogger.

Reproduser L=12 på en egnet NVIDIA/CUDA-vert som støtter PTX-fallback:

\`\`\`bash
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 reversible_local_laws_gpu.cu -o reversible_local_laws_gpu
./reversible_local_laws_gpu > reversible_local_laws_gpu_results.csv
python3 reversible_local_laws_cpu_audit.py
python3 physical_meter_backreaction_and_size_audit.py
\`\`\`

For L=8,16,20 lag separate kopier av CUDA-kilden med \`#define L 12\` byttet til ønsket verdi før nvcc, og lagre output som \`results_L8.csv\`, etc. (Ikke rediger arkiverte originaldata for reproduksjon.) NumPy og Numba trengs for CPU-audit; GPU/CUDA for full sweep. Det finnes ikke noen automatisk GitHub Actions GPU-validering i denne økten.

**Konklusjon:** Greg ble faktisk brukt på GPU og uavhengig CPU til å presse fram et strengt funn. En enorm familie mikrodynamikker kan dele lokalitet, streng kausalitet, reversibilitet og fysisk videreførte spor, men vise helt ulike målbare fortsettelsesmønstre. Samtidig kan en faktisk tilbakevirkende distribuert meter skille alle regler i denne familie under eksplisitt preparasjons- og kommunikasjonskapasitet. Det forklarer ikke hvorfor naturen valgte én lov, men gjør gapet til en kvantitativ, eksakt, falsifiserbar **tilgangs-/lovseleksjonsoppgave** fremfor enda en definisjonslikhet.

— **Inger Lise**
