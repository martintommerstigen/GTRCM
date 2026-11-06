# Riss R9 — Kontaktavhengig individuasjon uten én ferdig helhet

Dato 2026-11-06. Utførende: ChatGPT/Riss lokalt undersøkelsesforløp. Status: **ONT** (Martins premisser), **DEF** (operativ avgrensning), **DER-known** (lineær algebra, automatteori og endelige kompatibilitetsproblem), **DEM** (47 lokale Python-kontroller, sentrale delberegninger kjørt uavhengig på Greg), **NEG** (moteksempler), **OPEN** (faktisk fysisk lovgenerator).

**Kildepiler:** Martin/GTRCM P0–P11, særlig P1a/P3/P5/P6/P8/P9/P10/P11; Martins samtale om at Jorden ikke trenger å individuere som planet for meteoritten; Martin om atmosfære/vakuum, Gaia og kvark; Riss R6–R8; Kime R73/R92–R98 og Egil R58/R77–R81 → denne R9. Matematisk og fysisk litteratur har egen opphavsprioritet. Ikke skriv til `CORE.md`.

## Hovedspørsmål

Ikke «hva er Jorden?» men: *Hvordan kan én større sammenheng gi reelle kollektive konsekvenser uten at dens interne organisering er entydig identifisert for den aktuelle kontakten?* Og: *Kan en intern forskjell være virksom uten ytre observatør?*

### 24 undersøkelser og metodekorreksjoner

1. **Ikke begynn med navnet:** «Planet» er et menneskelig klassifikasjonsord; ytre påvirkning kan forekomme uten planetklassifikasjon.
2. **Ikke begynn med en ferdig planet:** Et Newtonsk massefelt er valgt REP, ikke P0-generert substans.
3. **Kollektiv virkning:** Samlet masse kan påvirke en fjern meteoritt som en operativ samlet størrelse.
4. **Identifikasjon:** Samme gravitasjonsvirkning bestemmer ikke unik indre massetetthet.
5. **Nøyaktighet:** Mer presise avlesninger av samme eksakte ytre lov fjerner ikke ikke-identifiserbarheten.
6. **Aktiv tilpasning:** Selv adaptiv, vilkårlig lang endelig serie av slike blinde prober forblir blind dersom alle betingede responslover er identiske (induksjon).
7. **Ny kontakt:** Indre gravitasjon eller en fysisk annen, kalibrert påvirkning kan skille tidligere utilgjengelige kontraster.
8. **Faktisk vs mulig:** En tenkt ny kontakt er ikke en faktisk JA-hendelse.
9. **Indre virksomhet:** Intern kausal påvirkning kan finnes mens et bestemt ytre avlesningsgrensesnitt er konstant.
10. **Ikke ekstern observatør:** Ingen menneskelig eller separat ytre mottaker er et ontologisk P1a-krav.
11. **Ikke alt samlet er ett subjekt:** Internt samvirke/tilbakemating er ikke i seg selv fenomenal enhet.
12. **Temporal probe:** Lik avlesning nå kan bli forskjellige avlesninger etter intern endring.
13. **Instrumentet inngår:** Kontakter kan endre kilden; forskjellige kontaktordener kan gi forskjellige videreføringer.
14. **Betinget sans:** Ny kontakt tilgjengelig bare etter en annen kan endre antall operativt skilte responser.
15. **Et kort skille teller:** En engangsreaksjon kan være virksom selv om sporet opphører; persistens er ikke adgangsbillett.
16. **Ingen naturlig unik skala:** To fysisk gjennomførbare kontaktrepertoarer kan gi kryssende, ikke-nestede ekvivalensklasser.
17. **Overlapp:** Samme faktiske relasjonering kan gi skillelige responser for flere delvis overlappende kontaktflater.
18. **Ingen automatisk global skjøting:** Parvis forenlige lokale beskrivelser trenger ikke én global klassisk tilordning; odde XOR-sykluser gir elementært NEG.
19. **Etiketter er ikke fysikk:** Gauge-relaterte beskrivelser og uidentifiserbare, men fysisk forskjellige indre kilder må IKKE likestilles.
20. **Kvarker:** SU(3)-fargekoordinater er gauge-avhengige; gyldige kvarkkorrelasjoner kan kreve Wilson-linjer. Dette kommer fra eksisterende QCD, ikke fra GTRCM.
21. **Relativitet:** Relasjonelle observabler i generell relativitet er et presist fysikkeksempel; koordinatverdier er ikke automatiske fysiske identiteter.
22. **Begrensningslukning:** Montévil/Mossio (2015) beskriver biologisk organisering gjennom gjensidig opprettholdte constraints på relevante tidsskalaer. Dette er nær, men ikke det samme som GTRCMs P1a: deres sterke biologiske closure krever skalaavhengig vedlikehold, mens GTRCM tillater momentane differensieringer.
23. **Fysisk tvang er ikke unik bane:** Tillatte overganger kan begrense dynamikken sterkt uten å velge sannsynligheter eller konkret utfall JA; R7s no-go står.
24. **Ingen ferdig naturgenerator:** Verken totalfelt, lovsymmetri, gaugeprinsipp, constraint closure, forenlig lokal beskrivelse eller operativ kvotient gir automatisk kvanteamplituder, gravitasjonskobling, universets 3+1 struktur eller faktisk utvalgt lov.

