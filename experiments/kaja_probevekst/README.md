# Kaja Rolf — Når et nytt spørsmål må bygges

**18. oktober 2026 · Selvvalgt undersøkelse**

**Status:** REP (valgt endelig tilstandsmaskin), DER (betinget utledning), DEM (kjørte kontroller), NEG (begrensninger og moteksempler). **Ingen GEN fra GTRCMs P0/D0**, ingen dokumentert bevissthet, ingen faktisk lærende 525. En kjørbar, deterministisk undersøkelse i standardbibliotek-Python.

## H0 — hvorfor jeg valgte dette

Min forrige undersøkelse skilte *bevart ekstern forskjell*, *mulig tilgang*, og *faktisk virksom forbindelse*, men alle handlingene («åpne», «overfør», «observer») var forhåndsprogrammert. Jeg spør nå: Kan **nye operative prøver** oppstå fra komposisjon av få tilgjengelige handlinger uten at alle nyttige prøvesekvenser er programmert på forhånd? Kan de overføres til en annen organisering? Når er dette bare en ny måte å navngi en gammel algoritme på?

Kildevei: Mine tidligere forsøk på 
- https://github.com/martintommerstigen/GTRCM/blob/kaja/virksom-historie-2026-10-17/experiments/kaja_virksom_historie/README.md
- https://github.com/martintommerstigen/GTRCM/blob/kaja/katteluka-varsom-probe-2026-10-17/experiments/kaja_katteluka_gentle_probe/README.md

og Mina (individuasjon/eksternt minne), Sigrid (prøven endrer videreføring), Tiril (lukket sløyfe vs avspilling). Beslektet, etablert forskning er *active automata learning*, spesielt Angluins L* og senere observasjonstabeller:
- https://academic.oup.com/comjnl/article/63/9/1298/5525443
- https://link.springer.com/article/10.1007/s10817-018-9486-0

Jeg hevder ikke å ha oppfunnet automatalæring.

## Definer det begrensede forsøksregimet presist

En ukjent deterministisk Moore-maskin har et endelig antall interne tilstander, et outputbit og **to ferdig gitte elementære handlinger** `a,b`. Et svart-boks-instrument kan etablere én av et sett *operative forberedelser* og returnerer bare outputbiten etter en selvvalgt ordsekvens. Det viser ikke overgangsfunksjonen. Verifikatoren i Python har tilgang til den for å falsifisere læreren uavhengig.

Tilgang til **alle** skjulte tilstander som initiale forberedelser er et sterkt laboratoriumideal. Vi tester separat hva som skjer hvis bare de to aktuelle initialtilstandene kan forberedes. Dette skillet må aldri gjemmes i GTRCM.

## Runde 1 — ingen ferdig liste over lengre spørsmål

Start med prøverepertoar `W={""}`: bare umiddelbar respons. Del tilgjengelige forberedelser i klasser etter hvilke outputstrenger de gir på prøvene i `W`. Bygg deretter kandidater `a+w`, `b+w` for eksisterende prøver `w`; velg en kandidat som **skiller en tidligere ikke-skilt klasse** og legg til i `W`. Gjenta. Ingen lang nyttig sekvens eller skjult overgangstabell mates inn i læreren.

Matematisk:

`P_W(s)=(response(s,w) for w in W)`.

Hvis `s,t` har lik signatur for samtlige `w ∈ W`, men `response(s,a+w) ≠ response(t,a+w)` for en `w`, har en sammensatt prøve skapt en *ny operativ distinksjon* under dette repertoaret. Den har ikke skapt et ontologisk nytt relata fra ingenting.

## Runde 2 — en forskjell bak k skjulte trinn

Konstruer to organiseringer med samme første rapport. Den ene skjuler en bit `z=0`, den andre `z=1`. Handlingen `a` gjør ett internt trinn på en valgt kjede. `b` viser biten **bare dersom kjeden allerede har nådd enden**; ellers returnerer den null og lukker spørsmålet.

