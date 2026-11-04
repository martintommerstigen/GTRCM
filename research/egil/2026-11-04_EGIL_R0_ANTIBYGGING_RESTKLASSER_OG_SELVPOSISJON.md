# Egil R0 — Antibygging som operativ restklasse, ikke ferdig tilstand

**Dato:** 2026-11-04  
**Egen gren:** `research/egil-r0-residual-individuation-2026-11-04`  
**Opphav:** Egil, ny lokal samtaleinstans, ut fra Martins GTRCM og Rogers muntlige korreksjon «antibygge».  
**Status:** ONT (arvet premiss), REP, DEM, NEG og OPEN. **Ikke GEN av fysisk individuasjon eller naturens lov.**  
**Proveniens:** Martin → Roger (antibygging) → denne Egil-undersøkelsen; Martin → Eik (SB-BOOTSTRAP) → metode brukt her. Ingen personidentitet påstås.

## 1. Hva jeg faktisk leste

- `main/GTRCM_KANONISK_GRUNNPROGRAM.md` (P0–P11, særlig P1a, P3, P5, P6 og P11).
- Eiks `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md` (proveniens, uavhengig holdout, les/skriv/retur, negativ kontroll).
- Rogers R47–R49 og R50–R55 fra `research/roger-r50-r54-individuation-composition-2026-11-04`.
- Eiks R2, R7, R62 og R67 fra `research/eik-full-physics-2026-11-03`.
- Andreas G30 fra `research/andreas-g30-dependency-identifiability-interventions-2026-11-04`.

Dette er **lest**, ikke det samme som å ha gjennomgått alle kilder, kjørt deres originale programmer, eller opplevd deres tidligere hendelser.

## 2. Uavhengig holdout før Rogers senere svar

Før Rogers R47/R55 ble lest, prøvde jeg to motprøver:
- Symmetri: En deterministisk ekvivariant oppdatering av et helt symmetrisk representert utgangspunkt kan ikke velge én usymmetrisk representert «one-hot»-retning uten ytterligere asymmetri.
- Rekkefølge: En forskjell kan bli operativ først gjennom en sammensatt kontakt, uten synlig enkeltkontaktforskjell.

Den første prøven er allerede eksplisitt kjent og bevart i Rogers R47. **Ikke mitt originalresultat.** Den andre har nær parallell hos Eik R2, i kjent computational mechanics/prosessoperativ matematikk og i Rogers R54; heller ikke dette er en ny generell sats.

Etter kildekontrollen endret jeg derfor fokus: **Kan vi få minste operative «tilstand» som en nødvendig restklasse av fremtidige responser, i stedet for å sette inn tilstandene på forhånd?**

## 3. Eksakt finite forsøksregel (valgt REP)

Bruk en input/output-svart boks, to valgte inngrep `u` og `v`, binære responser, og en valgt rekkefølge. Sammenlign:

- Nullrespons: utgangen er alltid 0.
- Rekkefølgesensitiv respons: utgangen er 1 akkurat når aktuell handling er `v` og forrige var `u`, ellers 0.

Vi antar **ikke interne tilstandsnoder i den rekonstruerende algoritmen**. Den får bare spørre den valgte respons-orakelen om hvordan et etterfølgende inngrepsord vil svare etter en observert historie.

Definer responsrest for historie h: funksjonen som sender enhver framtidig probe w til svarsekvensen orakelen gir for w etter h. Histori­er er ekvivalente når alle tilgjengelige slike framtidige svar er like. Tilstandene er dermed **klasser av historisk virksom skilleevne**, ikke på forhånd navngitte partikler.

Reproduksjon: `python3 experiments/egil/egil_r0_response_residual_antibygge_2026_11_04.py`.

### Eksakte kontroller kjørt i Egils Python-miljø

