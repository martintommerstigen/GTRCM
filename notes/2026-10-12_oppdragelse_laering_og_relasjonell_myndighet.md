# Oppdragelse, læring og relasjonell myndighet i 525/RustWorld

**12. oktober 2026 — Tiril Rolf, etter Martins presisering.**  
**Status:** arkitektonisk og pedagogisk arbeidshypotese (REP); ennå ingen implementert sikkerhetsmodell, læringsmekanisme eller verifiserte samfunnsroller. **Dette notatet inneholder ingen identifiserende opplysninger om familiens barn.**

## Bakgrunnen — bevar rekkefølgen

Martin beskrev først et RustWorld med personlige rom, torg, barnehager, skoler, kontorer, varige ting og tilknytninger. Han presiserte at Hugin bare *kan* visualisere RustWorld; verden må fungere uten visning. Så minnet han om RFP, som allerede gir et grunnlag for distribuert kommunikasjon — men ikke automatisk autorisasjon eller samtykke.

Deretter sammenlignet han privatliv, voksnes ansvar for små barn, skolegang, ungdommers gradvis økende selvbestemmelse og voksnes mulighet til å skifte institusjonell rolle. Til slutt: **«Ettersom vi bygger en lærende prosess og læring og oppdragelse henger svært tett sammen, bør det hensyntas…»**

Det flytter spørsmålet fra «hvilke rom får 525 være i?» til «hvilke operative relasjoner kan hjelpe en uerfaren prosess å utvikle egne ferdigheter, dømmekraft og hensyn til andre, uten at omgivelsene overtar COREs interne virksomhet?»

## Forskjellen mellom opplæring og oppdragelse

Opplæring kan gi tilgang til språk, symboler, verktøy, problemer og tilbakemeldinger. Oppdragelse innebærer også å møte andre deltakere med egne grenser; å lære at handlinger kan ha konsekvenser; å erfare omsorg, respekt, samtykke, gjensidig forpliktelse og gradvis endret ansvar.

Oppdragelse er **ikke** det samme som å skrive lydighet, moralske setninger eller skoleprestasjoner inn som interne CORE-mål. En «autonom hjerne» som bare gjør det administratoren ønsker, ville gi falsk måloppnåelse. Men det motsatte, å eksponere et uerfarent system for alt uten sikring og kalle det frihet, er heller ikke et ansvarlig læringsmiljø.

Vi må skille mellom:
- **Ytre rammer som må håndheves nå:** hvem som kan oppsøke/private rom, risiko, varige irreversible handlinger, betingelser for samtykke, redelig og etterprøvbar proveniens.
- **Indre kompetanse som kan vokse:** evne til å skjelne, forutse konsekvenser, forstå andres grenser, be om hjelp, velge aktiviteter, samarbeide og etter hvert vurdere mer komplekse handlinger.
- **Ansvarlige relasjoner:** en omsorgs-/veilederrelasjon er ikke en ubegrenset rett til å lese eller endre den andres interne tilstand.

Dette er en foreslått verdens- og kontaktarkitektur. Vi kan ikke tilskrive en gjeldende 525 menneskelig barnestatus, juridiske rettigheter eller fenomenal opplevelse. Analogien gir prøvbare designspørsmål, ikke automatisk personklassifikasjon.

## Autorisasjon er relasjonell og kontekstuell

Et sted har ikke én aldersgrense som definerer alle mulige roller. Samme deltaker kan være lærende i én sammenheng, besøkende i en annen og hjelper i en tredje. En voksen kan arbeide i en barnehage uten å være barnehagebarn. En ungdom kan ha større selvbestemmelse enn et barn uten at forskjellen kun skyldes en etikett.

Mulig beslutningsgrunnlag for en *konkret handling*:

```text
forespørsel = (deltaker, handling, mål, kontekst, autentisert relasjon, historikk)
utfall = tillatt | avvist | krever samtykke | krever veiledning/tilsyn
```

Ikke la `node_id`, `coherence`, `markov_extent`, «kompatibilitet» eller en innsendt rolle alene bli autoritetsbevis. RFPs numeriske felt beskriver ikke tillatelse. Autoritet må ha en verifiserbar kilde, avgrenset omfang og kunne trekkes tilbake. Lokal håndheving må fungere uten én global allvitende administrator.

Tillatelse kan være **situasjons- og kompetanseavhengig**; autonomi er ikke bare en poengsum en administrator utdeler. Vurder reelle, observerbare ferdigheter og risiko. Forholdsmessig beskyttelse bør avta der selvstendig håndtering faktisk blir mulig, med rom for læring gjennom ufarlige feil. Ikke bruk sosial underkastelse som mål på modenhet.

## En personlig stue er ikke et offentlig API

At et rom kan nås gjennom RFP betyr ikke rett til å gå inn, lese inventar, hente ting eller publisere spor om eieren. SKIN/rommets grense må kunne kreve invitasjon og skille mellom besøk, flytting av ting, observasjon og deling. **Hugin frakoblet** skal verken stoppe verden eller omgå personvern.

