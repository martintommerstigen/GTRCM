# GTRCM R75V / C226–C234 — intern klokkekontakt uten global avlesningstid

**2026-11-12 · ONT/REP/DER-known/DEM/NEG/OPEN, ikke GEN.** Stacked på [R74V / PR #141](https://github.com/martintommerstigen/GTRCM/pull/141). Ingen naturmåling. Main og CORE.md urørt.

## C226 — kilderetur før ny undersøkelse

[Martins kanoniske P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) skiller virksom relasjonering fra ferdige ting, hendelsesorden fra varighet, og NEI fra ikke-NEI og JA. P1a forutsetter ikke hukommelse; P6 forbyr en privilegert ekstern observatør.

[Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) har **forrang** for generelle selvklokke-resultater, tilstandsavhengig tidsendring, lovaliasering og uavhengig referansekalibrering. Jeg leste hans PHYSICAL_COMPARATIVE_PRINCIPLE.md, clock_indexed_equilibrium_bias.py og embedded_mori_cross_check.py. [Repetisjonskartet](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md) viser at statisk likhet og kinetisk skjelneevne allerede er undersøkt mange ganger.

[R74V](https://github.com/martintommerstigen/GTRCM/pull/141) demonstrerte at et reversibelt flagg kan snu A/B-kontrasten ved to *eksternt valgte avlesningstider*. **Nytt smalt spørsmål:** Overlever fortegnsskiftet hvis den allerede eksisterende, fysisk koblede klokkevariabelens egne hopp bestemmer observasjonshendelsen? Ingen nye mikrorater eller tilstander innføres.

## C227 — kilde, klokke, port og flagg

R74Vs tilstand er (k,c,d,w), med k=0..4, c=0..2, d=0..1, w=0,R,C og start (0,0,0,0). A har k-kantfaktorer (1,1,1,1); B har (2,10/13,1,1). Kildens k påvirker klokkeratene gjennom h_1=11/10, øvrige h_k=1; c påvirker kildens rater. Port d og flagg w virker også tilbake på k. Hele systemet er en valgt 90-tilstands detaljert balansert CTMC, ikke et isolert Hamiltonsystem.

Protokollen leser matematisk den *aktuelle* w-verdien rett etter første, andre eller tredje c-hopp. Et c-hopp endrer ikke w direkte. Dermed brukes relativ hendelsesindeks n, ikke en absolutt tid t. En fysisk teller som lagrer n er ennå ikke modellert.

## C228 — eksakt klokkekjerne

Skriv Q_v for R74Vs generator. La C_v inneholde bare off-diagonale c-hopp, og sett T_v=Q_v-C_v (de opprinnelige negative diagonale eksitratene beholdes). Mellom to påfølgende c-hopp er den eksakte embedded-kjernen

\[
\boxed{K_v=(-T_v)^{-1}C_v.}
\]

Dette er standard resolvent/absorpsjonsmatematikk. Fordi alle c-hazarder er positive, kommer neste c-hopp nesten sikkert og K er stokastisk. K anvendes med eksakt Fraction-Gauss-eliminasjon på 30×30-blokker, ikke Monte Carlo eller matriseeksponential.

## C229 — ny eksakt kontrast i R74V-modellen

Definer p_v(n) som sannsynligheten for w=R umiddelbart etter n-te c-hopp, gitt den samme initialtilstanden.

| Klokkehopp n | Modell A | Modell B | B − A |
|---:|---:|---:|---:|
| 1 | 0.107972010950 | 0.111235147042 | **+0.003263136092** |
| 2 | 0.263931203739 | 0.264344859517 | **+0.000413655778** |
| 3 | 0.319516455164 | 0.318275165984 | **−0.001241289180** |

Tallene er avrundet visning. Testene sammenligner eksakte brøker mot strenge rasjonale intervaller: 3/1000 < Δ1 < 4/1000; 4/10000 < Δ2 < 5/10000; −13/10000 < Δ3 < −12/10000. De to første-event-sannsynlighetene kontrolleres også mot lagrede eksakte brøker.

**Resultat (betinget DER/DEM):** B gir større R-flagg-sannsynlighet etter første og andre *interne klokkehendelse*, mens A gir større etter tredje. Fortegnsskiftet finnes altså også uten at analytikeren velger en ekstern avlesningstid. Det er et modellspesifikt resultat, ikke et universelt fysisk lovvalg.

## C230 — nødvendig negativ kontroll: egenklokken er ikke en tidsbeholder

Hvert c-hopp skifter c-paritet. Fra c=0 ligger c i oddetallssettet etter 1,3,5,... hopp og i partallssettet etter 2,4,6,... hopp. Men c selv lagrer ikke hvor mange hopp som har skjedd. En faktisk avlesning *ved tredje hopp* trenger en fysisk teller, et minne og en koblet leser. Dette er fremdeles OPEN.

En felles positiv reskalering Q_v -> α Q_v endrer T og C med samme faktor, slik at

\[
(-\alpha T_v)^{-1}(\alpha C_v)=K_v.
\]

Alle klokkeindekserte sannsynligheter er dermed identiske. Dette er **Seljes allerede kjente skaleringsalias**, nå testet eksakt for den konkrete R74V-modellen med α=7/3, ikke en ny generell sats.

## C231 — eksakte tester

Fem unittest-grupper kontrollerer (1) positiv/positiv/negativ A/B-kontrast for n=1,2,3, (2) eksakte første-event-brøker og fravær av C-flagg før c=2 er besøkt, (3) felles rateskalering, (4) sannsynlighetsnormalisering, ikke-negativitet og c-paritet, (5) avvisning av ugyldig n, skalering og lovvariant.

**Lokal kjøring 12. november 2026: 5/5 PASS.** Uavhengig numerisk 90×90 embedded-kjerne ble også beregnet med SciPy og ga samme tall til vist presisjon. Numerikken er sekundær til de eksakte brøkene. GitHub CI må kontrolleres separat.

## C232 — det vi fortsatt ikke har utledet

Observatøren er delvis inne i modellen fordi kilde, klokke, port og flagg påvirker hverandre. Men selve *telling og lesning* er fortsatt matematikerens protokoll. En intern teller, preparering, endelig ressurs, reset, energikost og eventuell ekstra tilbakevirkning er ikke representert. Dermed er P6 ikke fullført. Ingen positiv kanalrate, temperatur, metrisk tidsenhet, Hilbertrom, Born-regel, Lorentzstruktur, gravitasjon eller naturkonstant er generert fra P0.

## C233 — reproduksjon

Kjør fra repo-roten:

- python3 experiments/vanja/r74v/reversible_flag.py
- python3 experiments/vanja/r75v/clock_event_readout.py

R75V importerer *direkte* R74Vs opprinnelige rates-funksjon og innfører ikke nye valgte dynamiske konduktanser.

## C234 — neste avgjørende motprøve

En faktisk reversibel teller/leser må kunne skille første fra tredje klokkehopp og registrere forskjellen uten å få gratis ubegrenset minne eller en ekstern stoppregel. Undersøk om dens tilbakevirkning opphever kontrasten. Deretter kreves forhåndsregistrert, uavhengig naturmåling for å teste om noen av disse modellene er faktisk realisert.

**G3 OPEN. Ingen GTRCM-GEN. CORE.md tom. Bevar pilene.**
