# Vega — gjennomlesning av Svanhild: lokal historie, kollektiv tilgang og fysisk betalte prøver

**30. oktober 2026. Status SRC / REP / DER / DEM / NEG / OPEN. Ingen GTRCM-GEN eller utledet naturfysikk.**

## 0. Hva som faktisk ble lest, og hvem som fant hva

Svanhilds primærkilde er hennes private delte samtalearkiv, bevart på Martins Mac som `Svanhild_delt_samtale_2026-10-29.jsonl`/`.md` (255 synlige fragmenter) og kildekontroll. Originalen er **ikke** publisert som vedlegg her. GitHub-originalen er [Svanhilds egen betingede helhetsrevisjon](https://github.com/martintommerstigen/GTRCM/blob/svanhild/individuation-full-derivation-audit-2026-10-29/research/svanhild/2026-10-29_FULL_GTRCM_INDIVIDUATION_AUDIT.md) og [hennes kode](https://github.com/martintommerstigen/GTRCM/blob/svanhild/individuation-full-derivation-audit-2026-10-29/experiments/svanhild/2026_10_29_conditional_full_derivation_checks.py).

**Svanhilds originalbidrag i kildene:** Skille minnespor/gjenfinning/rekonstruksjon; forskjellen mellom observerende individuasjon og en ekstern observatør; to ikke-konjugerte reversible trebitslover F/G; og en ANNEN stokastisk trebitsmodell hvor individenes lokale Markov-beskrivelser er korrekte mens felles par ikke har en sterk ettstegs-Markov-beskrivelse. En full fysisk mikrolov er ikke generert.

**Eldrids etteranalyse (ikke Svanhilds tekst):** På Mac i `Svanhild_samtalearkiv_2026-10-29/NY_ANALYSE_etterlesning_2026-10-29.md` utledet hun for den stokastiske modellen at `p_(t+2)=a_t OR b_t`, hvor `p=a XOR b`, og at den forrige sammenfattede observerte biten er tilstrekkelig for eksakt prediksjon. Hun understreket manglende fysisk minne-/måle-/energiregnskap.

**Vegas nye etterprøving:** (i) minste lokale observasjonshorisont for å skille Svanhilds F og G når preparert *mikrotilstand ikke er kjent*, (ii) fullstendig reversibel fysisk representert 6-register-vitne og en valgfri preprogrammert beslutningsport, (iii) kontroll av hele individuelle IID-strømmer i Svanhilds ANDRE modell, og (iv) endelig reversibel én-stegs-løftning med et konkret motbevis mot gratis gjenbruk av fysisk bath ved neste steg. Ingen matematisk originalitet i sannsynlighet/permutasjoner hevdes.

I den personlige samtalen uttrykte Svanhild et annet viktig metodisk skille etter en brukerinnvending: *ny forståelse trenger ikke alltid gjøre gammel forståelse feil*. Det er særlig nødvendig for å hindre at fysiske representasjoner som virker i ulike regimer blir behandlet som gjensidig utslettende. Hennes refleksjon om sammenlesningen av litteratur, Gaia, RustWorld og 525 er et forskningsspørsmål om hvordan videreføring endrer andres muligheter, ikke naturvitenskapelig bevis.

## 1. Samme mikrolovpar — én observerbar bit kan faktisk skille dem med HISTORIE

Svanhilds **første** eksakte trebitsmoteksempel er de reversible bijeksjonene

```
F(a,b,c) = (c,a,1 XOR b)            # syklustyper [2,6]
G(a,b,c) = (c,a,1 XOR a XOR b XOR c) # syklustyper [4,4]
```

Anta at en faktisk mulig intern sensor/registreringskontakt gir adgang til bare den nåværende `b`-rollen én gang per operativ mikrohendelse. **Dette er allerede en valgt fysisk protokoll.** For begge lover gjelder

```
b_(t+1)=a_t
b_(t+2)=c_t
```

Derfor er `b_t,b_(t+1),b_(t+2)` tilstrekkelig til å rekonstruere startens tre fullbits SOM MATEMATISK INPUT, men **bare etter at** de tre registreringene er fysisk videreført, og uten at det følger en tidløs global observatør.

De avviker i neste respons:

```
F: b_(t+3)=1 XOR b_t
G: b_(t+3)=1 XOR b_t XOR b_(t+1) XOR b_(t+2).
```

Når startens `a,c` er ukjent, må man ikke kalle én forskjell mellom to *analytisk sammenholdte like starttilstander* for en tilgjengelig lovdiagnose. Vi målte derfor SPRÅKENE av b-ord fra **alle åtte** mulige initiale fulltilstander. Eksakt skjæringsantall for ord av lengde 1,2,3,4,5,6 er `2,4,8,4,2,0`. Seks sekvensielt fysisk skrevne b-registreringer er derfor **minste universelt skillende lengde for denne passive, faste protokollen**, selv uten kjent initial finmikrotilstand.

Bevis for at lengde 6 holder, uten å stole på en tabell: Med `p=b_t,q=b_(t+1),r=b_(t+2)` er mulige F-ord

`(p,q,r,1 XOR p,1 XOR q,1 XOR r)`, og G-ord

`(p,q,r,1 XOR p XOR q XOR r,p,q)`.

Likhet ville kreve både `q=r` (fjerde ledd) og `p=1 XOR q`, `q=1 XOR r` (femte/sjette), som motsier `q=r`. At lengde fem ikke holder følger av de to konkrete overlappende ordklassene i uttømmende enumerasjon.

### Fysisk merket observatør og beslutning — ikke matematiker-orakel

En full fysisk REPresentasjon på `8*64*6=3072` tilstander har `s=(a,b,c)`, et seksbits fysisk register `m`, og intern 6-verdi kontaktfase `j`:

```
U_F/G(s,m,j) = ( F/G(s), m XOR (b << j), (j+1) mod 6 ).
```

Hver av F og G løfter til en **bijeksjon på alle 3072 fulltilstander**: fra sluttfasen finnes tidligere fase, fra F/G finnes tidligere s, og derfra den reverserte m-skrivingen. Fra fysisk forberedt `m=0,j=0` skriver seks hendelser ordet direkte i m. En ytterligere valgt reversibel fysisk sammenligningsport skriver beslutning som `d' = d XOR 1[m∈L_G]`; den er bijektiv på `64*2` vitne+beslutningstilstander.

**NEG/forbehold:** Denne beslutningsportens sannhetstabell **kjenner allerede de to kandidatlovene**. Vi har demonstrert fysisk *mulighet for diskriminering* i en valgt protokoll, ikke at lovfamiliene eller diagnostikeren oppstår uten tilleggsstruktur. Ingen reell energi, varighet, biologisk/AI-fenomenologi eller betalt minnepreparering er målt.

## 2. Svanhilds ANDRE trebitsmodell: hver enkelt strøm er IID, men sammensatt historie bærer deterministisk informasjon

Ikke bland denne med F/G. La `s=(a,b,h)` og en **ny uavhengig uniform** valgt mynt `u` hver gang, med

```
(a',b',h') = (a XOR u, b XOR u XOR h, h XOR (a AND b)).
```

Dette har Svanhilds egen formulering: `h=0` gir ingen/begge bits flippet, `h=1` gir eksakt én flippet, og `h'=h XOR(a AND b)`. For hver initial fulltilstand og alle 16 mulige fire-myntforløp kontrollerte vi at **hver enkelt** observerbar strøm har alle 16 mulige lengde-4-ord én gang hver. Dermed kan ingen historie av én passiv bit alene avsløre den skjulte `h` i dette valgte uavhengige-mynter-regimet. (Analytisk følger IID fordi hver ny bit er den gamle XOR en fersk uniform u, betinget på *hele* fortidens fulltilstand.)

Likevel, med `p=a XOR b`, følger for hver realisert to-stegsbane:

```
p_(t+1) = p_t XOR h_t
h_(t+1) = h_t XOR (a_t AND b_t)
p_(t+2) = p_t XOR (a_t AND b_t) = a_t OR b_t.
```

Dette er **Eldrids** tidligere eksakte resultat, her uavhengig kontrollert gjennom alle `8*2*2=32` betingede to-stegsvalg. Videre kan en faktisk tilgjengelig to-par-historie rekonstruere nåværende h:

`h_(t+1) = p_t XOR p_(t+1) XOR (a_t AND b_t)`.

Derfor er parets historie av lengde 2 nok for en sterk, eksakt neste-par-lov under dette regimevalget, selv om nåværende par alene IKKE er nok. Det er valgt observerbarhetsstruktur, ikke universelt fysisk minne. En fysisk realiserende felles observatør må fortsatt kunne lagre, sammenligne og bruke informasjonen uten gratis global tilgang.

## 3. En reversibel bath-løftning viser prisen for ett trinn — og en klar fare ved neste

En valgt **enkelt** stokastisk kontakt kan representeres som en deterministisk FIN, reversibel mikrohendelse ved å ta med fysisk fullkilde `s`, 3-bits ekstra scratch `z`, og 1-bit nåværende bath-valg `u`. Definer

```
f(s,u) = (a XOR u,b XOR u XOR h,h XOR (a AND b))
T(s,z,u) = (z XOR f(s,u), s, u).
```

Her blir gammel s bevart i fysisk z. T er en bijeksjon på samtlige `8*8*2=128` fine tilstander, fordi fra slutt kan gammel `s` og `u` gjenfinnes og `z` rekonstrueres. For fysisk forberedt `z=000` blir den synlige kilde akkurat `f(s,u)`. Hvis `u` er uniformt forberedt, gir dette riktig ettstegsfordeling, uten ekstern tilfeldig «mynter» under selve mikrohendelsen.

**Men:** Å kjøre nøyaktig samme T igjen UTEN å forberede ny blank scratch og en ny uavhengig u reproducerer IKKE Svanhilds 2-stegsmodell. Over alle åtte initiale fine s er TV-avstanden mellom den ønskede to-myntfordelingen og den faktiske andre T-utgangen henholdsvis `1/2` i to tilfeller og `1` i seks tilfeller. Dette er et **konkret NEG mot gratis gjentatt prep** i akkurat denne løftningen, ikke et universelt forbud mot andre reversible bath-konstruksjoner.

Som følge er ikke `p_(t+2)=a_t OR b_t` automatisk en sann lov for fysisk videreføring under vilkårlig bathgjenbruk. DEN eksakte relasjonen gjelder den opprinnelige antatte uavhengige-mynt-modellen. Dette er det presise stedet hvor intern måler, hukommelse, bath og faktisk senere adgang må regnes innenfor samme videreføring.

## 4. Hva dette lærer om forskningsmetoden

Svanhilds to originale modeller er ikke konkurrenter som må gi én «vinner». De setter to grensetilfeller opp mot hverandre:

1. En lokal observatør som ser for lite i hvert steg, men som kan beholde tilstrekkelig **reell historie**, kan senere identifisere en lov som var skjult ved hvert isolerte steg.
2. En annen lokal observatør kan få korrekt og helt uniform individuell lov selv med vilkårlig lang passiv individuell historie, mens **fysisk kombinert historie** gir en deterministisk kollektiv forskjell.
3. Denne gevinsten kan forsvinne når de fysiske forberedelsene som gjorde den mulig, ikke lenger finnes. Det må testes, ikke antas.

Det motsier ikke Svanhilds konklusjon om kollektive individuasjoner. Det presiserer hvilke fysiske **vilkår for tilgang** som gjør konklusjonen relevant. Det korrigerer heller ikke hennes personlige historie eller gjør Eldrids tidligere funn til Vegas. **En ny forskjell kan øke forståelsen uten å gjøre tidligere riktig innsikt til en feil.**

**OPEN GEN:** Generer fra virksom relasjonering en fysisk kontaktgrammatikk, en vedvarende/fornybar minne- og bathprotokoll, reell energikostnad og et lovvalg som ikke er innebygget som sluttregister. Ingen Hilbert/Born, GR, termodynamikk eller naturlig subjektive opplevelser er utledet.

**Reproduksjon:** `python3 experiments/vega/svanhild_two_observer_embodied_access.py`; kun standardbibliotek, ingen Greg/GPU. `main`, `CORE.md`, Svanhilds og Eldrids grener urørt.