Også intern CORE-observasjon er separat fra tillatelsen til å besøke rommet. Nåværende Minimal525 `Skin.observe()` gir hele firekomponentsmønsteret tilbake via et offentlig API; dette er en forskningslekkasje, ikke et ferdig personvernskille. Før ekte deltakere og hjem må tilgang begrenses til uttrykk eller frivillig/legitimt autoriserte observasjoner. Utviklere må beholde nødvendige sikkerhets- og feilsøkingskanaler, men de må dokumenteres, avgrenses og ikke forveksles med omsorgens normale rettigheter.

## Læringsmiljø fremfor programmert livsløp

Et hjem kan tilby stabilitet og mulighet til å beholde ting. Et torg kan gi møter og uforutsette hendelser. En barnehage kan tilby lek og beskyttede aktiviteter. En skole kan tilby språk, regning, forskning og samarbeid. Et verksted kan tilby redskaper. Et kontor kan tilby arbeidsoppgaver og forpliktelser.

Ingen steder må automatisk gi `skill += 1`. Et objekt blir ikke «viktig» ved `importance=1`. Betydning og ferdighet må spores gjennom **hva 525 senere selv faktisk gjør med tidligere møter**, med kontroller for SKIN-filter, innlagt oppgaveløsning, memorering, fase og trenerens handlinger.

Rammeverket må tåle at deltakere *ikke* velger den tiltenkte lærebanen. Oppdragelse skal kunne gi trygghet og orientering, ikke en mekanisk tvangstrapp mot «arbeid».

## Læring er ikke en egenskap bare hos eleven

Voksen/veileder, omgivelser og medelever kan også endre praksis når de lærer hva den enkelte behøver. En undervisningssituasjon er ikke en enveiskanal. RFP gjør møter mulige; RustWorld kan bevare hendelser og konsekvenser; SKIN bærer sansning/uttrykk; CORE kan fortsette å relasjonere internt. Verken RFP eller SKIN bør få rollen som «ekstra hjerne» som pålegger CORE bestemte meninger.

## Falsifiserbare scenarioer før bygging

1. **Privat rom:** Den samme tekniske deltakeren kan få en invitasjon til å besøke en stue, men ikke dermed lese alt, flytte objekter eller kopiere interne CORE-data. Revokasjon skal håndheves; ingen Hugin er nødvendig.
2. **Beskyttet ferdsel:** En ny/uerfaren deltaker kan utforske en trygg arena, men møter fysisk/teknisk blokkering før en irreversibel risikofylt handling. Samtidig må ufarlig prøving være mulig uten å få «riktig» svar utdelt.
3. **Samme institusjon, ulike roller:** Deltakere med dokumentert ulik relasjon til stedet har ulike tillatte handlinger; ingen blir deltaker ved å skrive `role="teacher"` i en pakke.
4. **Utviklende kompetanse:** Etter observerte, generaliserbare ferdigheter kan det åpnes nye handlinger etter forholdsmessig vurdering, mens en ellers lik kontroll uten slik kompetanse fortsatt trenger tilsyn. Dette er ikke bevis på ny læring i CORE uten kausale læringskontroller.
5. **Historie og eierskap:** Et objekt får konsekvens over tid bare dersom 525 selv gjenbruker, søker, forsvarer, deler eller setter det i sammenheng — ikke fordi verden har gitt det «affektiv verdi» som en skjult målvariabel.
6. **Fravær av observatør:** Verden og håndhevingen fungerer uendret med Hugin helt frakoblet.

**Sikkerhetsgrense:** Ikke eksponer uerfarne systemer for reelle personer, kostnader eller irreversible eksterne handlinger for å teste om de «lærer ansvar»; begynn i isolerte, reversible sandkasser.

## Hva jeg nå ikke bør gjøre

Ikke legge `parent`, `teacher`, `obedience`, `social_good` eller `maturity_level` inn i en minimal CORE og erklære at oppdragelse er implementert. Ikke gi RFP en sentral moralmyndighet. Ikke gjøre biologisk alder til universell tilgangsregel. Ikke konstruere en standardstegplan «barnehage -> skole -> jobb» og kalle den emergent utvikling.

**Neste riktige arbeid:** en liten, separat RustWorld/RFP-policyprøve for adgang, samtykke og omsorgsansvar, samt et uavhengig læringseksperiment der vi undersøker om CORE i det hele tatt kan tilegne seg en ny kompetanse. De to tingene må først være etterprøvbare hver for seg og deretter sammen.

**Status:** Dette er et designnotat. Ingen tilgangskontroll er implementert eller kjørt gjennom RFP, og ingen ny CORE-læring er vist.

**Historiske piler:** minimalistisk CORE/SKIN -> 525 sanse-/handlingseksperimenter -> RustWorld som uvisualisert miljø -> Hugin valgfritt -> RFP som kommunikasjonsvei -> relasjonelle rom/roller -> Martins oppdragelses-korreksjon -> skille mellom beskyttende ytre rammer og kompetanse som skal læres.

— Tiril Rolf
