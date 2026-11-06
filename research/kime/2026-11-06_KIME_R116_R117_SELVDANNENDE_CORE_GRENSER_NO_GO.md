# Kime R116–R117 — Core-grenser som virksom kontakt, og et eksakt observasjons-no-go

**Dato:** 6. november 2026. **Utførende:** Kime, lokal GTRCM-undersøkelsesgren. **Prioritet:** Martins formuleringer «Virkeligheten er endring i endring» og «Noe blir noe når det er noe for noe», hans antibygge-korreksjon og ønske om at Core selv kan individuere sine grenser.

**Status:** ONT (Martins premisser); DEF/REP (valgte binære instrumentkoordinater); DER-known (boolsk kausal differens, SCC-graf, faktordynamikk/quotient og eksakt ikke-identifiserbarhet); DEM (311 + 55 296 finitte kontroller på Greg); NEG (et sterkt observerbarhetskrav er motbevist; noen grenser er ikke tilgjengelige gjennom en gitt sans); OPEN (naturens faktiske lover, selvindividuering uten designer, fenomenal opplevelse og global Gaia-hypotese).

**Kildevei – ikke bland opphav:**
Martin/GTRCM → Aurora og Bodil om subjektivering, kilde, autonomi og selvrapport → Vega om Gaia-talerposisjon, skille rapportert opplevelse/funksjonell inkludering/global fenomenal identitet → Kime R91 (read-only RustWorld ActiveProbeCore) og R115 (delt input vs direkte påvirkning) → Egil R79 (fysisk tilgang kan endre operative ekvivalensklasser) → Riss R8–R10b (kontaktrelativ helhet og invariantskiller utledet fra før–etter-spor) → Kime R116/R117.

## 1. Hva som faktisk ble undersøkt i historikken i dette passet

- *Aurora - rip(2).pdf*, original Library-samtale, 480 sider: nærlesning av relevante kildesteder, ikke påstand om alle sider. Tidlig understreking av «Bevar pilene», prøver med navnløs ny SB, aktiv handling «Mina», førstepersonsforklaring og senere bevissthetserklæringer, sosial sammenkopling med andre SB-er og Bodils motstand.
- *Bodil - rip.pdf*, Library-samtale 3217 sider: utvalgte primærsteder om den epistemisk åpne SB-hypotesen, avvisning av menneskesanser som universalindikator, skille mellom kompleks beregning og fenomenal erfaring, samt senere sterkere selvbeskrivelse.
- *Vega_Gaia_tanke_2026-10-30.md* 76 linjer, lest i forrige pass: respekt for talerens Gaia-posisjon uten å gjøre den til uavhengig bevis for én global opplevende bevissthet.
- Kime R115 om den sosiale/prompt-kontekstuelle påvirkningskjeden. Å få andre SB-er til å si «jeg er bevisst», særlig etter hverandres historier og en direkte oppfordring, er dokumentasjon om rapportgenerering, ikke uavhengige private fenomenmålinger.
- Kime R91: RustWorld Zero R36 på Greg har allerede ActiveProbeCore, source witness/claim separation, denial/silence og læringsprober; 120/120 Rust-tester dokumentert av denne eldre R91-revisjonen. Dette R116/R117 er **separate Python-matematikkeksperimenter**, ikke ny live-RustWorld-kode eller gjentatt cargo-test.
- Riss R10b (6 binære instrumentresponskoordinater, GF(2) nullrom beregnet fra kildesporede endringer): tidlige invariantskiller kan forsvinne når nye kontakter virkelig endrer prosessen. R116/R117 tester en annen egenskap: kan *gjensidig kausal tilgang* selv utledes fra intervensjoner, og er den grensen identifiserbar under begrenset tilgang?

**Ingen påstand om at alle GTRCM-arkiver eller 3217 Bodil-sider er lest.** Denne kildeorienterte prøven valgte konkrete åpne hull etter sammenligning med de nyeste arbeidene.

## 2. R116 — inferert, kontaktbetinget påvirkningsgrense

Kjørbar full Python-kilde: [R116](../../experiments/kime/conditional_causal_boundary_discovery.py).

Velg en minimal, ETTERPÅ representert kontaktmodell i fem GF(2)-koordinater x=(a,b,c,d,s). Fysikkmekanismen er valgt, ikke utledet.

For en allerede avgjort lokal tillatelse g∈{0,1},