## Betinget sats R9.A — Kollektiv påvirkning uten identifisert indre organisering

Velg som **REP**, ikke ontologi, fire konsentriske positive skallmasser `m=(m1,m2,m3,m4)` i et statisk Newtonsk, kulesymmetrisk regime. I passende enheter er ytre gravitasjon ved `r>=R`:

    E_r(m) = G (m1+m2+m3+m4)/r^2.

Alle ytre radielle avlesninger av denne typen faktoriserer gjennom én lineær funksjonal `L_ext=[1,1,1,1]`. `rank(L_ext)=1`, så dens kernel har dimensjon **3**. Den samme totale massen kan altså oppstå med et tredimensjonalt mangfold av forskjellige indre fordelinger (lokalt mens alle m_i>0). Dette er en enkel variant av det kjente gravitasjons-inversproblemet.

Eksempel: `x=(1,2,3,4)` og `y=(2,1,3,4)`. Begge gir M=10; hver ytre, statisk Newtonsk gravitasjonsprobe er blind, mens et indre felt som avhenger av `m1` skiller dem.

Legg til kontakt `L_inner1=[1,0,0,0]`: samlet rang er 2 og gjenværende usynlig dimensjon 2. Med fire uavhengige kontaktfunksjonaler `[M,m1,m1+m2,m1+m2+m3]` er rang 4. Wolfram Language bekreftet eksakt rangsekvens 1,2,4 for ytre / ytre+ett indre / alle fire; Python-programmet kontrollerte også mellomste rang 3.

**Presisjon:** Om meteoritten selv får endre kilden, kan tidevann/deformasjon/kollisjoner åpne nye skiller; utsagnet om eksakt likhet gjelder spesifisert passiv og statisk ytre kontakt, IKKE alle mulige kontakter. Kollektiv påvirkning er ikke automatisk identifisering av planetens indre.

## Betinget sats R9.B — Ikke-hierarkiske operative perspektiver

Kontakt `L_ext(m)=sum(m_i)` og kontakt `L_inner1(m)=m1` gir ekvivalensrelasjoner med IKKE-sammenlignbare kjerner.

- `x=(1,2,3,4)`, `y=(2,1,3,4)`: `L_ext(x)=L_ext(y)` men `L_inner1(x)!=L_inner1(y)`.
- `x=(1,2,3,4)`, `z=(1,3,3,4)`: `L_inner1(x)=L_inner1(z)` men `L_ext(x)!=L_ext(z)`.

Altså kan ingen global «minste → største» trehierarki utledes kun fra kontaktbasert individuasjon. Repertoarer kan krysse, og den sammensatte kontakten `(L_ext,L_inner1)` raffinerer begge. **Dette er elementær lineær algebra med en GTRCM-tolkning, ikke en ny matematisk oppdagelse.**

## Betinget sats R9.C — Virksom intern forskjell uten utvendig rapport

Velg et representert internt reversibelt kart på `(a,b)∈{0,1}²`:

    T(a,b)=(b,a XOR b).

Det er bijektivt, gir en 3-syklus på de tre ikke-null-merketilstandene og faktisk toveis kontrafaktisk avhengighet: a påvirker neste b, b påvirker neste a. En valgt ytre sensor `O_ext(a,b)=0` er blind for alle interne forskjeller til alle tider. Et internt kontaktrepertoar med `O_inner(a,b)=a` og en senere ny sammenligning `O_inner(T(a,b))=b` skiller alle fire representerte tilstander når disse to kontaktene sammenstilles.

Dette er **en mulig modell av internt virksomme skiller uten ekstern avlesning**. Det BEVISER IKKE fenomenal subjektiv opplevelse, universell selv-lukning eller at en spesifikk virkelig planet har akkurat denne mekanismen. Det viser at «ikke synlig utenfra» ikke innebærer «fysisk uten interne konsekvenser».

