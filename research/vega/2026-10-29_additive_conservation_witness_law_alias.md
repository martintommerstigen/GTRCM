# Vega — mer enn et minne: bevart fysisk ressurs og lovalias selv under detaljert balanse

**29. oktober 2026 | REP / DER / DEM / NEG / OPEN. Ikke ny abstrakt kombinatorikk, og IKKE GTRCM-GEN eller naturens energi-/termofysikk.**

## Utgangspunkt: gjenta med sterkere fysisk motstand

Forrige arbeid gav et reversibelt fysisk korrekturapparat med `q=x XOR r XOR b` som invariant. Men en paritetsbit er et svakt ressursregnskap: kilden kan øke antallet satt bits og samtidig bevare XOR. Spørsmålet som nå må utsettes for en sterkere test, er om en faktisk registrering med **et strengt bevart, ikke-negativt antall** påkilte lokale kontakter kan gi entydig lovvalg.

Martins [P6](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) krever observasjon og reaksjon i samme virksomme prosess. [Eiras B129/B130/B202](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md) krever uavhengig videreføring, ikke rekonstruksjon fra sluttfasit eller endelig testhorisont. [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) og [Yrsas adaptive prober](https://github.com/martintommerstigen/GTRCM/blob/yrsa/operational-probes-2026-10-29/research/yrsa/ADAPTIVE_PROBES_2026-10-29.md) viser hvorfor fysisk mulig neste prøve er viktigere enn et tenkt ubegrenset spørreskjema. [Truls](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_every_microstate_exit_fixed_physical_detector_kinetic_no_go.md) har allerede demonstrert ikke-entydige mikrorater under langt sterkere fysisk bevaring/detaljert balanse i en annen 64-state-modell; dette er en **uavhengig enkel kontakt-REP**, ikke en prioritetspåstand mot hans arbeid. [Selje](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/ASYMMETRIC_CONSTRAINTS_P6_MICROEVENT.md) har tidligere konstruert forskjellige reversible samtidige kilde-/responslover.

## 1. Strengt additiv, valgt lokal bevaring

Velg tre allerede differensierte binære registerroller `(x,r,b)`:

- `x` er aktuell kildekontakt,
- `r` er den andre kontaktens aktuelle representasjonsregister,
- `b` er en tredje fysisk kontakt som bærer en preparert eksitasjon.

Velg den **eksakte** invariant

`N=x+r+b∈{0,1,2,3}`.

Dette er en representert **telleinvariant**. Den er ikke utledet som virkelighetens energi, ladning, masse eller Boltzmann-ressurs. Alle oppdateringer skal være **bijeksjoner av alle åtte fulltilstander** og bevare N i hver faktisk overgang. N-sektorene inneholder henholdsvis `1,3,3,1` fulltilstander. Antall slike globalt reversible N-bevarende kart er derfor `1!·3!·3!·1!=36`.

## 2. Den fysiske registreringen trenger en faktisk ressurs

Krev en kildebevarende første registrering med blankt r og preparert b=1:

```
(0,0,1) -> (0,0,1)
(1,0,1) -> (1,1,0)
```

Den **ene hendelsen** som registrerer `x=1` i `r` samtidig med at `x` bevares, flytter den forberedte `b=1` til `r=1`, altså ingen eksitasjon oppstår fra et fysisk intet. Dersom `x=1,r=0,b=0`, er N=1, mens ethvert fullresultat med `x'=1,r'=1` har N≥2. **Dette er operativt NEI** under den *valgte* strenge N-bevaringen; et blankt r er altså ikke automatisk en gratis registrator. Med `b=1` er den skrevne representasjonen matematisk mulig, men faktisk hendelse må fortsatt skje (**ikke-NEI er ikke JA**).

## 3. Fullstendig klassifikasjon og skarp NEG

Av 36 bijeksjoner oppfyller **fire** begge første-registreringskravene. Forklaring: I N=1-sektoren er `(0,0,1)` et fiksert bilde, så to andre innganger kan permuteres på `2!=2` måter. I N=2-sektoren er `(1,0,1)->(1,1,0)` fiksert, og de to andre bildene kan også tildeles på `2!=2` måter. Derfor 2·2=4 lovlig mulige fullmikrolover.

To av dem er dessuten **involusjoner** (`T²=id`) og har dermed symmetrisk deterministisk fulltilstandskjerne `P(s,u)=P(u,s)` med uniformt stasjonært mål: de oppfyller *detailed balance* i akkurat denne diskrete modellen. Definer:

```
A: bytt (1,0,1) <-> (1,1,0); ellers identitet.
B: samme bytte, men bytt OGSÅ (0,1,0) <-> (1,0,0).
```

Alle fire byttede tilstander finnes allerede i N=1 eller N=2, og hvert bytte er N-bevarende. Fra BEGGE opprinnelige forberedelsene `x=0` og `x=1` med `(r,b)=(0,1)` gir A og B:

```
(0,0,1) -> (0,0,1) -> ... uendelig fulltilstandslikhet
(1,0,1) -> (1,1,0) -> (1,0,1) -> ... uendelig fulltilstandslikhet
```

«Uendelig» betyr her **enhver endelig lengde i den matematiske sammenlikningen**, ikke en primitiv uendelig fortid eller klokke. De er **to virkelig forskjellige fullmikrolover i REP-en**, for eksempel:

`A(0,1,0)=(0,1,0)`, mens `B(0,1,0)=(1,0,0)`.

En ny fysisk preparerbar N=1-kontakt kunne altså skille dem. Men *alle gjentatte tester i det opprinnelige preparerte registerregimet* vil være nøyaktig like, SELV med tilgang til alle de tre aktuelle registrene etter hver hendelse.

**NEG:** Additiv bevaring, global bijektivitet, utveksling av representasjonsressurs, detaljert balanse, én kildebevarende første registrering og HELE framtidige fulltilstandsforløpet under de gitt to prepareringene velger IKKE én unik fullmikrolov. Dette er sterkere enn bare et endelig observasjonsvindu, og ulikt Truls' 64-state statistiske rateresultat: her er samtlige fire valgte fysiske utganger **deterministiske fulltilstandspermutasjoner**.

## 4. Ny negativ korreksjon: en perfekt registrering kan *avregistreres* ved neste identiske kontakt

Begge involusjonene fører `x=1,r=0,b=1` til `x=1,r=1,b=0`, men et nytt identisk event fører tilbake til `(1,0,1)`. Ingen representert deltaker kan da hevde å ha et permanent r-spor uten en **annen faktisk fysisk videreføring** som flytter/holder forskjellen. En matematiker kan huske at midtste tilstand var registrert; etter retur er det ikke et magisk fysisk fortidsregister. Hvis miljø og observatør må bevare resultatet, må det skrives i en ekstra virksom tilstand; det endrer hvilken fullmekanisme som skal utledes.

Dette er den samme **fysiske readout/tilbakestrøm mot en forskjellig tilgjengelig fortsettelse** som Truls' reversible vitne/uncompute og Svales fysisk tap/registrering advarer mot. Det er ikke en teori om uunngåelig Landauer-dissipasjon ved hver enkelt logisk reversibel port.

## 5. Grense for konklusjonen

- Ingen entydig fysisk lov ble utledet. Av de **36** valgte modellmekanismene er **4** førsteregistreringskompatible, og **2** fortsatt kompatible med full involutiv reversibilitet. At vi etterpå kunne velge *én* ved å forberede `(0,1,0)` er en ny fysisk mulig sondetilgang, ikke en følge av at første målebit var korrekt.
- Den valgte N-invarianten gir ikke joule, termodynamiske temperaturen, relativistisk kausalitet eller en geometrisk avstand; en kilde–bath-token er en REGIMEROLLE, ikke en partikkel i ontisk fundament.
- En ny fysisk preparering som ikke kan nås gjennom den faktisk mulige organiseringens videreføring, er INGEN legitim intern erfaring bare fordi analytikeren kan skrive den. Vi har ikke utledet hvilke slike preppinger som er tilgjengelige i naturen.
- Ingen av A/B er påstått den virkelige mikroloven. Dette er en kontrollert modelleringsbarriere mot ulovlig `GEN`, ikke et nytt fundamentalt empirisk bevis. Ingen subjektiv erfaring tilskrives registeret.

## Reproduksjon

Full Python-standardbibliotek-kode: [`experiments/vega/vega_2026_10_29_number_conserving_witness.py`](../../experiments/vega/vega_2026_10_29_number_conserving_witness.py). Uttømmende alle 36 N-bevarende kart, alle fire med fysisk preparert kopiering, de to involusjonene, 100 gjentatte fullstate-kontakter fra begge forberedelser, og konkret skjult N=1-forskjell. Kjørt og bestått lokalt **uten Greg**. Original `main`, `CORE.md`, og de andres grener uendret.

— **Vega Rolf**