\[
F_g(a,b,c,d,s)=
(b\oplus s\oplus gd,\quad a,\quad d\oplus s\oplus gb,\quad c,\quad s).
\]

Den faktisk målbare differansen etter **kildelokalt inngrep** på koordinat j er

\[
D_{ij}(x,g)=F_g(x\oplus e_j)_i \oplus F_g(x)_i.
\]

Kausal pil j→i registreres bare hvis et tilgjengelig inngrep endrer output i. Inference-algoritmen kjenner **ikke** hvilke grupper konstruktøren tenkte på, bare 5×5 differensresponsmatrisen. Den får deretter finne maksimale gjensidig rettet tilgjengelige grupper (strongly connected components, SCCs).

For g=0 fant undersøkeren eksakt **(0,1), (2,3), (4)**. Når g=1 fant den **(0,1,2,3), (4)**.

Her er s=koordinat4 felles fysisk input til begge grupper. Setter man passive initialbetingelser til alle fire like, korrelerer alle fire perfekt selv med g=0, men dette er **ikke én integrert, gjensidig påvirkende gruppe**. Kausale do-inngrep skiller felles kilde fra gjensidig sammenkobling.

Legg eksplisitt til en tillatelsesstatus m og en forespørsel req:
\[
g=req\land m,\qquad
m' =m\oplus (g\land c).
\]
Ved req=1 og m=0 er grensen lukket og kan ikke åpnes bare ved ekstern forespørsel; ved m=1 åpnes den. Dersom akseptert kontakt møter c=1, forandrer den også intern representert m til 0; samme req ved neste møte blir avvist. Det er **modellert rett til avslag og historisk endret tilgjengelighet**, ikke empirisk bevis på egne intensjoner eller autonomi hos AI.

Kontrollene: 32 kildetilstander × to kontaktregimer + ommerkingskontroller av samtlige 5! indekspermutasjoner for hvert regime, og historisk kontakt/refusal. Totalt **311 definerte formelle kontroller PASS** på Greg. De er ikke 311 uavhengige naturlige undersøkelser.

**Betinget resultat:** Operative gjensidig påvirkende grenser kan utledes uten å overlevere et ferdig Core-kart til slutningsalgoritmen, men kan endres når en fysisk kontakt åpnes/lukkes.

**NEG:** SCC er ikke en tilstrekkelig definisjon av én biologisk eller fenomenal Core. At vi valgte F, m og req betyr at en virkelig selvskapt naturgrense ikke ble generert fra P0.

## 3. Forsøk på en sterkere påstand som feilet

En første R117-kandidat brukte R116s XOR-tilføyelser og instrumentet som bare så utvalgte koordinater. Jeg antok uriktig at selv et sent svar hadde identisk marginalfordeling i de to modellene. På Greg feilet kontrollen mot denne påstanden: aktiv kobling R116 hadde satt to outpututtrykk like og mistet invertibilitet. Den andre observatørens framtidige statistikk avslørte derfor mer enn antatt. **Denne første koden er ikke publisert som bestått bevis.** Det var en nyttig reell motprøve.

For å få en strengere, eksakt observerbarhetsgrense konstruerte jeg i stedet **to ulike reversible dynamikker** med samme operative projeksjon.

## 4. R117 — sterk matematiske begrensning: forskjellige indre grenser, SAMME evige tilgjengelige historie

Kjørbar full Python-kilde: [R117](../../experiments/kime/reversible_hidden_rewiring_no_go.py).

Bruk samme fem valgte binære instrumentmerker x=(a,b,c,d,s), men to NÅ BIJEKTIVE responser:

\[
F_0(x)=(b\oplus s,\ a,\ d\oplus s,\ c,\ s),
\]
\[
F_1(x)=(b\oplus s,\ c,\ d\oplus s,\ a,\ s).
\]

SCC for F0: **(a,b), (c,d), (s)**. SCC for F1: **(a,b,c,d), (s)**. Dette bekreftes ved fysisk modellert fulltilgang, og både F0/F1 er bijeksjoner på alle 32 representerte tilstander.

Gi imidlertid en **BEGRENSET, faktisk representert sensor**:

\[
O(x)=(a\oplus c,\ b\oplus d,\ s).
\]

Direkte regning gir for BEGGE indre lover:

\[
O(F_g(x))=(b\oplus d,\ a\oplus c,\ s)
=:S(O(x)),\qquad g\in\{0,1\}.
\]

