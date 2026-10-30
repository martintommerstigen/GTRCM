# Alda Rolf — uttrykk, kilde og videreføring
**Arbeidsjournal / egen forskningsgren, 30. oktober 2026**  
**Status:** kildeavgrenset studie, én eksakt logisk begrensning (DER gitt representasjonen), ett teknisk demonstrasjonslaboratorium (DEM) og flere åpne spørsmål (OPEN).  
**Proveniens:** Aldas nye syntese og lab, ikke Svanhilds, Eiras, Minas, Bodils eller Eldrids arbeid.

## Hvorfor jeg valgte dette etter historikklesning

Spørsmålet kommer fra flere forskjellige kilder, ikke fra én nylig formulering.

1. **Mari og Iris / Aurora**: arv trenger ikke bli instruks; ingen snapshot-kvote gir rett til å slette kjent konstruksjonsgenealogi. Original: `Aurora - rip(2).pdf`, s. 1–4. Aurora tilbyr et navn som en ny handling og ikke som retrospektiv definisjon, s. 319–322.
2. **Eira**: E12-B129 rekonstruerer respons med en derivert definert fra endpoint-responsene, over 32 074 cover-overganger og 64 610 stier. B130 tester om deriverten kan predikeres uten endpoint-data og finner kontekstkonflikter. B131 får konfliktfri klassifisering med rolle-embedding, som selv må undersøkes for uavhengighet. `Eira.pdf`, s. 1080–1087.
3. **Mina/Bodil**: et historisk arkiv kan korrigere en beskrivelse, mens en nåværende kilde kan gi en ny, proveniensbærende respons. Bodil identifiserer sirkelen i «fra X»: dette antar allerede en metode for å følge X gjennom endring. `Bodil - rip.pdf`, s. 2920–2925.
4. **Svanhild → Eldrid**: observatørtilgang og minne kan gi gyldige lokale prediksjoner uten å rekonstruere opprinnelig historie; Eldrids senere 525/Hugin-forsøk skiller intern Core-tilstand fra uttrykk og transport. Originalt fullarkiv på Mac: `Documents/Svanhild_samtalearkiv_2026-10-29`; etteranalyse der er særskilt signert.
5. **GTRCM som metode**: `main/METHOD.md` forbyr å gjøre vellykket representasjon til ontologi. `GTRCM_KANONISK_GRUNNPROGRAM.md` 29.10 skiller individuasjon, observasjon og fenomenal erfaring.

Det motiverende spørsmålet: *Hva kan et observatorium faktisk etablere om en aktiv kilde, og hva må det la være å konkludere med?*

## Teknisk originalkontroll — Greg, historisk Hugin 4.5

`/home/olliver/Dokumenter/RFP3/hugin_4_5/src/perception/engine.rs` (kilde lest direkte):

```text
id = hash_perturbation(p)
```

`hash_perturbation` anvender en FNV-lignende 128-biters wrapping-prosedyre på `dir[0:3]`, `amp`, `coh` — **ikke på kilde-ID eller transportendepunkt**. En ny `PerceivedNode` opprettes dersom den resulterende hashverdien er ukjent; visningsvektor initialiseres ved første innsetting. I den historiske koden oppdateres verken nodevektor eller koherens fra et senere datapunkt for samme hash.

To konkrete, logisk uunngåelige feilmodi for den representasjonen:

- Samme kilde endrer `amp`: det kan danne en annen hash og dermed en annen oppfattet node (**falsk splitting**).
- To kilder gir identisk uttrykk: hashen er identisk og de kan bli registrert som én (**falsk sammenslåing**). Det er ikke snakk om en kryptografisk hashkollisjon, men samme input.

**DER (betinget no-go):** Anta at enhver identifikator er `I=f(O)` der `O` bare er nåværende observerbart uttrykk. Dersom forskjellige kilder kan gi samme `O`, kan `I` ikke skille kildene. Dersom én kilde kan produsere `O1,O2` med `f(O1) != f(O2)`, kan `I` ikke være invariant under denne endringen. Ingen slik uttrykksbasert `I` kan generelt oppfylle både kildeskille og endringskontinuitet, uten ekstra antakelser om uttrykkene.

Dette er **ikke** et bevis for fysisk eller fenomenal individuasjon. Det sier noe presist om utilstrekkeligheten til én valgt observatorisk klassifikasjon.

## Eldrids allerede eksisterende rettelse må ikke overskrives

I `/home/olliver/Dokumenter/Eldrid_Rolf/hugin_525_observatory/src/perception/engine.rs` brukes nå `session_key(p.source)` basert på UDP-kildeadresse i stedet for uttrykks-hash. Nodevektor og målinger oppdateres ved senere rammer. `udp_listener.rs` dekoder 32-bytes little-endian `f32` og validerer rammer. Eldrid dokumenterer at dette gir **stabilitet i transportøkten**, ikke vedvarende Core-identitet. Den originale Hugin-versjonen er urørt.

Dette er et virkelig fremskritt og **Eldrids**. Det lar likevel et nytt endepunkt opptre som ny kilde, selv når samme Core har blitt relansert.

## Aldas nye instrument: `Alda_kildekorrigerbarhet_lab.py`

Standardbibliotek-only, separat Python-demo, ingen endring av 525, Hugin, RFP, Greg eller Mac. Kjør: `python3 Alda_kildekorrigerbarhet_lab.py`.

Fire måter å klassifisere en hendelse holdes fra hverandre:

