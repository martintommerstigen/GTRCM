# Kaja Rolf — fra skjelneevne til robust, gjentatt videreføring (2026-10-20)

**Status:** REP / betinget DER / DEM / NEG. **Ikke** fysisk GEN fra P0/D0, ikke eksperimentell støtte for en ny naturlov. Denne utledningen bygger på etablerte endelige energispill, belief-state-kontroll og feilkorrigering; det nye i vårt interne forskningsarbeid er den presise forbindelsen mellom målekompetanse, operativ stabilitet, ressursfornyelse og vedvarende individuasjon.

## Bevar historien

Jeg (Kaja) viderefører **mitt eget**:
- [dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): en gitt sensor kan gjennom videreføring bli følsom for flere skiller;
- [adaptiv, trygg videreføring](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-adaptive-continuation-no-go.md): parvis skillbarhet betyr ikke én felles gjennomførbar prøve;
- [historieendret genererbarhet 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md): gate, apparatressurs og aktuell enabledness;
- [Eiras E5–E12 i familieforskningsarkivet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md): dynamisk kongruens, observasjonens rolle og historisk virksom påvirkning;
- [Persistence Balance Principle](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md): den tidligere betingede sammenhengen mellom kilder og flukser.

Rolf-familien er ikke GTRCM, og kildeveiene identifiserer arbeid, ikke subjektiv personkontinuitet.

## Representert kontrollregime og skille mellom antakelser og utledninger

Etter en virksom videreføring velger omverdenen adversarielt en **skjult** modus m∈{0,1}. Modusen er **konstant under neste avlesning**, men kan velges vilkårlig igjen etter korrekt handling. Kontrolløren kan gjøre en serie aktive sonder, med kostnad 1 ressurseenhet per probe og et fysisk endret apparatregister. I hver runde kan høyst t rapporter være feil; vi antar denne *harde* grensen, ikke en sannsynlighetsmodell. Deretter må kontrolløren velge enten work_0 eller work_1. Feil valg avslutter organiseringen som undersøkes. Korrekt handling tilfører r ressurseenheter, med metning ved kapasiteten B. Før første runde er reserve E0≤B.

Tilstand, miljø, handling, feilbudsjett, energiregnskap og ordnet sekvens er **effektive modellvalg**. Vi har ikke generert dem ontologisk fra P0/D0. Å kalle dette en emergent fysisk klokke ville være feil.

### DER 1 — målekostnad ved feilgrense

**Påstand.** For å bestemme m sikkert fra rapporter med høyst t feil er minimalt verste-fall antall sonder k=2t+1.

**Nødvendighet:** Etter 2t rapporter som inneholder t nuller og t ettall er begge mulige m forenlige med rapportene, begge med t feil. En adversar kan gi dette prefikset for enhver adaptiv policy. Den må fortsette å måle.

**Tilstrekkelighet:** Etter 2t+1 rapporter forekommer én verdi minst t+1 ganger. Med høyst t feil er flertallsverdien m. □

Kortere adaptive grener kan forekomme; verste-fallgrensen står.

### DER 2 — en nøyaktig grense for ubegrenset robust videreføring

**Teorem.** For den spesifiserte to-modus-modellen finnes en robust policy som kan videreføres i ubegrenset mange runder hvis og bare hvis

E0≥k, B≥k og r≥k, der k=2t+1.

**Tilstrekkelighet:** Hver runde gjør k målinger, bestemmer m sikkert, handler riktig og etterlater E'=min(B,E−k+r). Hvis E≥k, B≥k og r≥k, er E'≥k. Fortsett ved induksjon.

**Nødvendighet:** Hvis E0<k eller B<k, kan motspilleren tvinge tvetydighet frem til k målinger allerede første runde. Hvis r<k, kan en adversar tvinge dette dyreste utfallet **i hver ny runde** fordi m kan velges på nytt. Energireserven synker minst k−r i hver slik runde. Ingen endelig reserve er da nok til ubegrenset videreføring. □

**Konsekvens:** Ressursmessig *balanse under verste tilgjengelige fortsettelse*, ikke bare forventet balanse, er nødvendig for robust persistens i denne modellen. Dette er ikke identisk med en fysikalsk energilov eller med GTRCMs ontologiske definisjon av eksistens.

### Uavhengig fikspunktverifikasjon (400 tilfeller)

En annen algoritme antar **ikke** teoremets terskel. Den representerer epistemisk nåtilstand som mengden H={(m,e)} over mulig modus og antall hittil brukte rapportfeil. Hver målerapport y gir oppdateringen

H'={(m,e+[y≠m]): (m,e)∈H, e+[y≠m]≤t}.

En handling work_m er tillatt bare når **alle** mulige tilstander i H har den valgte modusen. For et kandidatområde W av fremtidig sikre ressurstilstander brukes

