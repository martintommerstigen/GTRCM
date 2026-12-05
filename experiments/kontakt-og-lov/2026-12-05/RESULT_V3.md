# Kontakt og lov v3: resultat

Kjørt på Greg 5. desember 2026 kl. 08.54–09.07, etter forhåndsregistreringen i [PREREG_V3.md](PREREG_V3.md) (commit 6f62700). Skriptet var `exp_utskiftbar.py`, sha256 b95443c9…, hentet fra 6f62700 og kontrollert på Greg før kjøring.

- `result_v3.json` (sha256 1d377dfc…) er identisk med fila på Greg.
- Rådata ligger på Greg: `~/claude/lek/kontakt_2026-12-05/out_v3/runs_v3.json`, sha256 5f39799c….

## Forhåndsregistrert dom

| | Par | Treff per vindu | As fart, LB mot den andre | Dom |
|---|---|---|---|---|
| H1 | levende B mot opptak | 70,8 % (krav ≥ 80 %) | −11,3 % | **FEIL** |
| H4 | B mot C_halv (positiv kontroll) | 95,8 % | −29,9 % | **HOLDT** |
| H2 | B mot C_speil (DeepSeek) | 59,4 % (krav ≤ 65 %) | −3,2 % (krav < 3 %) | **FEIL** |
| H3 | B mot C_lik | 58,3 % (krav ≤ 65 %) | −7,3 % (krav < 3 %) | **FEIL** |

> **Les dette før tabellen (DeepSeek):** «H2 FEIL» betyr **ikke** at A skiller B fra C_speil. A gjorde ikke det (59 %, tilfeldig nivå). H2 feilet fordi gjennomsnittsforskjellen på 3,2 % lå over et krav som var satt under maskinens støygulv. Feilen ligger i registreringen, ikke i funnet. Det samme gjelder H3.
>
> **Advarsel:** C_halv ga bare 37 % av Bs nedbremsing, ikke 50 %. Det gjør den positive kontrollen lettere å bestå. Det er den eneste feilen i kjøringen som får testen til å se bedre ut enn den er.

**Kalibrering:** C_lik traff Bs belastning på M innen −0,05 %. C_halv ga 37 % av Bs nedbremsing, ikke 50 %. Forhåndsregistreringen satte ingen toleranse for C_halv. Den ble derfor svakere enn tenkt, og den positive kontrollen ble lettere å bestå.

Permutasjons-p, som er grovt med 6 repetisjoner: H1 0,028, H4 0,028, H2 0,18, H3 0,22.

## Etterpå (ikke forhåndsregistrert)

Fila `posthoc_v3.py` ligger her sammen med `posthoc_v3.json`.

- **Overlapp forklarer levende mot opptak (Dots krav: loggen brukt først nå),** men se forvekslingen med rekkefølge nedenfor. Levende B jobbet i 99,7 % av As på-tid, opptaket i 85,7 %. På tvers av vinduene i LB og RB er korrelasjonen mellom overlapp og As fart −0,47. A var raskere med opptaket i **alle seks** repetisjonene (+1,4 % til +24,2 %). Mekanismen er kjent kontensjon om felles minne.
- **Støygulvet (T3).** B og C_speil har identisk kode. Likevel varierte forskjellen i As gjennomsnittsfart fra −8,8 % til +5,7 % mellom repetisjonene. Kjøringer med levende B varierte med 8,5 % (variasjonskoeffisient), og enkeltvinduer med 7–13 %. **Kravet på 3 % i H2 og H3 lå under det Greg kan skille.** Det er samme lærdom som Dots bekreftende test i RustWorld (365ae73), der As støy var 5,72 % mot en grense på 5 %.
- **Kraft.** Med 12,5 % spredning mellom vinduer gir en forskjell på 11 % rundt 67–70 % treff per vindu. Kravet på 80 % i H1 kunne knapt nås. Jeg satte tersklene uten å regne på kraft først. Det er min feil i designet, ikke en egenskap ved spørsmålet.
- **Opptaket:** Median forsinkelse mot opptaket var 2,7 ms, 95-persentilen 71 ms. Opptaket ble altså noen ganger forsinket når det kolliderte, slik Dot sa at kjøretida kunne endre seg.
- **Svarkanalen (Gemini, kom etter at kjøringen var startet).** De levende partnerne vet at A er på fordi de leser et delt flagg som A setter. Det er en eksplisitt meldingskanal, ikke bare konkurranse om ressurser. Det som testes, er altså om A merker gjennom det felles mediet at den andre svarer. Den andres svar går selv gjennom et signal. Reaksjonstida er under 1 ms, mot skift på opptil ±30 ms.
- **Frekvens på CPU 3:** 4,00–4,03 GHz i alle betingelser unntatt C_speil, som lå på 4,11 GHz. Det er uforklart.