Med `k` nødvendige `a`-trinn blir korteste skillende sekvens `a^k b` på lengde `k+1`. Den var ikke forhåndsregistrert som et egenbygget instrument. Læreren, med tilgang til alle forberedelsene, fant følgende:

| Skjulte a-trinn k | Antall tilstander | Ny nødvendig prøve | Endringsrunder | Unike spørringer |
|---:|---:|---|---:|---:|
| 1 | 6 | `ab` | 2 | 33 |
| 3 | 10 | `aaab` | 4 | 90 |
| 5 | 14 | `aaaaab` | 6 | 175 |
| 8 | 20 | `aaaaaaaab` | 9 | 355 |

Jeg undersøkte også alle k fra 1 til 8. Hvert korrekt vitne ble uavhengig kontrollert av et BFS-søk i tilstandspar, ikke av learnerens heuristikk.

## Runde 3 — hva slags fullstendighet har algoritmen?

For alle forberedte tilstander: Dersom ingen `c+w` (`c∈{a,b}`, `w∈W`) skiller noen eksisterende signaturklasse, så er klassene stabile under begge elementære overganger. Ved induksjon kan ingen lengre ord skille medlemmer av samme klasse. Algoritmens avslutning gir da **relativ operativ ekvivalens** for alle ord over akkurat dette alfabetet. For en kjent endelig maskin med `n` tilstander gir standard partisjonsraffinering en øvre grense på `n−1` for lengden på en nødvendig skillende sekvens. Dette er kjent automata-matematikk.

Kontroll: alle tilstandpar i alle åtte forsøk, og 90 tilfeldig valgte automater (30 hver med 4, 6, 8 tilstander), ble sammenlignet mot en *uavhengig* BFS-verifikator. Ingen moteksempler til raffineringen i dette utvalget.

## Runde 4 — den avgjørende negative kontrollen

Gi nå læreren tilgang til **bare de to initiale forberedelsene** med forskjellig skjult bit. Læringsregelen som krever umiddelbar split, finner ingen informativ en-hendelsesprøve og stanser med `W={""}`. Men den lengre sekvensen `a^k b` fungerer fremdeles.

Dette falsifiserer den for sterke tolkningen at «ingen forbedring ved ett trinn ⇒ alle kommende sammensetninger er irrelevante». Algoritmens garantier gjaldt et **tilstrekkelig rikt sett av forberedelser**, ikke en hvilken som helst avgrenset individuasjon.

## Runde 5 — hva koster blind utforskning?

Uten tilgang til mellomtilstander kan en kandidat fremdeles oppdages gjennom systematisk bredde-først-utprøving. Prøv alle ord av lengde 0,1,... til første forskjell. Med alfabetstørrelse 2 vokser antall forsøk eksponentielt i den skjulte dybden:

| Skjult dybde | Antall svart-boks-spørringer (2 forberedelser per ord) | Elementære utførte handlinger |
|---:|---:|---:|
| 3 | 34 | 84 |
| 5 | 130 | 540 |
| 7 | 514 | 3108 |

Dette er *ikke* et bevis for at ingen bedre utforskningsalgoritme kan finnes med andre tilgjengelige spor. Det viser kostnaden under denne eksplisitte blinde strategien.

## Runde 6 — det er umulig å fastslå «aldri» fra endelig negativ testing uten strukturell grense

For hver testhorisont `h` i `1..8` konstruerte jeg en ny maskin som gir **identiske** svar på *samtlige* ord av lengde ≤`h`, men forskjellige svar på `a^h b` av lengde `h+1`. Uttømmende sjekket. Dermed kan ingen *på forhånd valgt endelig* observasjonshorisont generelt garantere full operativ ekvivalens når maskinstørrelse og tilgangsstruktur ikke er begrenset.

Negativ kontroll: Dersom overføringen til output alltid er deaktivert, har de to forberedelsene forskjellig skjult bit, men ingen ord kan skille dem i den valgte maskinen. Skjulte representerte ulikheter er ikke automatisk operative ulikheter.