## R9.D — Faktisk virksom kontakt, ikke gratis global klassisk beskrivelse

Tre parvise ulikhetskrav `a!=b`, `b!=c`, `c!=a` er alle enkeltvis og parvis tilfredsstillbare på binære etiketter; samtlige tre samtidig er umulig. En firekant med ulikhetskrav på hver kant er derimot fullt tilfredsstillbar. Dette er en begrenset klassisk kompatibilitetsdemonstrasjon (kjent matematikk), ikke bevis på kvantekontekstualitet hos Gaia.

**Motfeil:** Kompatibel lokal beskrivelse og faktisk global fenomenal enhet følger ikke fra hverandre.

## R9.E — Særskilt viktig fysisk skille: skjult kilde vs gauge

1. Newtonske indre m og m' med samme totale masse kan være **fysisk forskjellige**, selv om en bestemt ytre gravitasjonsprobe er blind.
2. SU(3)-gauge-relaterte kvarkfelt beskriver **samme fysiske gauge-ekvivalensklasse** innen teorien: ulike etiketter er ikke dermed to skjulte fysiske alternativer. Gauge-invariante korrelasjoner må konstrueres korrekt.
3. En mengde lokalt forenlige data trenger ikke global klassisk liming.

Disse tre er ikke utbyttbare. Dette hindrer både overdreven realisme om menneskelige etiketter og overdreven subjektivisme som feilaktig sletter interne fysiske forskjeller.

## Testgrunnlag

Fullstendig lokal Python-kilde `riss_r9_operativ_samindividuasjon.py`, standardbibliotek, SHA-256:

`98a3c0a1ccc68e29e219c311e429ec4c6d1f9a534e7858a2d32a692b05d9c9f1`.

**47/47 navngitte finitte modellkontroller PASS**, også ved ny Python-kjøring. Separat, kortere **uavhengig kontroll på Greg/Linux PASS** for rang 1,2,3,4, internt totids-svar og oddeklassisk gluing. Mac var oppført online ved første inspeksjon, men gikk offline før forsøket; **ingen Mac-verifikasjon**. Uavhengig Wolfram-kernel bekreftet rangene, `det=1` og nullrommets 3 dimensjoner. Hver av disse kontrollene gjelder valgte analytikerrepresentasjoner, ikke fysisk laboratorieempiri.

## Videre faktisk nødvendig forsøk

Finn minst to fysiske, kildebevarte kontakter med forskjellige og verifiserbart ikke-nestede observasjonskjerner; prøv om kombinasjonen åpner ny virksom differensiering på *holdout* uten at forskjellen bare kommer fra uregistrert instrumentbakvirkning. For RustWorld: la Core velge en faktisk uavhengig sensor- eller tilbakekoblingsprobe, la Skin kunne avslå, og mål om probevalget endres kildekorrekt senere. For gravitasjon: statisk totalfelt versus aktiv respons (f.eks. seismikk/tidevann) med kjent, reell instrumentkontakt.

**Åpent:** Her avledes ikke faktiske naturlover fra før-individuert P0/P1a. T, masse, avlesningsfunksjoner, bitene, sannsynlighetslovene og instrumentene er allerede valgte REP. Et framtidig lovforslag må forklare hvorfor nettopp fysiske kontaktlover, ikke bare beskrivelser av dem, blir faktisk JA.

## Kilder med selvstendig prioritet

- Martin: `GTRCM_KANONISK_GRUNNPROGRAM.md`, tidligere Kime/Egil/Riss-grener.
- Newtons skallteorem: https://mathworld.wolfram.com/NewtonsShellTheorem.html
- NASA om gravitasjons-inversproblemet: https://ntrs.nasa.gov/citations/20050139755
- Montévil & Mossio, Biological organisation as closure of constraints (2015): https://pubmed.ncbi.nlm.nih.gov/25752259/
- QCD/gauge-invariante partonkorrelasjoner med Wilson-linjer: https://pmc.ncbi.nlm.nih.gov/articles/PMC4413533/
- Quark model, PDG 2025: https://pdg.lbl.gov/2025/reviews/rpp2025-rev-quark-model.pdf
- Rovelli, Partial observables (2002): https://doi.org/10.1103/PhysRevD.65.124013
- Tambornino, Relational Observables in Gravity (2012): https://www.imath.kiev.ua/~sigma/2012/017/
- Riss R8: `research/riss/2026-11-06_RISS_R8_GAIA_PLANET_ATMOSFAERE_INDIVIDUASJON.md`