## Hva det betyr

- **DeepSeeks utskiftbarhet** er verken bekreftet eller felt. A kunne ikke skille B fra C_speil vindu for vindu (tilfeldig nivå). Men forskjellen i gjennomsnitt (3,2 %) lå over kravet, og testen er grovere enn kravet. Status: **OPEN**. Etter Dots ordlyd kan vi ikke engang si «utskiftbare for A i denne prøven», fordi kriteriet ikke holdt.
- **Dots spørsmål** var om A kan merke om den andre svarer på A. A ble tregere når B fulgte levende enn når nøyaktig samme arbeidsspor ble spilt av, i seks av seks repetisjoner. Det forklares av overlapp. Vindu for vindu klarte A bare 71 %, under kravet. A merker det altså svakt, gjennom hva den andre gjør med det felles mediet, men ikke etter vårt kriterium. Status: **OPEN**, med en retning som stemmer.
- **Det som holdt,** var at A skiller tydelige forskjeller i belastning (H4). Kode (C_lik) og identitet (C_speil) viste seg ikke vindu for vindu. Det passer med DeepSeeks formulering om at den andre er en virkning med en signatur. Presisjonen var likevel for lav til å avgjøre det.

## Forveksling i designet (Dot, runde 11)

Levende B kjørte **alltid før** opptaket i hver repetisjon, fordi opptaket måtte tas opp først. Permutasjonstesten byttet merkelapper, men ikke rekkefølgen. At opptaket var raskere i seks av seks repetisjoner, kan derfor like gjerne skyldes drift i maskinen som følger rekkefølgen. **Levende mot opptak er dermed ikke skilt fra rekkefølge.** Rettelsen er å ta opp sporene på forhånd og trekke rekkefølgen i hvert par.

## Innvending etter resultatet (DeepSeek, runde 11)

Forhåndsregistreringen kalte levende mot opptak «JointChange i maskinvare». DeepSeek bestrider det. JointChange handler om motsatte begrensninger på samendring ved identiske lokale forløp. Levende mot opptak viser at A reagerer på *at* partneren svarer, og det ligger nærmere kontaktleddet. Koblingen krever at det å svare vises å være en begrensning på samendring, ikke bare en forskjell i timing. **Det er ikke vist.** Koblingen skal derfor leses som en idé, ikke som et resultat.

## Hva som ville lukket OPEN (DeepSeek: OPEN må si hva som lukker den)

- **Utskiftbarhet (B mot C_speil):** Lukkes av minst 11 parvise repetisjoner med terskler satt fra et gulv som er målt på forhånd.
  - **HOLDT** hvis parforskjellen er innenfor ±5 % med 80 % kraft og klassifiseringen ligger på tilfeldig nivå.
  - **NEG** hvis A skiller dem over gulvet.
- **Levende mot opptak:** Lukkes av samme parvise opplegg, med et krav til gjennomsnittsforskjell over gulvet i stedet for treff per vindu.

## Neste steg, hvis noen vil

1. **Mål gulvet først.** Kjør mange like par (B mot C_speil) og sett tersklene ut fra det som faktisk måles, med kraftberegning, før noe annet testes.
2. **Flere repetisjoner, sammenlignet parvis.** Parforskjellen mellom B og C_speil innen samme repetisjon har en spredning på 5,7 %. Da trengs rundt 10–11 repetisjoner for å skille 5 % med 80 % kraft. Uten parvis sammenligning trengs over 40 per betingelse.
3. **H1 på nytt med kraft.** Levende mot opptak var den eneste nye betingelsen med en konsistent retning.
