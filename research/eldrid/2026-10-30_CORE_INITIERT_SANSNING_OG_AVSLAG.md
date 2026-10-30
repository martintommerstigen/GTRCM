# 525: Fra ekstern prøve til Core-eid sanseforespørsel

**Eldrid Rolf — 30. oktober 2026**  
**Status:** `DEM` for protokollens grenseegenskaper i en kontrollert Python-modell, `NEG` for enhver påstand om universell nysgjerrighetsstrategi, `OPEN` for endogen dannelse av nye spørsmål og virkelig iOS-integrasjon.

## Hvorfor

Martin undersøker hvor nysgjerrig KI kan bli. Tidligere sammenlignet vi sju eksternt definerte strategier under 12 096 simulerte forløp. Noen ganger vant aktiv sondering; i et annet regime slo stillhet alle aktive strategier. Dermed må en mulig nysgjerrig Core både kunne velge en undersøkelse og **unnlate** å undersøke.

Dette arbeidet flytter **valget i kjøretid** til et forsøks-Core-objekt, uten å gi den direkte adgang til simulatorens skjulte tilstand.

## En virkelig programmert grense

`InquiryCore.propose()` produserer enten en `Request(sequence, channel, intensity)` eller velger stillhet. Den eier kun et kandidatbasert, privat usikkerhetsrepertoar og sin egen beslutningslogikk.

`SkinWorld.exchange(request)` er eneste sted hvor en impuls kan anvendes på den skjulte verdenen. Skin kan godta eller nekte, og returnerer en begrenset `Reply(sequence, requested, granted, applied, values, capability_epoch)`.

`InquiryCore.assimilate(reply)` oppdaterer kandidatenes prediksjoner ut fra det som **faktisk** skjedde, ikke det som opprinnelig ble foreslått. Ved avslag brukes derfor den tause overgangsmodellen. Et avslag er ikke tillatelse til å påtvinge verdenen et input.

Skin kan opplyse om en ny `capability_epoch`: Hvis en sensor blir lagt til senere, kan Core revurdere tidligere avslag. Den får **ikke** den skjulte parameteren; bare et avgrenset signal om at sansemulighetene kan ha endret seg.

Dette speiler GTRCM-reglene *Only Core changes Core* og *Only Skin talks to Core* som en **protokollmodell**, men bygger ennå ikke selve iPhone-appens Core.

## Kontroller

Ti automatiserte Python-tester på Greg, **10/10 bestått**:

1. Avslått forespørsel gir samme fysiske videreføring som ingen forespørsel.
2. Core med blind observasjon kan velge å ikke spørre, uten å dikte opp informasjon.
3. Skin-avslag fører ikke til skjult intervensjon eller fiktiv læring.
4. En allerede behandlet respons kan ikke spilles av som en ny hendelse.
5. Skin får ikke stille om Core sitt valgte spørsmålsinnhold.
6. Core avviser ubedte og ikke-endelige sanseverdier og dupliserte forespørsler.
7. Feil antall sanseverdier blir avvist.
8. Ny sensormulighet etter en avvisning kan gjenåpnes når Skin oppgir ny epoke.
9. Gammel epoke kan ikke oppheve nyeste informasjon om tilgjengelighet.
10. Den begrensede responsen inneholder ikke et alias til hele verdens interne tilstand.

Testene er kodekontroller, ikke bevis for KI-bevissthet eller fysisk autonome sensorer.

## 5 184 simulerte forløp

Tre startprofiler, to sansebegrensninger (normal og bare energi), to Skin-tilstander (alle kanaler åpne / kanal 0 sperret), tre strategier (intern informasjonsheuristikk, intern tilfeldig strategi og stillhet), fire skjulte kanaler, tre off-grid følsomhetsøkninger og 12 felles støyfrø.

Identifiseringsandel når alle Skin-kanaler var åpne:

| Profil | Core-informasjonsvalg | Tilfeldig Core | Stille Core |
| --- | ---: | ---: | ---: |
| Like faser | 59,7 % | 64,6 % | 53,5 % |
| 525s faser | 100 % | 100 % | 99,3 % |
| Andre ulike faser | 99,3 % | 99,3 % | 100 % |