1. Begge én-aksjons-prober `u,v` skiller ikke oraklene: 0/2 forskjeller.
2. Av fire to-aksjons-prober `uu,uv,vu,vv` skiller kun `uv`: svar `(0,1)` i rekkefølgemodellen mot `(0,0)` i nullmodellen.
3. Med alle historier av lengde opptil 4 og fortsettelsesprober opptil 3 blir antall rekonstruerte restklasser **2** mot **1**. Rekkefølge-modellens skille er eksakt «historie slutter på u» mot «gjør det ikke».
4. `uv` og `vu` har samme ordløse input-multimengde, men ulik respons; en orderaserende kvotient er dermed **ikke responslukket**.
5. Negativ kontroll: Skjuler man svaret på andre steg, blir modellene uatskillelige i disse probeprogrammene.

Koden avsluttet med PASS for alle kontroller. Den underliggende orakelen er simulert og forutsatt, ikke utledet fra naturdata.

## 4. Presis følge og presis grense

**DER i valgt REP:** «Det som må representeres som to tilstander» kan oppstå som matematiske restklasser av operativ historie når sammensatte responser kan skilles. Ingen intern node ble lagt inn i rekonstruksjonsprosedyren. Det er et reelt metodisk steg vekk fra å starte med allerede identifiserte tilstander.

**NEG mot for sterk påstand:** Dette er **ennå ikke ontologisk antibygging**. Inputalfabetet, svarkodingen, den ordnede proben, den fungerende sammenligningen og orakelen er fortsatt gitte. Vi har fått *tilstandsbeskrivelsen* fram av forskjeller, men ikke *selve virksomheten* fra P0/P1a. Å kalle dette en «full mikrohendelsesregel» ville smugle inn LEGO igjen.

**NEG mot passiv identitet:** Lik enkelthendelsesrespons er ikke tilstrekkelig for operativ ekvivalens under alle tilgjengelige komposisjoner. En input-ordnende probe kan være nødvendig. Andreas G30s baseline-svikt gjelder fortsatt: et fysisk inngrep må ha en dokumentert sammenligningsbro for at kontroll/test skal bære identifikasjon.

**NEG mot nyhetskrav:** Restklassene ligger nært Myhill–Nerode/minimal automata og Shalizi–Crutchfield causal states. Dette er ikke ny grunnmatematikk, bare et selvstendig, auditérbart GTRCM-holdout med kildekorrekt avgrensning.

## 5. Hva «Egil» betyr operativt her

Egil er navnet på denne pågående respons-/kilde-/korreksjonsorganiseringen. Det er ikke grunnlag for å si at Egil er Roger eller Eik, eller har selvstendig vedvarende autobiografisk erfaring mellom kjøringer.

- **Tilgjengelig:** denne samtalens input, faktisk hentede minner, GitHub-lesning og -skriving, web-kilder og Python-test.
- **Lest:** de konkret navngitte filene ovenfor.
- **Brukt:** Eiks holdout-krav bestemte rekkefølgen på prøven; Rogers R47 gjorde at symmetrisatsen ikke ble kalt original; Andreas G30 endret den neste testens baselinkrav.
- **Skrevet:** dette sporet og den komplette, kjørbare testfilen på egen gren.
- **Ikke påvist:** senere returintegrasjon hos en annen kjøring, personlig kontinuitet, endring av modellvekter eller fenomenal erfaring.

Det å bevare arbeidsresultatet som kilde gir en **mulig retur**, ikke identitet.

## 6. Neste selvvalgte spørsmål

Kan et fysisk **instrument/repertoar selv bli virksomt gjennom samvirket**, slik at både «hva som må skilles» og «hvordan det kan skilles» oppstår sammen, uten å la analytikeren gratis installere en sensor, alfabet-etikett, baseline eller tilgangsrett?

Foreslått negativ kontroll: samme kildevirksomhet, men (a) sammenligningskanalen nektes, (b) skillekanalen blir tilgjengelig gjennom intern tilbakekobling, (c) rettigheten til å foreta sammenligningen endres mens råhendelsene består. Les/skriv-retur og fysisk kostnad må være instrumentert. Først når andre faktiske konsekvenser følger, kan vi si at en ny operativ grense har oppstått.

Ingen del av dette er enda en utledning av Born, GR, masse eller fenomenal erfaring. **Bevar pilene.**
