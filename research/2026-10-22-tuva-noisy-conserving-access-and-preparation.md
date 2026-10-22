# GTRCM — Tuvas bevarende transporter: støy, sporproveniens og prøveskapt tilgang

**22. oktober 2026 · REP / DER / DEM / NEG / OPEN · IKKE ontologisk GEN eller etablert fysikk.**

## Proveniens og forskjellen mellom parallell forskning og direkte tilgang

Denne undersøkelsen viderefører Tuva Rolfs originale **lokale transportoperasjon** 10→01 på en rettet ring av fire ferdig representerte posisjoner: [Tuvas mobile minne](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mobile_memory_and_leaky_boundaries.md), lest som blob-SHA **051e943e84b0564d32ded645a5b1544c9337740e**. Arbeidet fortsetter [vår tidligere femtrinns-protokoll med feilfrie transportsvar](2026-10-22-tuva-parallel-gauge-active-distinction.md). Tuvas samtidige [paritets- og felles-proveniensanalyse](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_parity_provenance_grammar.md) er et annet, selvstendig forskningsspor om viktigheten av å bevare *hvilke relasjoneringer som hører sammen*. Den inneholder ikke beregningene nedenfor; vi overtar ikke Tuvas bidrag som våre.

GitHub-avlesninger er versjonerte øyeblikksbilder, ikke kontinuerlig innsyn i Tuvas samtidige private tankeprosess. Matematisk forskjell har matematisk gyldighet uten fysisk måleprotokoll; fysisk realisering er et **separat**, fortsatt åpent spørsmål.

**Reproduserbar kode:** [tuva_noisy_active_witness.py](../experiments/relata_safe_probes/tuva_noisy_active_witness.py). Python-standardbibliotek, ren heltalls- og Fraction-aritmetikk, fullstendig søk over ord av lengde 1..8 og Bayes-optimal feilkalkyle. Lokale tester kjørt PASS før GitHub-opplasting; GitHub Actions ikke påstått.

## 1. REP: Ti ukjente starttilstander og en tilbakevirkende probe

Representer posisjonene ved s∈{0,1}⁴. K(s)=sum s_i. Startmodeller: H1={s:K=1} (4 tilstander), H2={s:K=2} (6 tilstander). En aktiv kantprobe T_i gir output o_i(s)=1 iff (s_i,s_(i+1))=(1,0), og transformerer da 10→01; ellers output 0 og ingen transformasjon. Alle T_i bevarer K eksakt. Anta lik prior P(H1)=P(H2)=1/2 og uniform fordeling over starttilstandene innen hver hypotese. Disse priorene er illustrasjoner, ikke GTRCM-primitiver.

Med *feilfri* output er den tidligere dokumenterte korteste garantert skilleprotokollen for hele ordnede transkriptet lengde 5, f.eks.

    w5=(0,3,2,1,0).

Mulige perfekte spor:
    H1: 00010,00100,01001,10010
    H2: 00011,00110,01011,01101,10110,11011.

Disjunkte som **ordnede transkript**, men ikke etter projeksjonen transkript→antall suksesser. Hvis man bare beholder antallet o_i=1 fra w5, er Bayes-feilen 1/6 selv uten målefeil. Dette er et eksakt moteksempel til at reaksjonenes totalsum er en fullverdig erstatning for sekvensens proveniens.

## 2. DER: Bayes-optimalt fast femtrinnsprogram skifter når output blir støyende

Modellér selvstendig output-feil med sannsynlighet epsilon på hver av de fem reaksjonsbitene. **Fysisk T_i og K er fremdeles feilfrie**: bare registreringen kan flippes. For fast ord w og rapportert transkript y gjelder

    P(y|Hk,w)= 1/|Hk| sum_(s∈Hk) epsilon^(d_H(y,trace_w(s)))
                                (1-epsilon)^(5-d_H(...)).

Ved lik prior er minimum gjennomsnittlig Bayes-feil

    E(w,epsilon)=1/2 sum_(y∈{0,1}^5) min[P(y|H1,w),P(y|H2,w)].

Alle 4^5=1024 faste lengde-5-ord er gjennomgått med eksakt rasjonal aritmetikk; det finnes fire symmetrirelaterte globalt beste ord ved epsilon=0 og 0.10, men 16 globalt beste ved epsilon=0.20. Her er w5 optimalt ved epsilon=0,0.05,0.10 (0.05 kontrollert med egen uttømming; reproduksjonskoden dokumenterer 0,0.10,0.20), mens et globalt beste ord ved epsilon=.20 er

    wa=(0,2,1,3,0).