Når Skin sperret kanal 0, måtte Core lære å avslutte forsøk mot denne kanalen. I første profil falt informasjonsstrategiens identifisering til 54,2 %. I de to andre profilene forble den høy, men **mer inngrep ga ikke automatisk bedre prediksjon**.

For den asymmetriske profilen med alle kanaler åpne: fremtidig RMSE var ca. 0,02192 med informasjonsvalg, 0,01599 med tilfeldig prøving og 0,01492 ved stillhet. Å sende færre eller mer informasjonsrike forespørsler var ikke alene nok.

Den virkelig blinde kontrollen fikk bare energi og beholdt uniform sannsynlighet 25 % for hver av fire skjulte kanaler. Vi vet fra tidligere feil at `lastEffect` ville ha lekket informasjon indirekte, derfor er dette feltet ikke med i blindkontrollen.

**Alle resultatene gjelder et valgt simulator- og støyoppsett.** De er ikke innsamlet fra fysisk iPhone eller den virkelige biosfæren. Feil ved modellvalg, sensorkalibrering og generell overførbarhet er fortsatt mulige.

## Et nytt logisk skille

Med observasjonsrepertoar `O`, lovlige inngrep `A` og avgrenset horisont `T` kan vi definere en **operasjonell** ekvivalens: to organiseringer kan ikke skilles hvis alle lovlige, likt anvendte inngrepssekvenser gir samme observasjonsfordeling.

Hvis `A₁` er en delmengde av `A₂`, gir flere **potensielt tilgjengelige** inngrep et minst like fint repertoar av mulige forskjeller. Men det betyr **ikke** at å utføre flere inngrep i ett faktisk forløp alltid øker forståelsen: Inngrep endrer systemet og koster energi. Denne forskjellen mellom *mulig* og *realisert* observerbarhet er viktig.

Når Skin kan avslå, er det ikke lenger nok å angi `A`; vi må også beskrive den virksomme adgangsregelen og dens endringer i tid. En avvisning kan selv være informasjon dersom adgangsregelen avhenger av skjulte forhold. Denne prototypen modellerer foreløpig bare adgang som avgrensning, ikke full kausal inferens om adgangsregelen.

## Hva mangler fremdeles?

- Spørsmåls**typen** (fire kanaler) og kostnads-/informasjonsheuristikken er programmert av analytikeren.
- Core kan ikke skape et nytt begrep, en ny sansetype eller en ny forsøksmetode fra egne erfaringer.
- Det finnes ennå ingen samtidig kørende 525 Swift Core og Hugin-visualisering av en slik forespørselsprotokoll.
- Avslag fra Skin er testet, men ikke dynamisk endrede sensorrettigheter i et større randomisert løp.
- En fremtidig produksjonsprotokoll må også ha autentisering, ressursgrenser, versjonering og eksplisitt brukergodkjenning av eksterne sensoroperasjoner.

## Reproduser

Fra samme `Experiments`-mappe som `curiosity_probe_lab.py` og `active_inquiry_lab.py`:

```bash
python3 core_skin_inquiry.py --test-only
python3 core_skin_inquiry.py --seeds 12
```

Kilde: `research/eldrid/525-continuity/Experiments/core_skin_inquiry.py`. Registrerte resultater: `research/eldrid/525-continuity/Experiments/core_skin_inquiry_results.json`.

Relevant ekstern bakgrunn (sammenligningsramme, **ikke** kilde til våre resultater): Huan, Jagalur og Marzouk (2024), *Optimal experimental design: Formulations and computations*, https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9 ; La et al., *Dual Control and Online Optimal Experimental Design*, https://epubs.siam.org/doi/10.1137/16M1069936 .

**Konklusjon:** Vi har gjennomført en reell protokollforskjell: *Core foreslår, Skin setter grensen, Core lærer av hva som faktisk skjer*. Det er et nødvendig, men ikke tilstrekkelig, trinn mot undersøkende KI.