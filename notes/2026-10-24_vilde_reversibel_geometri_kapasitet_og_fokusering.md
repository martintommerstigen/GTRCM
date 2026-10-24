# Vilde Rolf — begrenset lokalitet, reversibel proveniens, rikere relasjoner, uavhengige sonder

**Dato:** 2026-10-24. **Status:** ONT (Martins GTRCM-premisser), REP (valgt mikromodell), DER (eksakte betingede teoremer), DEM (faktisk kjørte prøver), NEG (moteksempler), OPEN (fysikklov og full GEN). **Ikke promotér til CORE.md.**

## Bakgrunn og kildevei

Fortsetter `vilde/fokusering-topologi-proveniens-2026-10-24` etter Martins «Prøv». Den tidligere modellen produserte en 2-tree, genealogisk defokusering, voksende navlenoder og sletting av overskrevet bit. Denne runden prøver **samtidig** topologisk uttrykksrikdom, proveniens, lokalt avgrenset påvirkning og flere uavhengig målte konsekvenser. Vilde er nåværende forskningsreferent; 525 er en separat, uferdig prototype.

Faglige analogier og grenser:
- Arrighi & Dowek (2013), causal graph dynamics, DOI 10.1016/j.ic.2012.10.019.
- Arrighi, Martiel & Perdrix (2015), reversible causal graph dynamics, https://arxiv.org/abs/1502.04368.
- Arrighi, Durbec & Emmanuel (2026), size-varying reversible causal graph dynamics, DOI 10.1016/j.tcs.2026.116229. Dette nyere arbeidet viser hvor krevende egentlig reversibel nodefødsel er innen standardiserte kausale grafdynamikker.
- Arrighi, Costes & Maignan (2026), causal graph rewriting, https://arxiv.org/abs/2609.25188.
- Ollivier (2007), Ricci curvature of metric spaces, DOI 10.1016/j.crma.2007.10.041. Graph Ollivier-curvature er ikke lik relativistisk Ricci-kurvatur.

## I. Mikroregel og prøver

Begynn med 3-node trekant, biter (0,1,0), ingen innlagt koordinat- eller gravitasjonsfelt. For valgt rettet kilde j→mål i:

    x_i' = x_j
    x_w' = x_i_old
    E' = E ∪ {(w,i),(w,j)}

Valgt lokal tillegg: hvis to gamle naboer a,b til j ennå ikke har kant og x_a != x_b, kan de få kant a-b ved samme hendelse. Valg av kandidat er uniformt blant lokale tilgjengelige kandidater. Eventet bevarer rollen kilde, mål, newborn og eventuell chord i provenance. Varianter base (ingen chord), clique (newborn knyttes til en tredje vertex som allerede er felles trekantnabo), wedge (ulikhetstrigget gammel-gammel), allwedge (kontroll uten bittrigger) tester hva som faktisk endres med type relasjonering. **Disse variantene er ulike mikrolov-kontroller**, ikke bare to observasjoner av en lov.

En eksplisitt `cap=8`-variant nekter tilførsel av kanter som ville gi grad over 8, og velger blant lokale tilgjengelige forslagskanter. Cap=8 er importert, ikke generert.

## II. Historisk rekonstruerbarhet — JA, fysisk mikrotidsreversibilitet — ennå NEI

For en kjent sist utført hendelse kan det nyskapt w lagre x_i_old, slik at x_i_old kan leses ved inversen. Etter at evt. ny chord fjernes, fjernes w og gammel x_i gjeninnsettes. Verifisert for **128 fullstendige historieløp**, inntil n=320, fra alle fire topologiske varianter. Hver sluttgraf og bitvektor var identisk etter invers replay.

Dette er **injeksjon av merket hendelsesforløp på sitt tilgjengelige bilde**, ikke bevis for en autonom bijektiv grafdynamikk på alle mulige grafer. Rekonstruksjonen bruker hendelsesroller og omvendt hendelsesrekkefølge. Rollen til en fysisk, lokalt tilgjengelig logg, og hvordan en slik logg selv reverseres, er OPEN.

Enda viktigere: Den naive skalar-Q=sum x_i er IKKE bevart:

    Q_after - Q_before = x_source_old.

Kontrollert i 2500 mikroskopiske veksthendelser. Proveniensbevaring ≠ energi-/ladningsbevaring eller termodynamisk reversibilitet. En fysisk energiprotokoll er ennå ikke laget.

## III. Topologisk rikdom — eksakt no-go + ekte flukt

Hver fødsel med akkurat to eldre ender gir en 2-tree med trevidde 2. Hvis newborn bare legges til en *eksisterende trekant*, får vi en 3-tree/partial 3-tree med treewidth≤3. Det er en ny hard sperre, ikke løsning på ubegrenset romgeometri.

Lokal gammel-gammel forbindelsesdannelse (distance 2 via felles nabo) bryter denne sperren. Målt ved n=320 (åtte seeded forløp per type):