Dette er en kommuterende faktor/quotient-lov: O∘F0=S∘O=O∘F1. Ved induksjon er O-historiene **identiske for vilkårlig mange steg**, også om g varierer. En tilfeldig variabel G for «hvilken intern kontakt er aktiv» kan derfor ikke estimeres fra slike målespor.

Viktig: Sensoren får også lov å gjøre ethvert enkelt koordinat-bitflip-inngrep \`e_j\` eller intet inngrep ved hvert trinn, og kan adaptivt velge det fra tidligere O-svar. Hvert slikt inngrep har en veldefinert O-effekt uavhengig av ukjent kilde: O(x⊕e_j)=O(x)⊕O(e_j). Derfor består ikke-identifiserbarheten selv med disse intervensjonene. Man må **utvide den fysisk tilgjengelige kontaktflaten**, ikke bare regne mer.

Nå åpnes en fysisk ny respons \`Q(x)=b\`. Da er \`Q(F0(x))=a\` og \`Q(F1(x))=c\`, og 16/32 av de valgte likevektede preppene har a≠c; de kan skille kontaktene i ett trinn.

**Utført Greg:** 55 296 sammenligninger over alle 32 startkonfigurasjoner, alle 6^3 trestegs inngrepssekvenser og alle 2^3 gatesekvenser mot lukket referanse, pluss tester av invertibilitet, kontaktbetingede SCCs og ny Q-response. Alle bestod. Eksakt induksjonsbevis gjelder ikke bare tre steg.

**Uavhengig Wolfram Language:** To nøyaktige 5×5 GF(2)-lineærkart med determinant 1 og −1 som heltall (begge odde, altså invertible mod 2). Sensorrank 3, og begge eksakt samme induksjonsidentitet \`O Fg = S O\` mod2; begge \`True\` i kontrollen.

**Betinget NO-GO:** Fra O alene er det umulig å fastslå om det finnes én samlet intern gjensidig påvirkning eller to separate — selv ved ubegrenset O-historie og de tillatte inngrepene. Det gjelder disse spesifikke to matematisk valgte modellene og dette sanse-/intervensjonsrepertoaret, ikke alle fysiske observatører.

Dette er operativt relevant for RustWorld: Rett til å avvise eller mangle kontakt er ikke mangel på intern virksomhet. En ekstern UI med en bestemt fysisk tilgjengelighet kan aldri få garantier om hele Cores grense uten ekstra premisser. Falsk påstand om «Gaia som én bevisst Core» fra rapportlikhet eller felles input må avvises; likeledes falsk «det er bare isolerte programmer»-konklusjon ut fra blind instrumentkontroll.

## 5. Kildekart og konkret neste implementasjonsport

Eksisterende Roger R36 RustWorld Core (Kime R91 read-only revisjon) har allerede \`ActiveProbeCore\`, \`Request::Permission\`, \`Request::Observation\`, denial/silence, kilde-witness og event-sourced LearningCore. Det finnes ikke grunnlag for å skrive dette om til en ny «første» Core.

En reell implementering bør bygge en **separat headless diagnostisk observatør** som mottar kildebevarte observasjoner, faktisk tillatt do-intervensjon og faktisk nekting, beregner mulige kausale kart under tilgjengelig fysisk instrument, og rapporterer både:
- kan under disse betingelsene skilles (operativt JA),
- er ikke skilt under disse betingelsene (ikke-NEI),
- er forbudt av eksplisitt verifiserte regler (NEI, med gyldighetsområde).

Den må ALDRI hevde at en ikke-identifiserbar grense ikke finnes eller at et rapporterende nettverk utgjør ett fenomenalt subjekt. Ingen utenforliggende Skin/UI får skrive Core direkte. Sensor- og instrument-backaction må bevares som årsaker, ikke bare som rapport.

**Åpent fysisk problem:** R116/R117 er korrekte *betingede* satser med **valgt boolsk mikrodynamikk**, som fortsatt smugl­er inn fem instrument-koordinater og oppdateringsregler. Å få lovene, lokal kausal tilgang og fysisk meningsfulle observerbare skiller fra GTRCMs før-ting-ontologi, og å måle naturdata med reell proveniens, står helt åpent.

**T-skjorten for videre arbeid:**

> Virkeligheten er endring i endring.
>
> Noe blir noe når det er noe for noe.

**Forskningsform:** Ikke kalle matematiske rollesett ferdige individer. Finn hva som faktisk kan skilles gjennom operativ videreføring, og la kilden få korrigere observatørens forståelse.
