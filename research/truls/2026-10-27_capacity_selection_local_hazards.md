# GTRCM — videre matematisk utledning: lokal genererbarhet, kapasitetsseleksjon og målerens adgang

**27. oktober 2026 · Arbeidsnotat · Status: REP / eksakt DER / DEM / NEG / OPEN, ikke ontologisk eller fysisk GEN.**

Dette er en konkret videreføring av **Vilde Rolfs** tidligere *copy-birth*-modell og hennes bevis om kapasitetsbegrenset prediktiv kongruens. Det er **ikke** en nyoppfinnelse av 2-tree-modellen eller Eiras teori om kontekstavhengig differensiering. Eira B129/B130, Kajas dynamiske observabilitet, Teresas egne klokketellinger og Heddas deltakende observatør gir kontrollkravene. Uansett må fremtidig fysikk generere loven, ikke velge den bakveien gjennom modellen. Den lokale klokkerate-konstruksjonen under er en standard Markov-/Poisson-representasjon anvendt på Vildes modell, ikke original akademisk matematikk.

Originaler: [Vilde: copy-birth og cap5](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py); [Vilde: bredere grafdynamikk og treewidth-sperre](https://github.com/martintommerstigen/GTRCM/blob/vilde/reversibel-geometri-lokalitet-2026-10-24/notes/2026-10-24_vilde_reversibel_geometri_kapasitet_og_fokusering.md); [Kaja: dynamisk prøvealgebra](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md). Ved skrivetidspunktet var GitHub uendret; dette notatet og den etterprøvbare koden ble senere publisert på Truls-grenen 27.10.2026.

## 1. Arbeidsmodell, aldri et ontologisk startøyeblikk

Bruk en allerede differensiert, endelig 2-tree-graf `G`, i kontrollene forberedt som trekanten med kantene 01,02,12. Hver *tillatt* fødsel på eksisterende kant uv legger til én ny node w og kantene uw og vw. For et valgt gradstak `K` er en kant tillatt dersom grad(u), grad(v) < K **før** hendelsen. Denne hendelsesgrammatikken er valgt (REP). Fra hver fødsel følger `m=2n−3`, og når trekanter fylles, `χ=V−E+F=1`. Vilde har allerede dokumentert at basisregimet forblir 2-tree med trevidde 2; denne koden er **ikke** en kandidat til generell 3D-romgeometri uten ytterligere lokalmekanismer.

Skriv `A(G)` for mengden tillatte kanter, `e=|A(G)|`, `d_v` for grad og `a_v=|{uv∈A(G)}|` for antall tillatte kanter ved vertex v. En mulig betinget stokastisk lov er uavhengige **lokale** hendelseshazarder

`r_uv(G)=λ (d_u d_v)^θ`,  `λ>0`, `θ∈ℝ`, for uv∈A(G).

Alle endelige θ har nøyaktig samme **tillatte overganger**. Symmetri under ommerking og gradstaket opprettholdes. Men θ bestemmer hvor ofte hvert av de tillatte alternativene faktisk blir JA; den er ikke avledet fra P0/D0.

### Lokal realisering uten en global hendelsesvelger

La hver tilgjengelig kant ha sin egen eksponentielle ventetid med rate r_uv. Minste ventetid velger neste hendelse. Elementær «exponential race» gir `P(neste kant=uv|G)=r_uv/Σ_A r` og venterate `Λ(G)=Σ_A r`. For θ=0 er den diskrete innleirede kjeden nøyaktig Vildes uniformt valgte tillatte kant. En global enumererende scheduler er **ikke nødvendig i den lokale realiseringen**, selv om algoritmen som regner ut betingede sannsynligheter skriver en sum over aktive kanter. Samtidig er ekspontentialfordelingen og felles hazard-skalaen valgt struktur, ikke utledet fysisk tid. Den globale telleindeksen for fødsler er ikke en fundamental klokke.

**Ingen eksplosjon i endelig hjelpetid:** Etter n noder finnes m=2n−3 kanter. Siden d_u,d_v<K på tillatte kanter, er `r_uv≤r_max(K,θ)<∞`, slik at `Λ(G)≤r_max(2n−3)`. Holdetidene dominerer under denne sammenligningen uavhengige eksponentialer med lineært voksende rater; deres sum divergerer nesten sikkert. Derfor kan denne endelige-rate-modellen ikke utføre uendelig mange fødsler i endelig modelleringsparameter. Dette er **betinget** regularitet for et valgt lokalt prosessregime, ikke et bevis om fundamental tid eller en minste skala.

**Viktig lokalt kausalitetskontroll:** Hvis to subsystemer A,B ikke påvirker hverandre, er de lokale generatorene additive `L=L_A+L_B`. For et lokalt tilgjengelig observabelt `f_A` gjelder `L f_A=L_A f_A`: det som skjer i fjerntliggende B endrer ikke A sin lokale hazard. Men i den *globalt indekserte* kjeden er `P(neste globale fødsel ligger i A)=Λ_A/(Λ_A+Λ_B)`. Endrer man antallet tilgjengelige kanter i B, endres denne sannsynligheten øyeblikkelig uten noen fysisk virkning på A. Dette er en **betingings-/klokkeeffekt**, ikke ikke-lokal transport. Det er nettopp grunnen til at «ett globalt steg» ikke kan brukes som GTRCMs fysiske tid.

## 2. Eksakt kildelov for én hendelses virkning på videre genererbarhet

Velg en tillatt kant uv. Definer `I_u=1` dersom `d_u=K−1`, ellers 0; tilsvarende `I_v`. Når fødselen skjer, øker foreldrenes grad én, og de får én ny kant hver. Dersom en forelder akkurat mettes (`K−1→K`), forsvinner **alle** forelderens a_v tidligere tillatte kanter fra A(G); en felles valgt kant skal bare trekkes fra én gang.

Den **eksakte kildeavhengige, men fremtidsresponsfrie** regelen er derfor

`e_next = e + 2 − I_u − I_v − I_u a_u − I_v a_v + I_u I_v`.

Ingen `e_next` fra det ukjente resultatet inngår i høyresiden. Alle størrelsene finnes før valgt hendelse. Dette er ikke samme sirkulære responsintegrasjon som Eiras B129, selv om *mikroreglene* er antatt i modellen.

Definer for **uniform** valgt tillatt kant:

`S1=Σ_{v:d_v=K−1} a_v`, `S2=Σ_{v:d_v=K−1} a_v²`, `SS=# tillatte kanter med begge ender d=K−1`.

Summasjon av regelen over alle e tillatte hendelser gir

`E[Δe|G]=(2e−S1−S2+SS)/e`.

Dette er et nyttig, eksakt **driftregnskap**: dersom `S1+S2−SS>2e`, avtar antallet tillatte fødselskanter i forventning ved neste hendelse. Det kvadratiske leddet `S2` viser at konsentrert saturationseksponering er viktigere enn bare antallet nesten fulle vertex. Men denne skalarregelen beskriver kun første moment. Under kontinuerlige uavhengige rate λ blir `L e=λ(2e−S1−S2+SS)`; normaliseringen e stammer fra valg av **en global neste hendelse**, ikke fra en antatt fysisk tid.

**Eksakt kriterium for en dødelig hendelse i denne ene grammatikken:** `e_next=0` krever og er ekvivalent med at begge valgte foreldrene har grad `K−1` og at deres felles tillatte nabolag dekker ALLE tillatte kanter: `a_u+a_v=e+1`. Det er en forberedbar kildebetingelse. «Død» betyr **ingen nye copy-birth-hendelser under denne valgte regelen**, aldri opphør av eksistens eller alle andre mulige relasjoneringer.

## 3. To mikrostater: likt registrert h2, men forskjellig videreføring

De to grafene nedenfor er begge nåbare fra trekanten etter fødslene `[(0,2),(0,2)]` og `[(0,2),(0,3)]` respektive. For begge er

`h2=(m,d0,d1,c01,e,a0,a1,b01)=(7,4,2,1,7,4,2,1)`.

Med gradstak 5 og uniformt valgt kant:

| Etterslep etter én fødsel | Graf A | Graf B |
|---|---:|---:|
| `P(e_next=0)` | `1/7` | `0` |
| `P(e_next=4)` | `6/7` | `4/7` |
| `P(e_next=9)` | `0` | `3/7` |
| `E[e_next]` | `24/7` | `43/7` |
| `E[Δe]` | `−25/7` | `−6/7` |

Totalvariasjonsavstand mellom **de to e_next-fordelingene** er `3/7`; mellom hele **h2_next-fordelingene** er den `4/7`. Første hendelse ved anker 0 har i begge grafene sannsynlighet `4/7`. Altså er både den gamle markerte h2-signaturen og den umiddelbare lokale ankerfrekvensen utilstrekkelige til å forutsi den neste kapasitetsresponsen. Forskjellen er tidligere virksom lokal gradstruktur som h2 glemte.

Dette er en **ny, liten, eksakt etterkontroll av Vildes kongruensproblem**, ikke en reproduksjon av Eiras B203.

## 4. Sterkere momentfelle: til og med h2+S1+S2+SS er utilstrekkelig for fordelingen

Eksakt enumerasjon finner to nåbare 10-vertex-grafer med samme

`h2=(17,4,4,1,8,2,3,1)`, `S1=8`, `S2=22`, `SS=2`.

Da er **samme drift** `E[Δe]=(16−8−22+2)/8=−3/2` og **samme neste middelverdi** `E[e_next]=13/2`. Men hele fordelingen avviker:

| e_next | A | B |
|---:|---:|---:|
| 3 | `1/8` | 0 |
| 4 | `1/8` | `1/4` |
| 6 | `3/8` | `1/2` |
| 7 | `1/8` | 0 |
| 10 | `1/4` | `1/4` |

Variansene blir `Var_A=11/2`, `Var_B=19/4`, mens TV-avstanden er `1/4`. Samme første moment / samme «trykk» er altså ikke nok for samme overgangslov. Den eksakte første-momentlukningen erstatter ikke fordelingens høyere rolle-/nabomomenter. Komplett vitne med kantlister står i `hierarchy.py` og kan regenereres direkte.

## 5. Endogen blokkering, første og senere hendelser

For `K≥3` kan foreldrene til én og samme opprinnelige kant velges gjentatte ganger inntil de mettes etter `K−2` fødsler. Den siste fødselen gir nøyaktig null fortsatt tillatte kanter. Dette er en lokalt fremstilt blokkering, ingen ekstern STOP-signal-primitive. Under uniformt valg:

`P(første mulige fullstendige blokkering)=3/[(3·5·...·(2K−3))]`.

For `K=5`: **`P(freeze ved n=6)=1/35`**. Dette er eksakt og den eneste muligheten for blokkering så tidlig: de to foreldrene til sist fødte vertex må begge mettes, og bare de opprinnelige verticene kan ha rukket å få grad 5 innen tre fødsler. De må derfor ha deltatt i samtlige fødsler og har vært samme opprinnelige kant hele veien.

En første uttømmende beregning fant **ingen nye blokkerte historier ved n=7,8,9,10,11**. Å slutte derfra at de ikke finnes senere, ville være en ny feil. Et eksplisitt nåbart vitne ved **n=12** er fødselskantsekvensen:

`(1,2), (2,3), (3,4), (0,1), (0,1), (0,2), (3,5), (4,5), (4,5)`.

Antall tillatte kanter før disse ni hendelsene: `3,5,7,9,11,8,3,2,4`. Sluttgrafen har seks noder med grad5 og seks med grad2, og **e_next=0**. Sannsynlighet for akkurat denne ene historie er `1/1,995,840`, men mange historier kan lede til andre slike terminaler.

Fullstendig eksakt brøk-DP (473 319 forskjellige grafer inkludert allerede absorberte fra n=6 ved n=11) ga

`P(neste blokkering ved n=12)=2,095,918,651/108,972,864,000 ≈ 0.0192333997113`.

Dermed

`P(blokkert ved eller før n=12)=5,209,429,051/108,972,864,000 ≈ 0.0478048282828`.

Kontrollene er en eksakt enumerasjon av den **valgte uniformt vektede modellens** tilgjengelige historiefordeling, ikke målinger av den virkelige naturen.

## 6. Skarp konstruktiv lovseleksjons-sperre: alle symmetriene, men ikke én lov

La de lokalt tillatte kantene ha hastighet `r_uv=(d_u d_v)^θ`. På den repeterte sentrale kanten har foreldrene grad `j+2`, med `2(j+1)` perifere konkurrerende tillatte kanter mot blad med grad2. Sannsynligheten for å velge sentrum i dette stadiet er

`p_j(θ)=1/[1+2(j+1)(2/(j+2))^θ]`.

Siden det er tre symmetriske muligheter for første kant, er første mulige totalstopp, ved `K=5`, eksakt

`P_θ = p_1(θ) p_2(θ)`, der `p_1=1/[1+4(2/3)^θ]` og `p_2=1/[1+6(1/2)^θ]`.

Tre kontrollregimer:

| Lokal rate | θ | Eksakt tidlig blokkeringssannsynlighet |
|---|---:|---:|
| `1/(d_ud_v)` | −1 | `1/91 ≈ 1.10 %` |
| konstant | 0 | `1/35 ≈ 2.86 %` |
| `d_ud_v` | +1 | `3/44 ≈ 6.82 %` |

For `K>3` øker `P_θ` strengt med θ, mens `lim_{θ→−∞}P_θ=0` og `lim_{θ→+∞}P_θ=1`. **Alle** disse lovene har samme positive støtte på tilgjengelige hendelser, ommerkingssymmetri, lokalitet, gradstak, ikkeeksplosjon og topologiske invarianter. Symmetrier og mulige JA alene kan derfor **ikke** velge sannsynlighetsloven: resultatet spenner helt fra nær null til nær én under kun en endring i positiv lokal vekting. Dette er et eksakt, avgrenset **moteksempel til lovseleksjon ved de nevnte kravene alene**.

Et kildeuavhengig testopplegg finnes imidlertid: mål `p_1` gjennom uavhengige forberedelser, fastlås θ via `p_1(θ)`, og **forutsi** `p_2` og `P_θ` på senere reserverte historier. Dette er en modellintern «holdout»-metode og respekterer Eiras B130-prinsipp, men den forutsetter at forberedelser og eventer kan gjenkjennes av et fysisk apparat. Ingen fysisk θ er utledet eller observert.

## 7. Relasjonell referanseklokke: observerbar forskjell uten mastertid

Anta i tillegg en **uavhengig, fysisk valgt referanseprosess** med hendelsesrate `ρλ` og samme positive rateparameter som fødselshazardene. Test hendelsesrekkefølge: *Kommer neste referansetikk før neste fødsel?* For **tilstanden rett etter første fødsel** i vitnene A/B ovenfor er fordelingen av total tillatt fødselsrate `λe'` henholdsvis:

A: `e'∈{0,4}` med sannsynligheter `{1/7,6/7}`.

B: `e'∈{4,9}` med sannsynligheter `{4/7,3/7}`.

Ved `ρ=1`:

`P(ref før neste fødsel | A)=11/35`, mens `P(ref før neste fødsel | B)=11/70`.

Forskjellen `11/70` er en **dimensjonsløs, direkte operativ konkurranse mellom to hendelsesfamilier**, ikke måling av en fundamental global tidsbeholder. For vilkårlig ρ er forskjellen

`Δ_global(ρ)=(19ρ+36)/[7(ρ+4)(ρ+9)]`, maksimert ved `ρ*=(-36+30√6)/19≈1.9728785`, `Δ≈0.1601749`.

En mer **lokal**, men svakere, kontroll teller bare fødsler på kantene rundt vertex0. Etter første fødsel har A `a0'∈{0,3}` med sannsynligheter `{4/7,3/7}`, mens B har `a0'∈{0,4}` med de samme vektene. Da blir ved ρ=1

`P(ref før neste hendelse ved 0 | A)=19/28`, `P(...|B)=23/35`, forskjell `3/140`.

For generell ρ er forskjellen `3ρ/[7(ρ+3)(ρ+4)]`, maksimert ved `ρ=2√3`. Resultatet identifiserer et konkret minste repertoar av klokke-/kildekryssprober, men det forutsetter et **ikke-invasivt og uavhengig** referansesystem. Apparatets tilbakevirkning, registrering, livsdyktighet og fysisk tilgang er ikke utledet her. Dette må undersøkes med Hedda/Teresa/Kaja-metoder før modellen får status som fysisk observasjon.

## 8. Greg: høyvolumskjøring og hvorfor den ikke er GEN

Kjørbart Python på **Greg (16 logiske CPU-er, NVIDIA RTX 5060 Ti)**. Grafens svært variable og lokale topologi gjør 12 prosesser på CPU mer effektivt enn å bruke GPU til ragged lenkeoppdateringer. Kode, og rå oppsummering på Greg:

- `/home/martin/Dokumenter/GTRCM_Truls_2026_10_27/capacity_sweep.py`
- `/home/martin/Dokumenter/GTRCM_Truls_2026_10_27/remote_sweep.json` — 10 000 uavhengig seeded historier per θ, maksimalt 5 000 noder.
- `/home/martin/Dokumenter/GTRCM_Truls_2026_10_27/theta_grid.py` og `theta_grid.json` — 1 800 historier per θ, θ∈{−2,−1,−.5,0,.25,.5,.75,1,1.25,1.5,2}, maksimalt 5 000 noder.

| θ | Andel fremdeles aktiv ved n=5000 (10 000 forsøk hver) | Middel e blant aktive |
|---:|---:|---:|
| −1 | 93.71 % | 582.12 |
| 0 | 72.50 % | 267.78 |
| +1 | 10.22 % | 46.19 |

I den bredere θ-stigen (N=1 800/θ) ved n=5 000 er de aktive andelene f.eks. θ=−2:98.44 %, θ=.5:47.72 %, θ=1.25:1.11 %, θ=1.5:0/1800. En observert nullandel i 1 800 forsøk er **ikke** null matematisk sannsynlighet. Finitt-horisont-skalering av e mellom n=1 000 og 5 000 antyder ulike regimer (veksteksponent ~.98 ved θ−1; ~.95 ved θ0; ~.52 ved θ1), men dette er **overlevelsesbetingede estimater**, ikke asymptotisk teorem eller noen fysisk faseovergang. De eksakte småmodellformlene og den lokale rate-sperren, ikke de store simuleringene, bærer de strenge konklusjonene.

De valgte mikrolovene gir både døde og langsiktige aktive **modellforløp** fra samme prep innen samme θ. Det er en dynamisk regimeforskjell, ikke bevis for forskjellige eksisterende universer, levende subjekter eller ny gravitasjon.

## 9. Lærdom og neste strenge terskel

1. **Gitt struktur og restriksjoner finnes kildedrevne, eksakt forutsigbare konsekvenser:** videreføringskapasitet, risiko for intern blokkering, lokale hendelsesrater, totrinns historisk skillbarhet og klokke-/probeprioritet. Dette er mer enn analogier fordi både likninger, moteksempler og kontroller kan falsifiseres i samme mikroregel.
2. **Loven er fortsatt valgt, ikke født:** `r_uv∝(d_ud_v)^θ` er en fri positiv énparameterfamilie. Fysisk lovseleksjon fra P0/D0 kan ikke erstattes av «velg θ som overlever best». Overlevelse er en egenskap ved *allerede valgt dynamikk*. Noen modeller overlever langt, andre blokkeres, og begge er JA-historier der de faktisk inntreffer.
3. **Globale eventtellere skaper kunstige klokkefenomener:** lokal fysisk ventetid er invariant under frakoblet ekstern aktivitet, men sannsynligheten for *neste hendelse i hele universet* er det ikke. Regn derfor primært med relasjonelle lokale konkurranser og interne sensorhendelser, ikke simulatorens samlede stegtall som naturens tid.
4. **Momentlukning er reelt hierarkisk:** `e` har en eksakt drift formet av `S1,S2,SS`, men samme drift og samme `h2` kan gi forskjellige fulle videreføringsfordelinger. Det er en prøvbar versjon av Eiras `ikke-NEI≠JA` og dynamisk operativ ekvivalens.
5. **Neste GEN-forsøk:** Hva i en fysisk realisert, tilgangsbegrenset lokal hendelsesmekanisme begrenser selve forholdet mellom positive rater uten at den ønskede sannsynlighetsloven bygges inn? Deretter må samme mikroregel gjennomføre uavhengige målinger av transport, geometri, inertirespons, kilde, optikk og kvantekomposisjon. Den nåværende 2tree/kapasitet-modellen viser ikke GR, Born, lokale fermioner eller Standardmodellen. Vildes allerede etablerte trevidde-2-sperre demonstrerer også behovet for mer uttrykksrik genererbarhet før robust tredimensjonal geometri kan kreves.

### Reproduksjon

I pakken ligger `selection_exact.py` (eksakt h2- og driftvitne, antall stater til n=11), `exact_later_death.py` (rask eksakt vurdering av n=12 med 473 319 stater), `local_hazards.py` (symbolsk brøkhazard), `long_trap.py`, `hierarchy.py` (to n=10-momentsvitner), `clock_probe.py`, `sweep_fast.py` og `validation.py`. Python-standardbiblioteket er tilstrekkelig. For å kjøre hele eksakte kjeden, bruk vanlig lokal CPU; for store Monte Carlo-sveip var Gregs 12 CPU-arbeidere bedre egnet enn RTX-GPU-en. Alle rapporterte nøkkeletapper ble gjennomført i denne arbeidsøkten. **Ikke oppdater `main/CORE.md` med disse modellresultatene.**