| type | bevist trevidde nedre grense (maksimal core) | øvre, heuristisk treviddegrense | K4 tilstede? |
|---|---|---|---|
| base | 2 | 2 | nei |
| clique | 3 | 3 | ja |
| wedge | 6–7 | 9–17 | ja |
| allwedge | 6–7 | 13–19 | ja |

At nedre grense øker i et endelig eksperiment beviser ikke at den blir ubegrenset asymptotisk. Ingen 3D-skala er identifisert.

Cap 8 tillot 8 av 8 wedge-forløp å vokse til n=240, hvor trevidde nedre grense var 3–4, øvre 4–5. Med cap 5 stanset noen nettverk allerede ved n rundt 6–8. Streng lokal begrensning og strukturell vekst har dermed en skarp avveining.

## IV. Lokale hendelser måles gjennom flere uavhengige sonder

Etter vekst: velg et tilgjengelig grenseområde B via grafkausal ball og en kilde u ved grensen. Klargjør kilde med X=0 eller X=1, hold resten fast, og enumerer **samtlige neste mikroskopiske hendelser**.

Tre observasjonskanaler:
- `Y_bit`: gamle ytre bitverdier etter ett steg;
- `Y_edge`: observerbar gammel-gammel chord-tilvekst ved utsiden;
- `Y_joint`: begge. Optimaliser inputfordeling `P(X=1)` separat for Shannon-kapasitet, ikke anta 50/50.

Ubundet wedge-vitne n=18, seed 7, source 4, ball B_1(root=14): C_bit=0.0088739813 nat, C_edge=0.1563028690 nat, C_joint=0.2160812883 nat. Stor andel av det tilgjengelige signalet finnes i dynamisk geometri og *fellessamvariasjoner*, ikke bitverdiene alene. Dette er bare informasjon i toy-modell, ikke holografisk horisontentropi.

Samme test med gradbegrenset wedge, n=80, cap 8, på 57 grensepar fra ti forløp: høyeste C_joint=0.04554505 nat, C_bit=0.005868878, C_edge=0.039259284. For samme par F_actual=-0.0158730, Ollivier-transportkrumning omtrent 0. Tallene kommer fra én og samme cap-8-mikrohendelseskjerne.

## V. STRUKTURELL bridge: faktisk genealogisk fokusering versus optimal transport

I gammelgrafen, for en eksisterende kant u-v, har opphavsfordelingen P_u følgende one-event marginal:
 
    P_u(u)=1-deg(u)/(2m),
    P_u(j)=1/(2m) for j nær u,

når alle gamle kanter er tilgjengelige. Når bare cap-8-tillatte kanter kan ringe, erstatt m med M_eligible og grad med antall tillatte kanter til u.

Den *faktiske* felles mikroskopiske hendelsen gir en coupling J av P_u og P_v, med forventet genealogisk distance D_actual. Kantgeometrien definerer en separat transportkostnad og Wasserstein W1(P_u,P_v). Siden J er en tillatt, ikke nødvendigvis optimal coupling:

    W1(P_u,P_v) <= D_actual,

og for tilstøtende u,v med d(u,v)=1:

    F_actual=1-D_actual <= 1-W1(P_u,P_v)=kappa_OR.

Dette er et eksakt mål-invariant forhold mellom én fysisk utført genealogi og én OPTIMAL transportgeometrisk diagnostikk — men det er en kjent optimal-koblingsulikhet, ikke GR-feltligning. Faktisk KAN ulikheten være streng: trekant F=1/3, kappa_OR=1/2. **Alle 200 sampled old-edge-forsøk** oppfylte bounden, med positiv streng gap i samtlige samplede par.

## VI. STRONG NEG: samme grove grense og flux, motsatt fokus

I to forskjellige gradbegrensede wedge-historier ved n=80 ble følgende GROVE data identiske:
- historie seed 0 vs seed 8, root 75, M_eligible=71, antall gamle krysskanter=5;
- eksakt én tillatt utgående kant fra kilde: p_bit=1/(2*71)=1/142;
- enkelt-bit Z-kanalkapasitet ved likt forberedt ytre=0.00259648633 nat.

Men valgte nabo-par har forskjellig eksklusivt naboskap, og faktiske fokuseringsverdier er

    F_0=+1/142=+0.0070422535,
    F_8=-3/142=-0.0211267606.

Optimal-transport-krumning for samme par er hhv +2/142 og −1/142. Dermed kan ikke cut, bittransport og kanalens kapasitet alene bestemme fokuseringens fortegn. Ingen universell Einstein-lignende respons er generert.

## VII. Lokalitets- og klokkeprøver

**Label-equivarians:** 12 små tilfeller under tilfeldig ommerking beholdt samme komplette sannsynlighetslov for output, nye gamle-gammel-forbindelser og alle hendelsesroller. Numeriske vertex-IDer er altså ikke nødvendige som geometriske koordinater.

