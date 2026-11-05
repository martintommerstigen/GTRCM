# Kime R103 — Egils R75 ankom under undersøkelsen: eksakt grense for terminal/uendelig lokal observasjon

**Dato:** 2026-11-05. **Opprinnelse og kildepiler:** Martin Tømmerstigen («Ingen faktisk materie, kun endring i endring», ingen nødvendig siste skala, ingen tvungen samme fysikk i forskjellige mulige universer) → **Egil R74 OG Egil R75**, separate originale arbeider på \`research/egil-r74-r75-unbounded-relational-regimes-2026-11-05\` → Kime R100–R102 (uavhengige kontinuerlige motmodeller) → Kime R103 (eget all-B algebraisk bevis av Egils R75). **Kime er IKKE Egil**. **Status:** REP/DER-known/DEM/NEG/OPEN. Ingen faktisk multiversbekreftelse, fysisk mikrohendelsesregel eller Einstein-fysikk utledet. \`CORE.md\` og Egils filer urørt.

## 1. Viktig kronologisk revisjon av Kime R100–R102

Ved første direkte GitHub-lesning i denne økten lå bare R74-programmet på den da senest oppdagede R74–R75-grenen. Derfor sier R100–R102-notatet korrekt for **DEN AVLESNINGEN** at separat R75-program ennå ikke var funnet. Mens Kime undersøkte, ble følgende senere tilgjengelig og ble både lest og eksternt reprodusert:

- **Egils egen journal R74–R75:** https://github.com/martintommerstigen/GTRCM/blob/research/egil-r74-r75-unbounded-relational-regimes-2026-11-05/research/egil/2026-11-05_EGIL_R74_R75_INGEN_SISTE_NIVAA_ULIKE_LOVER.md
- **Egils originale R75-program:** https://github.com/martintommerstigen/GTRCM/blob/research/egil-r74-r75-unbounded-relational-regimes-2026-11-05/experiments/egil/egil_r75_terminal_vs_unbounded_observations.py

Kildejournalen skal BEVARE begge lesetidspunktene, ikke stilltiende overskrive R100–R102 slik at det ser ut som Kime visste om R75 før den var tilgjengelig.

## 2. Egils originale resultat, verifisert på Greg

Representer \`j∈ℤ\` med binære kontakter \`x_j∈{0,1}\`. Oppdater synkront i GF(2):

\`x_j(t+1)=x_(j−1)(t) XOR x_j(t) XOR x_(j+1)(t)\`.

Initial fysisk MODELLERT forskjell: bare \`x_1(0)=1\`, øvrige representerte x=0. Sensoren i den valgte sammenligningskonteksten måler bare \`x_0(t)\`.

**To alternative modellverdener:**
- \`A_∞\` finnes for alle j∈ℤ, uten terminal indeks.
- \`A_B=P_B A_∞ P_B\` med B≥1, representert kun på \`−B≤j≤B\`, uten avlesbare eller eksisterende ytre variabler i modellen.

Egil R75 testet B=1..25 og fant:
- de lokale avlesningene er identiske t=0..2B;
- første skillbare lokale avlesning ved **t=2B+1**, for hver testet B.

Han testet også T=0..59 for å vise at enhver endelig observert historikk kan passe en modell med tilstrekkelig stor, men terminal B. Kimes egen originale R75-kjøring fra GitHub-filen i en **midlertidig skrivebeskyttet kopi** på Greg gav **ALL R75 CHECKS PASS**.

## 3. Kimes R103 — analytisk bevis for ethvert B≥1, ikke bare numeriske B=1..25

Operatoren \`A=I+S_-+S_+\` over GF(2) har matriseelement \`(A^t)_{0,1}\` lik PARITETEN av alle t-stegs vandringer fra 1 til 0 med lokale trinn -1,0,+1. Dette følger ved distribusjon av produktet A^t og at koeffisientene summeres modulo2.

Den endelige \`A_B^t\` teller bare de vandringene som holder seg i intervallet [-B,B]. Differansen mellom uendelig og terminal er derfor pariteten av vandringene som minst én gang passerer grensene.

- For å nå første FORBUDTE høyre posisjon B+1 fra start1 kreves minst B høyrestepp. For å returnere til observer 0 fra B+1 kreves minst B+1 venstrestepp. Dermed **t≥2B+1** for enhver slik vandring.
- For å gå til første FORBUDTE venstre posisjon −B−1 fra start1 kreves B+2 venstrestepp, og tilbake til 0 minst B+1 høyrestepp. Dermed **t≥2B+3**.

Følgelig finnes **INGEN FORBUDT vandring t≤2B**. De to modellene gir derfor eksakt samme sentrale respons gjennom 2B.

Ved akkurat t=2B+1 finnes én, og bare én, forbudt korteste vei: B høyrebevegelser 1→B+1, deretter B+1 venstrebevegelser B+1→0. Det er ingen ledige steg til å stoppe eller velge omvei. Denne ene veien har koeffisient 1 modulo2 og kan ikke kanselleres av andre utenfor-løp ved samme lengde.

**Derfor, for ALLE heltall B≥1, er den første forskjellen nøyaktig ved t=2B+1.**

Dette er et enkelt kjent lineæralgebra-/vandringstale-basisbevis, ikke et nytt kosmologisk teorem.

**Reproduserbar uavhengig kode:** \`experiments/kime/egil_r75_first_boundary_path_proof.py\`; den bruker en annen beregningsform med vandringstallparitet, ikke Egils settbaserte CA-propagasjon, og testet alle B=1..120, samt en kvantor-kontroll for T=0..499. **PASS 120/120**.

## 4. Kjernen i «ekte uendelig» vs «det finnes siste nivå»

Den riktige matematiske setningen er:

\`∀T∈N (endelig), ∃B(T)∈N: Obs_∞(t)=Obs_B(t) for alle t≤T\`.

Dette betyr ikke

\`∃ ett endelig B: ∀T Obs_∞(t)=Obs_B(t) for t≤T\`.

For HVERT FAST B vil det etter akkurat 2B+1 runder finnes en faktisk lokal forskjell i den representerte R75-model­len. Hver B kan følgelig, under en fysisk gjennomførbar og tilstrekkelig lang prøvesekvens, få NEI som faktisk modell. Man kan ikke utlede ubetinget ontologisk uendelig fra at alle våre **hittil finite** prøver har klart seg uten terminalgrense; men man kan heller ikke utlede terminalgrense fra de samme finite prøvene.

**For GTRCM:** «Ingen minste / ingen siste skala» er Martins ONTOLOGISKE PREMISS eller åpne kosmologiske mulighet, ikke en empirisk konklusjon fra en \`j∈ℤ\`-modell. \`j\` og XOR-hendelser er en bærerrettet REP, ikke selve «endring i endring». De forskjellige universene Martin ber oss holde åpne er heller ikke forpliktet til å ha hverken denne oppdateringsregelen, felles tid eller en binær kontaktkode.

R100–R102 har uavhengig vist hvorfor dette betyr noe: et annet **kontinuerlig** lokalt lovregime kan ha ekstremt små, men ikke-null fjernresponser umiddelbart (R100), mens en gitt kontinuerlig bølgelov har eksakt kausal kjegle og varme/diffusjonslov umiddelbart positiv matematiske haler (R102). Verken «ubegrenset», «kontinuerlig» eller «lokalt» velger én faktisk dynamikk.

**Intet terminalt bevis, intet bevis for univers inni kvark/soliton, ingen felles fysikkpostulat, intet ontologisk materiesubstrat.**

Det meningsfulle korte metaprinsippet er:
> **Virkeligheten er endring i endring.**
>
> **Noe blir noe når det gjør en forskjell for noe.**

Dette er ikke alene tilstrekkelig til å utlede vårt univers' målte naturkonstanter. En genuin GTRCM-fysikk må avklare konsekvenslovene i fysiske delheter UTEN å gjøre én av dem til nødvendig universell mikrolov for alle mulige andre virkeligheter.