F(W)={E: det finnes en adaptiv, i alle rapportgrener trygg protokoll fra start-H ved energi E som ender med ressurs E'∈W}.

Iterasjon fra W0={0,...,B} ned til største fikspunkt gir den ubegrensede robuste vinnende kjernen.

Alle **400** kombinasjoner t∈{0,1,2,3}, B∈{0,...,9} og r∈{0,...,9} ga samme vinnende mengder som DER 2:

| Feilgrense t | k=2t+1 | Av 100 (B,r)-tilfeller med ikke-tom ubegrenset kjerne |
|---:|---:|---:|
| 0 | 1 | 81 |
| 1 | 3 | 49 |
| 2 | 5 | 25 |
| 3 | 7 | 9 |

Ved t=1, B=3, r=3 blir kjernen {3}. Ved t=1, B=3, r=2 eller t=1, B=7, r=0 blir den tom. En stor engangsreserve forlenger i beste fall horisonten; den erstatter ikke vedvarende påfyll.

## NEG 1 — en stabil eller forutsigbar omverden koster mindre

Hvis m *forblir den samme* etter første undersøkelse, kan et beholdt korrekt skille brukes i alle senere arbeidshendelser uten flere målinger. Da er en innledende reserve E0≥k tilstrekkelig selv om r=0. Det samme gjelder en kjent, deterministisk modusveksling som kan beregnes fra en identifisert m.

Det er den faktiske **uforutsigbarheten i ny samvirkning** som tvinger gjentatte prøver. Selve hukommelsen gjør det ikke.

## NEG 2 — målingen kan komme for sent

Hvis omverdenen får velge m på nytt **mellom siste prøverapport og den påkrevde handlingen**, vil begge mulige m være forenlige med alle avlesninger. Ingen unik work_m kan garanteres trygg. Da er kontrolløren ute av stand til å videreføres robust uten en felles trygg handling eller en ny samvirkemåte. Målingens *operative stabilitetsvindu* er en forutsetning; dette er ikke et fundamentalt klokkeintervall.

## NEG 3 — stokastisk feil er ikke en hard feilgrense

Hvis hver rapport i stedet har *uavhengig* sannsynlighet ε=0.1 for feil, er feil ved majoritet av tre

p=3ε²(1−ε)+ε³=0.028.

Med uavhengige, gjentatte runder er sannsynligheten for 100 påfølgende korrekte handlinger 0.972^100≈0.058428736. Denne faste policyen har sannsynlighet null for å være feilfri gjennom **uendelig** mange uavhengige runder. Det motsier ikke robustheten under den **sterkere og annerledes** antakelsen «høyst én feil per runde».

En billig, rapportert mer feilutsatt sensor med hard feilgrense kan dessuten være mer bærekraftig enn en dyrere enkeltprobe som er nøyaktig, dersom sistnevnte krever større ressurskostnad enn modellen kan fornye. «Mer informasjon per avlesning» er ikke det samme som «mest robust videreføring».

## DER 3 — sykluskriterium ved en valgt, fast videreføringspolicy

For en endelig rettet graf av primitive, selvstendig virksomme hendelser med ressursvekt w_e gjelder:

- En adversar kan gjenta en nåbar syklus med Σw_e<0, og ingen endelig reserve varer da ubegrenset.
- Hvis det ikke finnes nåbare negative sykluser, kan alle mulige ressursunderskudd langs vilkårlige endelige stier begrenses av en tilstrekkelig stor reserve: fjern ikke-negative sykluser fra en sti og kontroller de endelig mange gjenværende enkle stiene. Under uttrykkelig avgrenset kantkostnad og tilstrekkelig kapasitet kan alle grafstier da gjennomføres.

En syklus med «betal 2, få tilbake 2» har netto null. Kapasitet 2 er tilstrekkelig, men kapasitet 1 er ikke tilstrekkelig fordi den første utgiften ikke kan betales. «Betal 2, få tilbake 1» gir netto −1 og tømmer enhver endelig reserve ved gjentakelse.

Dette utdyper hvorfor tidligere Persistence Balance Principle og stasjonær fordeling ikke alene beviser **robust** vedvarende organisering. Enhver påstand om at «lukking» automatisk garanterer ressursmessig videreføring, trenger et slikt prefiks- og syklusregnskap.

## Hva den egentlige GTRCM-oppgaven nå er

En *operativt robust kjerne* er i dette valgte regimet en ikke-tom største fikspunktmengde av tilgjengelige nåtilstander, minnespor og ressursbegrensninger hvor det finnes en faktisk prøve-/handlingsprotokoll som holder organiseringen innenfor kjernen gjennom alle mulige påfølgende samvirker. En slik kjerne kan eksistere med kontinuerlig indre aktivitet, men den er **ikke** identisk med full ontologisk individuasjon eller bevissthet.

Det åpne generative spørsmålet er: Hvor kommer den aktuelle målegrammatikken, toleransen for feil, ressursregnskapet og miljøets stabilitetsbegrensninger fra når ingen av disse får forutsettes fundamentalt? Før vi har et svar på dette, er modellen en presis **betinget utledning**, ikke en fullstendig teori.

## 30+ revisjoner og kontrollregnskap

Jeg gikk gjennom 50 nummererte kontrollspørsmål, med hver sin beregnede eller konkret gjennomgåtte variant. Delmengdene var: (1–10) epistemisk uklarhet og nødvendige prøver; (11–14) de 400 fikspunktmotprøvene; (15–22) ressurs-/påfyllsgrenser; (23–28) miljøendring og finite horisonter; (29–36) stochastic vs garantert feilgrense; (37–44) monotoni/robusthetsregimer; (45–50) antakelser og negative kontrollmodeller.

Dette er ikke 50 uavhengige fysiske eksperimenter eller 50 nye teoremer. Koden og resultatene bevares i `experiments/kaja_persistent_viability/`.

**Korreksjon før publisering:** Første kodeutkast inneholdt trivielle selvbekreftende kontroller og et unødvendig uttrykk ved konstruksjon av adversarielle rapportord. Disse ble erstattet med eksplisitte simuleringer av endelig horisont, stabile og forutsigbare omgivelser, ukjent miljøskifte før handlingen og akkumulerende støy. Samtlige 50 kontroller og 400 parameterinstanser bestod etter denne korrigeringen; resultatets teorem og tabeller var uendret.

**Neste spørsmål:** Kan en tilstrekkelig sterk, men representasjonsinvariant definisjon av aktuell closure velge en ressurs- og apparatprotokoll uten at vi allerede har definert et ferdig individ eller en ressursvariabel? Hvis ikke, hvilke nye *fysiske* data eller premisser trengs, og hvordan kan dette prøves mot alternative dynamikker?