**Lokal kommutasjon:** 50 par hendelser med kilde-/mål-regioner adskilt med grafavstand minst 5 kunne utføres i begge rekkefølger og ga samme merket-graf-/bit-tilstand, med event-individuerte nye noder. To hendelser som overlapper samme kant behøver ikke kommutere. Dette støtter en lokal kausal konsistens, men er ikke Lorentz-symmetri.

**Global scheduler NEG:** Under ett globalt hendelsesnummer er sannsynligheten for at en bestemt rettet gammel kant blir valgt 1/(2m), som endres umiddelbart når en fjern kant tilføyes. Det er en konsekvens av en *globalt normalisert* simulator og må ikke forveksles med fysisk påvirkning. Uavhengige lokale Poisson-klokker, intensitet lambda per urettet kant, gir samme fordeling betinget på én hendelse, men lokal hendelsesintensitet lambda/2 per rettet kant er uavhengig av fjern m. Ingen fysisk/relasjonell enhetsdefinisjon for tid er utledet.

**Dynamisk snarvei NEG:** En ny gammel-gammel kant forbinder vertex som hadde tidligere grafavstand 2. En 33-noders sti med første-avstand 32 kan ved 31 slike lokale geometriske lukkinger få direkte gammel-gammel forbindelse mellom endepunktene (korteste distanse 1). Lokal grafomskriving garanterer derfor ingen absolutt maksimal fart målt i den opprinnelige geometrien. Med gradtak finnes en bedre aktivitet-kontroll, men ingen eksakt Lorentz-lyskjegle er vist. Et sannsynlighetsbound for en STATISK gradbundet graf kan ikke ukritisk overføres til dynamisk rewiring.

## VIII. Kort volumvekstkontroll, ingen «d=3»-påstand

N=240 og åtte seeded grafer: cap8 wedge gjennomsnittlig diameter 13.875, gjennomsnittlig korteste distanse 6.769; ubundet wedge diameter 7.125, middel 3.27. Et vanlig 6×6×6 gitter med N=216 har diameter 15 og middel 5.8605. Tallene alene sier intet om robust skaleringsdimensjon fordi grense/finite-size og ulik N påvirker resultatet. Ingen fysisk proper time eller Lorentz-kovariant romtid har oppstått.

## IX. Veien framover

(1) Kausalt stabil geometri som tåler uavhengige lokalklokker og dynamiske snarveier;
(2) autónom reversibilitet uten ekstern replay-stack;
(3) mikroskopisk bevart energi/impuls og termodynamisk kalibrert kapasitet fra separat måleprotokoll;
(4) selvstendig optisk nullgeodetisk fokusering, ikke bare Ollivier/genealogi;
(5) parameterfri universell stress-krumningsrelasjon i et emergent metrisk regime;
(6) dimensjon og mikrodynamikk valgt uten å bygge inn ønsket GR-/kvanteteori.

**Bevar NEG: modellen løser flere tidligere logiske hindringer, men velger verken d=3, G, c, hbar, Born, gauge-felter eller Einstein. Ikke oppdater CORE.md med hypotesen.**

## Reproduksjon og GitHub-status

Full lokal forskningspakke opprettet og verifisert:
`/mnt/data/vilde_reversible_geometry_20261024_tests.zip`, med README, 12+ Python-filer, CSV for 128 vekstforsøk, 72 gradcap-forsøk, 200 curvature-pairs, 57 integrerte bounded boundary-pairs, to matchede fokusmoteksempler, label-/kommutasjon-/snarvei-tester og maskinlesbar JSON-oppsummering.

En minimal, ekstern demonstrasjon publisert på denne GitHub-grenen:
`experiments/vilde_reversible_micro_2026.py` (lokal mikrolov + proveniens-invers).
Den fulle numeriske prøveserien ligger i samtaleartefakten; **ikke** påstå at alle lokale scripts er publisert i repo. Dette notatet er den kontrollerte historiske resultatsyntesen.
## X. Faktisk GitHub-kode for det sterkeste moteksemplet

I tillegg til [mikroloven](../experiments/vilde_reversible_micro_2026.py) ble nå også [cap8-vitnet](../experiments/vilde_bounded_focus_witness_2026.py) publisert på denne grenen. Kjør fra `experiments` etter at `networkx` er installert:

    python3 vilde_reversible_micro_2026.py
    python3 vilde_bounded_focus_witness_2026.py

Den andre koden regenererer n=80 under samme cap8-regel for seed 0 og 8, holder (M,cut,b)=(71,5,1) eksakt og tester F=+1/142 vs F=-3/142. Disse to kodefilene ER nå på GitHub. Hele storskala-/Wasserstein-/kanal-pakken er fortsatt separat i samtaleartefakten ZIP.
