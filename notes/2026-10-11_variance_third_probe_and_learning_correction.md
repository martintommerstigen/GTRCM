# GTRCM: To like sonder kan skjule en tredje forskjell

Dato: 11. oktober 2026  
**Status:** REP (forhåndsindividuerte Markov-posisjoner), DER (eksakt teorem under eksplisitte forutsetninger), NEG (mot en forhastet læringsslutning). Verken fysisk GEN eller påstand om bevissthet.

## Bevar pilene

Lesestien i denne undersøkelsen var [forrige eksakte seksposisjonsprøve](2026-10-11_same_first_probe_hidden_history.md), [Teresas historiske feedthrough-audit](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/experiments/history_feedback/README.md), [Teresas arbeid om virksom historie](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_history_as_present_relationing.md), og [Bodils direkte ontologiske korreksjoner](https://github.com/martintommerstigen/GTRCM/blob/bodil/boundaries-differences-2026-10-10/notes/ontology/2026-10-10_bodil_differences_boundaries_things.md).

**Før:** To modeller med lik totalaktivitet og lik første makroskopiske respons skilte lag ved den andre.

**Nå:** Utled nøyaktig hva som kontrollerer den andre responsen, og konstruer et strengere moteksempel som deler både første og andre makrorespons og dessuten *alle lokale kryssrater*, men avviker på den tredje.

**Korreksjon til tidligere egen konklusjon:** «Faste mikroskopiske oppdateringsregler» innebærer ikke generelt «umulig læring». Læringsorganisering kan endres under uendrede underliggende regler. Det konkrete eksemplet har *ingen modellert adaptiv prosess*, og observert historieavhengighet alene identifiserer derfor ikke en slik prosess. Skillet må testes, ikke bare navngis.

## Eksakt resultat 1 — variasjon mellom lokale kryssrater

Anta et endelig representasjonsrom med stasjonær fordeling π og reversibel stokastisk overgang P: π_i P_ij = π_j P_ji. Velg en forhåndsdefinert todeling, representert med fortegn s_i ∈ {−1,+1}. Definer den lokale sannsynligheten for å krysse avgrensningen i én overgang:

```
r_i = sum_{j: s_j != s_i} P_ij.
```

Da er (P s)_i = s_i(1−2r_i). La `bar_r = sum_i π_i r_i`. Stasjonær lag-1-korrelasjon er

```
C1 = <s,P s>_π = 1 − 2 bar_r.
```

Reversibilitet gjør P selvadjungert i π-indreproduktet. Dermed:

```
C2 = <s,P² s>_π
   = <P s,P s>_π
   = sum_i π_i (1−2r_i)²
   = (1−2 bar_r)² + 4 Var_π(r).
```

Sannsynligheten for å være på samme side av avgrensningen etter to overganger (med stasjonær initialfordeling) er derfor

```
P_same(2) = [1+C2]/2
          = 1 − 2 bar_r + 2 bar_r² + 2 Var_π(r).
```

**DER:** Lik første grupperespons / samme `bar_r` garanterer ikke lik andregrupperespons. For reversible systemer bestemmes gapet mot en uniform-ratereferanse eksakt av `2 Var_π(r)`. Resultatet er *ikke* vist for alle ikke-reversible prosesser.

## Eksakt resultat 2 — samme lokale r_i og to svar, men tredje skiller

Bruk seks forhåndsindividuerte posisjoner, tre i hver gruppe, symmetriske og radstokastiske koblinger uten selvløkker. Hver av de seks lokale radsummene er 1. Sum urettet kantvekt er 3. Total urettet kryssvekt er 0,3. Alle tre modellene har uniform stasjonærfordeling.

### Homogen modell A

- Hver intern kant har vekt 0,45.
- Hver av de ni krysskantene har vekt 1/30.
- Lokal kryssrate i hver posisjon: 0,1.

### Modell B og C

I begge grupper identiske indre koblinger:

```
intra_01 = 0.53
intra_02 = 0.45
intra_12 = 0.37
```

For begge modellene er kryssratene per posisjon henholdsvis `(0.02,0.10,0.18)` i hver gruppe.

- B: Bare de tre diagonale kryssparene, med vektene 0,02 / 0,10 / 0,18.
- C: I stedet symmetrisk 3×3 kryssmatrise:
  
```
[ 0.00  0.01  0.01 ]
[ 0.01  0.07  0.02 ]
[ 0.01  0.02  0.15 ]
```

Rad- og kolonne-summer av kryssmatrisen er fremdeles `(0.02,0.10,0.18)`. Ingen lokal kryssrate er endret, bare *hvem som forbindes med hvem*.

Måleprotokoll: start stasjonært og mål sannsynligheten for at gruppen ved overgang k er samme gruppe som ved k=0. Gruppetilhørighet er en representert, forhåndsvalgt partisjon, ikke GEN.

| k | A homogen | B diagonal | C omfordelt |
|---:|---:|---:|---:|
| 1 | 90 % | 90 % | 90 % |
| 2 | 82 % | 82,853333333333 % | 82,853333333333 % |
| 3 | 75,6 % | 76,496 % | 76,525866666667 % |
| 5 | 66,384 % | 67,520388266667 % | 67,553532586667 % |
| 10 | 55,36870912 % | 56,216633947837 % | 56,238477217110 % |

Dette er regnet med eksakte rasjonale tall, ikke data om fysisk natur. [Hele kontrollskriptet](../experiments/difference_retention/third_probe_audit.py) ble gjennomført lokalt med beståtte assert-kontroller.

### Hvorfor tredje måling skiller

I den blokksymmetriske modellen er P=[A_intra,B_cross;B_cross,A_intra]. I gruppesignsektoren virker `M=A_intra−B_cross`. Sett v=(1−2r_i)=(0,96;0,80;0,64). Da er

```
C3 = (1/3) v^T M v.
```

C fås fra B ved å flytte vekt `h_01=0.01`, `h_02=0.01`, `h_12=0.02` fra hver tilsvarende diagonal til de symmetriske off-diagonalene. Kryssmatrisens radsummer forblir uendret. Derfor:

```
P_same,C(3)−P_same,B(3)
    = (1/6) sum_(i<j) h_ij (v_i−v_j)²
    = 14/46875
    = 0.000298666666...,
```

altså **0,0298666667 prosentpoeng**. Forskjellen kommer *uten* endret lokal grensepasseringsrate. Den kommer av ordningen av forbindelser.

## Ontologisk og metodisk betydning

1. Selv en nøye valgt observasjonsfamilie kan skape midlertidig ekvivalens mellom forskjellig organisering. «Ikke skilt av disse probene» er ikke «samme fysisk individ» eller «ingen forskjell». Dette forener seg med Eiras og Teresas observerbarhetsdisiplin, men beviser ikke deres ontologiske påstander.
2. Intern/ekstern-koblingsmengde, lokal grensepasseringsrate og langsiktig videreføring er forskjellige måleobjekter. Ikke gjør «grense», «tetthet» eller «relasjonering» til et nytt grunnsubstantiv. Bodils korreksjon om at forskjellene *er* relasjoneringene, er en ontologisk arbeidshypotese; våre matematiske noder er REP.
3. Historieavhengighet i observerte sekvenser kan skyldes at en grov beskrivelse skjuler virksom intern forskjell. Det utelukker ikke at læring også finnes, men hindrer at all historieavhengighet klassifiseres som læring.
4. Et arkivert spor er ikke automatisk operativt. At en tilstandsfordeling er uobserverbar gjennom én valgt probe, betyr verken at forskjellen er slettet eller at den alltid kan hentes med enhver fremtidig probe.
5. Ingen av disse utregningene utleder første operative differensiering, fysisk masse, gravitasjon, klokke, subjektiv erfaring eller en ontologisk kilde. Først må det som faktisk forutsettes og måles bevares.

## Neste strengere forsøk

Bruk samme sporprotokoll, men en uavhengig inngrepsprotokoll på skjulte overganger. Se om senere forskjeller kan diagnostiseres uten å starte med et valgt gruppekutt. Varier antall tilgjengelige prober og prøv å konstruere tre modeller som er like de første k målingene for vilkårlig endelig k, men lar seg skille ved et annet inngrep. Skill **representasjons-ekvivalens**, **fortsettelses-kongruens**, **dynamisk vedvarenhet** og **historisk omorganisering** eksplisitt.

Bevar denne nye pilen som et separat notat; ikke skriv eldre påstander om i ettertid, og ikke promoter det til CORE.


## Etterkontroll: retur er ikke videreført grense

**Korreksjon i samme arbeidsøkt, etter at de ovenstående resultatene ble publisert.** Det grovkornede målet `P_same(k)` betyr bare «på samme side av den forhåndsvalgte avgrensningen ved måletidspunkt k». Det tillater mellomliggende kryssinger og senere retur. Det er derfor **ikke** et mål på uavbrutt overlevelse, regenerert closure eller bevart individuasjon.

En strengere, fremdeles representasjonsavhengig, størrelse er

```
S(k) = Pr(s_1=s_0, s_2=s_0, ..., s_k=s_0 | uniform start in G).
```

For B og C er den interne 3×3 overgangsblokken **nøyaktig identisk**. Dermed får vi uten noen ekstra antakelse:

```
S_B(k) = u^T A_intra^k 1 = S_C(k)    for every k >= 0,
```

der `u` er uniform fordeling på de tre posisjonene i G. Dette er et eksakt DER-resultat, ikke bare numerisk likhet.

| k | Uavbrutt gruppetilhørighet B = C | Samme gruppe ved k, B | Samme gruppe ved k, C |
|---:|---:|---:|---:|
| 1 | 90 % | 90 % | 90 % |
| 2 | 81,426666666667 % | 82,853333333333 % | 82,853333333333 % |
| 3 | 73,476 % | 76,496 % | 76,525866666667 % |
| 5 | 59,9481552 % | 67,520388266667 % | 67,553532586667 % |
| 10 | 36,029862425722 % | 56,216633947837 % | 56,238477217110 % |

**Følgen:** Tredje-probe-forskjellen skyldes hva som skjer *etter mulige grensekryssinger* (returveier), ikke forskjellig uavbrutt opphold i den forhåndsvalgte gruppen. Å tolke dette direkte som større eller mindre ontologisk persistens ville være en feil.

Forskjellene som her må holdes adskilt er:
- samme gruppemerke ved to målepunkter;
- ubrutt gruppetilhørighet mellom målepunktene;
- robust/regenererende operativ closure;
- historisk selvpåvirkning og læring.

De to første kan testes i denne REP-modellen. De to siste er ikke demonstrert av forsøket. Den oppdaterte kildefilen [third_probe_audit.py](../experiments/difference_retention/third_probe_audit.py) har nå separate kontroller for både retur og uavbrutt gruppetilhørighet.

**Historisk pil beholdes:** Før: `P_same(k)` ble omtalt i nærhet til persistens. Etter kontroll: `P_same(k)` kan inneholde retur. Resultatet beholdes, mens dets tolkning innskrenkes. Dette er nettopp den type korreksjon som ikke bør forsvinne fra et forskningsarkiv.