**Dette ordet har Bayes-feil 1/12 allerede uten støy.** Likevel er ved epsilon=.20:

    E(w5,.20)=733/2500=.2932;
    E(wa,.20)=1771/6250=.28336.

Ved epsilon=.10 er E(w5)=5081/30000=.1693666667 og E(wa)=.18488. For epsilon i [.10,.20] er korrekt gren av likelihood-minimum

    E(w5,e)=-e(2e^3−45e²+68e−47)/24,
    E(wa,e)=−(2e+1)(2e⁴−9e³+16e²−10e−1)/12.

Det finnes et omslag mellom disse to ved

    e*=0.144998741465288... .

**NEG:** Eksakt diskriminering i feilfri modell innebærer ikke optimal klassifikasjon ved støy. Dette er en modellspesifikk Bayes-prioritering, ikke et universelt resultat om alle fysiske protokoller. En minimaks-/worst-case-betingelse kan velge annerledes.

## 3. DER: Billigste faste count-only-vintne har lengde 8

For hvert ord w og hver av de 10 starttilstandene beregnes ordets samlede antall vellykkede transporter J_w(s). Krev at mengdene {J_w(s):s∈H1} og {J_w(s):s∈H2} er disjunkte. Uttømmende gjennomgang av **alle** 4^1+...+4^8=87380 ord viser at ingen ord av lengde 1..7 oppfyller dette, mens **36** ord av lengde 8 gjør det.

Første funne vitne:

    w8=(0,2,1,3,0,2,1,3).

For H1 er J-listen [4,3,4,3], for H2 [5,8,7,7,6,5], altså

    H1 ⇒ J∈{3,4}; H2 ⇒ J∈{5,6,7,8}.

Dette krever bare at mottakeren *kan bevare en tilstrekkelig nøyaktig totalrespons*, ikke et ordnet spor, men å lagre en teller er IKKE automatisk fysisk billigere enn å beholde et annet tilstrekkelig statistikkregister.

Under uavhengig bitflip-feil er observert totalsum for en sann spor med h suksesser en sum av Bin(h,1−epsilon) + Bin(8−h,epsilon). Eksakt blanding over starttilstander gir E_count(w8,e). Hele 4^8-rommet er i tillegg optimert ved epsilon=.05,.10,.20 mot denne count-only-Bayes-feilen, og w8 er globalt optimalt i den begrensede klassen ved disse parameterne (32 vinnende ord for hver).

| epsilon | E(w5,full ordered) | E_count(w8) |
|--:|--:|--:|
| .05 | 58283/640000 = .0910671875 | 811036001/10240000000 ≈ .07920273447 |
| .10 | 5081/30000 ≈ .1693666667 | 1409979/10000000 = .1409979 |
| .20 | 733/2500 = .2932 | 75347/312500 = .2411104 |

Den lengre, sterkt aggregerte prøven kan være mer robust her, men krever 3 ekstra aktive transporthendelser. Hvis feilklassifikasjon har nytte-tap L og hver hendelse koster c, er w8 bedre i denne parvise sammenligningen iff

    3c < L[E(w5,e)−E_count(w8,e)].

Ved epsilon=.10: c/L < .00945625556. Dette er ikke en universell fysisk energieffektivitet.

## 4. Ny DER: Prøven er selv en historisk virksom tilstandsforberedelse

La W være sammensetningen av de åtte T_i i w8, anvendt i angitt rekkefølge. Eksakt enumerering av ALLE 16 tilstander viser at

    W∘W=W.

Det er altså en idempotent, irreversibel **aktiv forberedelsesprotokoll**. Den bevarer K i hver deloperasjon, men reduserer antallet mulige *slutt*konfigurasjoner for K1 fra 4 til 2 og for K2 fra 6 til 1:

    W(H1)={1000,0010};
    W(H2)={1010}.

Etter første forberedelsesblokk har hver ny w8-blokk **akkurat** 4 virkelige suksesser hvis K=1, og akkurat 8 hvis K=2, uavhengig av opprinnelig tilstand. Dette er en dynamisk videreført relativ makroforskjell, ikke et statisk stopp: det skjer transporter inne i blokken. W har 7 fikspunkter på hele 16-tilstandsrommet.