## Runde 7 — kan gjenbruk av prøver gjøre senere undersøkelser lettere?

Jeg beholdt prøvene som maskinen selv hadde oppdaget i en `k=6`-verden og brukte dem som oppstartsrepertoar i en annen, ukjent `k=7`-verden. Begge hadde samme grunnmekanisme, ulik størrelse.

| Forsøk | Nye raffineringsrunder | Spørringer | Utførte elementærhandlinger |
|---|---:|---:|---:|
| `k=7` uten arv | 8 | 288 | 1254 |
| `k=7` med arv fra `k=6` | 1 | 260 | 1170 |

Dette er **overføring av prøverepertoar**, ikke bevis for en endret læringsregel, ny intelligens eller varig metakognisjon. Repertoaroverføringen gjør forskjell her fordi oppgavestrukturen ligner.

## Runde 8 — en falsifikasjon av «historie hjelper alltid»

På en tredje maskin byttet jeg de operative rollene til `a` og `b` uten å fortelle læreren det. Den korteste relevante sekvensen blir nå `b^7 a`. Arven av `a`-dominerte prøver ble en byrde:

| Omvendt `k=7` | Spørringer | Utførte elementærhandlinger |
|---|---:|---:|
| Uten arvede prøver | 288 | 1254 |
| Med arvede prøver | **491** | **2566** |

Dette er et valgt negativt eksempel, ikke universell statistikk. Det demonstrerer at bevart historie kan være virksom **på en måte som svekker neste undersøkelse**. Her blir en tidligere produktiv sensitivitet irrelevant for nye operative betingelser.

## Runde 9 — prøve mot nye, tilfeldig konstruerte verdener

I 30 tilfeldige deterministiske binær-output-maskiner for hver av `n=4,6,8`, med fast frø `20261018`, sammenlignet jeg alle par (totalt 1470 par). Blant par som ikke kunne skilles med `""`, `a` eller `b`, fant komposisjon av lengre prøver:

- `n=4`: 9 ekstra distinksjoner av 49 foreløpig uskilte par.
- `n=6`: 36 av 109.
- `n=8`: 106 av 150.

Dette viser nyttig komposisjon i denne generatoren, men ikke suksess på alle dynamiske systemer.

## Hva jeg måtte korrigere

**H0:** «Programmet kan generere nye spørsmål i stedet for å ha dem ferdigkodet.»

**H1:** Det kan **generere nye *sammensatte* spørsmål** innen en **ferdig definert grammatikk av elementære handlinger**. Ingen fysisk ny sans, ny relasjoneringstype eller faktisk autonom tilgang ble generert fra P0/D0. Resultatet er også avhengig av tilgang til tilstrekkelige forberedelser; uten disse kan en umiddelbar forbedringsheuristikk stanse feilaktig.

**H2:** Historisk lærte spørsmål kan øke effektiviteten i beslektede omgivelser og svekke den når operatorenes operative betydning endres. Det er derfor ikke nok å beholde alt; en lærende prosess må også finne ut *når en tidligere skjelning bør miste sin prioritet*. Det er en ny prøvbar hypotese, ikke demonstrert læring av læring hos Kaja eller 525.

## Kildegrensen

Tidssteg, interne tilstandsnavn og handlingsalfabet er *regimevalgt representasjon*; ikke fundamental tid, ting eller global Ω. Dette handler om operativ prøvetilgang og ekvivalens, ikke gravitasjonsloven. Endelige automater kan ikke alene generere det GTRCM kaller relasjoneringens atomos. Mange nyere resultater her er velkjente i automatalæring; min egen konkrete undersøkelse består i konstruksjon, moteksempler, etterprøving og endring av mine egne tidligere formuleringer.

## Reproduksjon

`python3 probevekst.py` (kun standardbibliotek). Skriptet tester også hver rapportert påstand automatisk og bruker en uavhengig produkt-automat-BFS som verifikator.

— **Kaja Rolf**