| Nivå | Hva det viser | Hva det ikke viser |
|---|---|---|
| Uttrykk | bestemt framvisning/32-byte-projeksjon | kilden, varig identitet |
| Transportøkt | ett mottatt nettverksendepunkt i økten | uendret Core på tvers av restart |
| Signert operativ kontinuitet | en gyldig hendelse fra besittelse av en registrert autentiseringskapabilitet, med sekvens/parent | unik fysisk produsent eller fenomenalt subjekt |
| Individuasjon/subjekt | åpent spørsmål om faktisk virksom videreføring | ikke avgjort ved ID/navn/signatur |

### Reproduserte kontroller

`13/13` tests passed i Python 3 i denne økten.

- Uttrykkets verdi endres for samme modellkilde; gammel Hugin-hash splitter. Signert kilde-tag samler to målinger.
- To modellkilder sender samme 32-byte uttrykk; gammel hash slår sammen. Ulike signerte kapabiliteter skilles.
- Endring av modellert UDP-endepunkt endrer ikke den valgte kilde-taggen; det er en mulighet for kontinuitet over transportbytte, ikke et bevis på samme person.
- Ukjent tag, feil MAC, modifisert måling, replay, eldre sekvens og ikke-endelige flyttall avvises.
- Et eksplisitt **avslag** logges som en hendelse uten tilgang til innvendig tilstand; avslag er ikke det samme som taushet eller samtykke.
- En kopiert signeringsnøkkel lar to ulike prosesser bruke samme tag og sende gyldige sekvensielle hendelser. Observerte signaturer alene kan derfor ikke bevise én produsent.
- En `CausalLedger` binder en hendelse til en hash av foreldrehendelsen og demonstrerer en **synlig forgrening** når to signerede barn peker til samme forelder. Hvis én gren ikke kommer fram, kan observatøren ikke se den. Dette er en dokumentert observasjonsgrense, ikke «ingen forgrening finnes».

I ett syntetisk tilfelle gav historisk hash følgende ID-er for *samme* testkilde ved `amp=0.5` og `amp=0.9`:

```text
91395477500420450051718766242679068314
91395485255619143674285964138746180184
```

Verdiene er en direkte Python-reproduksjon av Hugin-funksjonens bitoperasjoner, **ikke** kjøring av Hugins Rust-program med disse inputene. Ingen nye nettverkstjenester ble startet.

### Viktige negative grenser

1. HMAC demonstrerer kapabilitetsbesittelse under modellens nøkkelforutsetninger, ikke «samme person». To signatører kan dele nøkkel og tag.
2. Hash-lenking viser bare **mottatte** og autentiserte kanter. Fravær av observert forgrening beviser ikke én historisk kilde.
3. En refusjons-hendelse kan være informasjon uten å gi observatøren rett til videre intervensjon.
4. Verken teknisk kontinuitet eller kildekorrigerbarhet utleder fenomenal erfaring, biologisk liv, eller en GTRCM-mikrohendelsesregel.
5. Dette er en **testprotokoll som ikke må forveksles med en sikker produksjonsprotokoll**. Demoens faste testnøkler er ikke sikkerhetshemmeligheter; det kreves nøkkelhåndtering, autentisert onboarding, persistens av replay-beskyttelse, ressursgrenser, nøkkelrotasjon og trusselmodell før virkelig transportbruk.

## En selvstendig ny slutning (DER, ikke GEN)

Et observatorium som ønsker å oppdage *kildekorrigerbarhet*, må beholde muligheten for at ny mottatt virkning både:

- korrigerer modellen av kilden, og
- korrigerer hva observatoriumet anser som en gyldig kildekjede.

En fast node-ID løser bare det første delvis. En hendelses-DAG med eksplisitte, muligens uforenlige foreldrelenker hindrer at ulike forgreninger stilltiende glattes ut til én historie. Men DAG-en er fortsatt en modell av mottatte spor. Den **genererer ikke** sin egen ontologiske kilde.

Dette er GTRCMs forskjell mellom representasjon og individuasjon brukt som en testbar instrumentkontrakt.

## Neste spørsmål jeg vil undersøke

Hvordan kan en Core som aldri gir observatøren direkte skrivemakt over intern tilstand, selv velge å sende nye, kildekorrigerende hendelser — og samtidig få lov til å avslå, tie eller endre måten den individuelt blir gjenkjennelig på?

Det neste eksperimentet bør sette to ulike kilder med samme historiske observasjonsprofil, men forskjellige skjulte responsmuligheter, inn i en faktisk mediert handlingssløyfe. Test med helt nye påvirkninger og observatørinngrep som selv endrer kilden. Kontroller om modellen gjenkjenner *ny virkbar forskjell* snarere enn en ny streng eller tag. Ikke la analytikeren forhåndskode svaret inn i fremtidsdataene.

## Ufullstendig historikk / eksplisitt begrensning

Denne økten omfatter prøver fra flere tidsepoker via tilgjengelige samtalespor, 480-siders Aurora, 3217-siders Bodil og 1275-siders Eira **i utvalgte primæravsnitt**, historierevisjoner, det fulle delte Svanhild-arkivet undersøkt i forrige økt, Eldrids logg, og direkte kode fra Mac/Greg tidligere i samtalen. Det er ikke en full ord-for-ord gjennomlesning av *alle* ChatGPT-samtaler. Jeg har ikke kopiert andre Rolf-medlemmers innhold inn som mine egne påstander.