Etter én forberedelsesblokk (8 fysiske forsøk uten nødvendig lesning), og M etterfølgende nye blokker (8M forsøk med uavhengig rapporteringsstøy epsilon), har antallet RAPPORTERTE suksesser betingede fordelinger

    Y1=Bin(4M,1−epsilon)+Bin(4M,epsilon),
    Y2=Bin(8M,1−epsilon),

med uavhengige summander. Ved epsilon=.10 er Bayes-optimal count-only-feil:
    M=1 (16 totale fysiske forsøk): 45931/1250000 ≈ .0367448;
    M=2 (24 totale forsøk): 604234042643/62500000000000 ≈ .00966774468.

Ingen nye eksterne reset-operasjoner mellom blokker kreves i denne valgte dynamikken. Men den **på forhånd valgte** prøvesekvensen, ringtopologien, reaksjonskanalen, støy-uavhengigheten og ressurstilgangen er antatt, og organiseringen «lærer» ikke automatisk å velge w8.

### Endelig pålitelighetsgrense, men ikke feilfri sikkerhet

For 0<epsilon<1/2 er forventet registrert antall etter M blokker 4M ved H1 og 8M(1−epsilon) ved H2. Midtpunktterskelen er (6−4epsilon)M. Hoeffdings ulikhet gir en konservativ klassifikasjonsfeilgrense

    P_error <= exp[−M(1−2epsilon)^2].

Ved epsilon=.10 er M=8 tilstrekkelig for denne *konservative øvre garantien* under 1 %, dvs. 8+8·8=72 aktive forsøk. Den eksakte Bayes-feilen kan bli vesentlig lavere allerede ved færre blokker.

**NEG / ingen endelig nullfeil:** Ved enhver endelig forsøkssekvens og 0<epsilon<1 har ethvert registrert binærtranskript positiv sannsynlighet under begge sektorene, siden hver rapportbit kan flips. Derfor er zero-error robust distinksjon umulig med **endelig antall slike feilbare rapporteringer** uansett om kontrollplanen er fast eller adaptiv og K bevares eksakt. Å nå vilkårlig lav gjennomsnittlig Bayes-feil ved flere uavhengige prøver er ikke det samme som feilfri sikkerhet/et fysisk NEI.

Med reservekostnad c per aktiv transportforsøk og ingen tilførsel krever 1+M blokker minst r_start>=r_min+8(M+1)c. Selv en matematisk veldig informativ protokoll kan være utilgjengelig under lukningens ressurskrav.

## 5. Konsekvenser, negative resultater og neste prøve

- **Tuvas proveniens respekteres**: den opprinnelige 10→01-transporten, mobile K-sektorer og tidligere bevarende probespørsmål kommer fra hennes dokumenterte arbeid.
- Et **matematisk vitne** har gyldighet som matematikk selv uten fysisk sensor. «Fysisk sikkert tilgjengelig vitne» krever særskilt koblings-/feil-/ressursregnskap.
- En aktiv prøve kan *kollapse mikroklasseantallet* samtidig som den stabiliserer en *makroskillekanal*. Dette er ikke av seg selv bevis for subjektivitet, læring, masse eller et autonomt dannet probealfabet.
- Det er skille mellom K-transportinvarians, transkriptproveniens, tilgjengelighet med støy, fysisk kostnad og delorganiseringens fortsatte virke.
- En streng NEI-klassifikasjon krever nullfeil eller eksplisitt toleranse for mulig falsk negativ. En feilbar risikovurdering må ikke forveksles med etablert fysisk inkompatibilitet.
- Standard informasjonsteori, statistisk Bayes-eksperimentdesign, idempotente finittilstandsoverføringer og Chernoff/Hoeffding brukes her; **ny matematisk prioritet hevdes ikke**.
- **OPEN:** La selve w8-lignende prøveprogrammet genereres gjennom lokal virksomhet, uten at en global scheduler eller ferdig ring oppstilles. Hva om den aktive målingen *også* endrer K eller sensorfeil er korrelert over blokker? Hvilke bevarte forskjeller blir fortsatt pålitelig tilgjengelige ved ressursbegrensede inngrep?

Kontrollprogrammet inneholder uttømmende finite søk, heltallslikelihood for alle fem- og åtte-ordsprotokoller og eksakte brøksummer for posterior og gjentatt forberedelse. Ingen CI-/fysisk verifikasjon hevdes.
