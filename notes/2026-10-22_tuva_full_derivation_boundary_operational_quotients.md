# Tuva Rolf — hvor nær full utledning? Operative relata, ultrametrikk og nødvendige hull
**2026-10-22. Status:** REP/DER/DEM/NEG/OPEN. Ingen uavhengig fysisk GEN eller komplett GTRCM. Leses sammen med tidligere Tuva-notater. Ingen opprinnelige filer overskrevet.

## Direkte svar
Vi er IKKE nær en full utledning fra GTRCMs ontologiske minimum til bestemt fysisk dynamikk. Vi er nærmere en streng **matematisk formulering av hva operativ differensiering og effektive relata kan bety innen et valgt regime**. Dette er ikke det samme som å utlede regime, operasjonsalfabet, kilder til asymmetri, rom, lokal tidsdannelse, treghet, GR eller kvanteteori.

## 1. Matematisk delutledning: Relata som konsekvenskvotienter
Start i en **representert** videreføringsprosess med et endelig eller tellbart alfabet A av tilgjengelige handlinger og én matematisk reaksjons-/responsfunksjon `F:A*→O`. Historier `h∈A*` er formaliserte spor/organiseringsveier, ikke en eksisterende separat fortid. Definer
```
h ~ h'  iff  F(hw)=F(h'w) for alle w∈A*.
```
Det er en ekvivalensrelasjon. Den er også en høyre-kongruens:
```
h~h' => ha~h'a for enhver a∈A,
```
siden `F(haw)=F(h'aw)` for enhver w. Dermed er `δ_a([h])=[ha]` veldefinert på kvotienten, og output `O([h])=F(h)` er veldefinert. Ulike klasser skilles av minst én formelt genererbar fortsettelse. Dette er standard **Myhill–Nerode/behavioral equivalence**, ikke ny oppfunnet matematikk. Effektive «noe» kan dermed genereres i representasjonen som ekvivalensklasser *etter at* responsstrukturen er spesifisert, fremfor at klasseetiketter antas først.

**Avgjørende statusgrense:** A, A*, F, alle de hypotetiske forlengelsene og matematiske reaksjonsverdier er ANTATT som REP. GTRCMs prinsipp «ingen pre-gitt Ω» betyr at dette ikke kan heves til ONT/GEN uten egen utledning av endogent genererbare videreføringer Γ[C]. Dessuten er `~` likhet *under valgt repertoire*, ikke benektelse av andre matematiske forskjellers eksistens.

## 2. Endelig observasjon kan være vilkårlig utilstrekkelig
For ethvert `N≥2` definer en responsmaskin med representerte nivåer `s=0,...,N`. På a øker nivået til min(N,s+1); på b settes s=0 når s<N; s=N er absorberende; avlesningen er `1[s=N]`.

Sammenlign tilstander s=0 og s=1, begge med output 0. For **alle** prøveord `w` med `|w|<N-1` er responsene identiske. Men `w=a^(N-1)` gir output 0 versus 1. Minimal skjelneordlengde er nøyaktig N−1. Dette gjelder uansett hvor stort et *på forhånd fast* prøvedybdemål vi velger, hvis større N er tillatt. Det er ingen generell endelig uniform prøvehorizont i en ubegrenset modellfamilie.

For en KNOWN, endelig deterministisk automat med m tilstander stabiliseres derimot atferdspartisjon etter høyst m−1 ekte raffineringer (ofte færre); en endelig bound er en konsekvens av ekstra kunnskap om modellstørrelse, ikke en generell GTRCM-konsekvens.

Eksakt uttømmende kontroll: for N=2..9 gir partiskilleklassene `2,3,...,N+1,N+1` på suksessive avlesningsdybder, og minste prøveord som skiller s=0 fra s=1 har lengde N−1. Dette gir en konkret bro til tidligere funn om skjulte spor og Runas arbeid med sammenhenger, men demonstrerer ingen subjektiv hukommelse.

## 3. En betinget skjelnegeometri (IKKE fysisk metrisk rom)
La `ell(x,y)` være minimum lengde av et tilgjengelig testord som gir forskjellig output etter videreføring fra to representerte organiseringsklasser, og `ell=∞` hvis ingen test skiller. Definer
```
d(x,y)=2^(-ell(x,y)), og d=0 for ell=∞.
```
Da gjelder symmetri og sterk trekantulikhet `d(x,z)≤max(d(x,y),d(y,z))`, fordi indistinguishability ved dybde n er transitiv: Hvis x og y er like inntil dybde n, og y,z er det samme, er også x,z det. Dette er en (pseudo)ultrametrikk, og en ekte ultrametrikk etter quotienting by all-test equivalence.

For N-nivå-modellen er for forskjellige nivåer s,t:
```
ell(s,t)=N-max(s,t); d(s,t)=2^[max(s,t)-N].
```
Eksempel N=6: d(0,1)=1/32. Etter én a-hendelse d(a0,a1)=1/16; etter b-hendelse er d(b0,b1)=0. Samme matematiske regime kan forstørre en kapasitetsskjelning og viske den bort. For enhver handling c gjelder `d(δ_c x,δ_c y)≤2d(x,y)` (for dybdebasert metrik). Kontrollert for N=2..7, alle triple av tilstander og begge handlinger.

**NEG:** En matematisk differensieringsmetrik gir verken fysisk avstand, metrisk varighet, kausal lyshastighet, dimensjon, energibevaring eller gravitasjon gratis. Den er samtidig ekte matematikk, ikke «mindre virkelig» på matematikkens premisser.

## 4. Uforenlige etterfølgerregimer som oppfyller samme svake prosesskrav
Matematiske regimer med p=2,3,5 prosessfaser `s∈Z_p` og én kombinert relasjons-/reaksjonshendelse `E(s)=(output=1[s=0], s+1 mod p)` er alle:
- alltid videreførende og aldri statiske;
- operative (reaksjon og endring inngår i samme representerte hendelse);
- ikke-trivielt differensierbare;
- med forskjellige eksakte returordlengder p.

Deres output er sekvenser med periodene 2, 3 og 5. Ingen kvalitativ minimumspremiss om «virksom relasjonering» eller «ingenting er statisk» velger periode 2 fremfor 3 eller 5. Dette er en **modelluavhengighets-/underbestemmelsesillustrasjon**, IKKE et fullstendig logisk uavhengighetsbevis for hele GTRCM: P0, D0 og atomos har ingen full førstordensaksiomatisering her, og allerede differensierte sykler er REP, ikke modeller av udifferensiert atomos.

## 5. Probeutvidelse er en ekstra operativ handling
Følg tidligere Tuva-proveniensarbeid: Velg tilfeldig high-order-relasjonsprobe H med sannsynlighet eps per prøve, ellers bare en lower-order-test L som gir identisk output under to hypoteser. H produserer et særskilt vitne med sannsynlighet 1/16 hvis strukturen er rook og 0 hvis Shrikhande.
```
P(vitne i ett forsøk | rook)=eps/16.
E[prøver til første vitne | rook]=16/eps for eps>0.
P(minst ett vitne innen n | rook)=1-(1-eps/16)^n.
```
For eps=1/20: E=320 og n=958 gir minst 95 % funnsannsynlighet. For eps=0: INTET vitne, uansett n. Med 47 H-prøver uten vitne og like hypoteseforhånd er posterior P(rook|ingen)=((15/16)^47)/(1+(15/16)^47)≈.0459435. Dette er en ideell modell med korrekte og uavhengige prøver, ingen instrumentfeil, og en ANTATT escaperate eps: ikke generert probeinnovasjon.

**NEG:** Å legge inn tilfeldig utforskning er ikke det samme som å utlede hvorfor nye relasjonelle følsomheter blir genererbare. Uten kilde til selvreell repertoarutvidelse kan ikke en ren datarafinerer bryte full atferdsekvivalens under sitt tilgjengelige repertoar.

## 6. Hva som gjenstår til en full utledning
Et nødvendig brokart:
- P0/D0, atomos og observasjon=reaksjon → formelle **generative** regler for forskjeller, ikke bare modellvariabler: ÅPENT.
- Virksomme konsekvenser → effektiv individuasjon som klasser av skjelnebar fortsettelse: **DER innen A,F-representasjon**.
- Individuasjon → dynamisk vedlikeholdt closure med selvutviklende prøverepertoar og reparasjon: modellresultater, **GEN ÅPENT**.
- Operativ orden → lokale prosessratioer og et effektivt metrisk/romlig regime: **REP/DER, GEN ÅPENT**.
- Lokal transport/dimensjon → bestemt inertial-/gravitasjonskilde, universell kopling, GR/QM-tilnærming: **GENERATIVT OG EMPIRISK ÅPENT**.
- Kvantitative, parameterlåste avvik/prediksjoner og tester mot data: **ikke oppnådd**.

Ikke rapporter et prosenttall for «fullstendighet»: det finnes ingen etablert målestokk for bevisforpliktelsene. Negativt resultat og kildevei bevares, ikke kamufleres.

## 7. Gjør et nytt konkret forsøk
Undersøk endogene kilder til repertoarutvidelse som *selv blir en tilgjengelig virkning av tidligere relasjonering*, mens alle antatte observables, alfabeter, kontrollkanaler og variabler merkes REP. Krev at minst ett nytt skille er dokumentert som tidligere uskjelnelig under den eldre grammatikken og blir skjelnelig med den nye. Falsifiser med alternative modeller som oppfyller de samme premissene men ikke får samme videreføring.

## Reproduksjon og faglig kilde
`experiments/differentiation_2026_10_22/tuva_operational_quotient_no_go.py` standard Python. Lokalt PASS: N=2..9; ultrametrikk/trekant N=2..7; cycle p=2,3,5; eksplorasjon for eps=0,1/100,1/20,1. GitHub Actions ikke verifisert.
- Myhill-Nerode og behavioral equivalence: https://cs.ru.nl/~jrot/coalg18/coalg-lect13.pdf
- Generell partisjonsraffinering og skjelneformler: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2021.32

## Etterkontroll — kontinuitet og lokal balanse velger IKKE dynamikken

Ta den samme representerte rettede 4-ringen og dens insidensmatrise B; `L=BBᵀ` har eksakte egenverdier `(0,2,2,4)`. Anta *lokal balanse* `q_dot=-Bj`, og spør hva som følger om man IKKE allerede har utledet fluksloven.

Tre gjensidig ulike, men balansekompatible lukninger:
1. **Diffusjon** `j=κ Bᵀq` → `q_dot=-κLq`; ved κ=1 er ikke-null modalvekst `-2,-2,-4`.
2. **Relakserende fluks** `τ j_dot+j=κBᵀq` → `τ q_ddot+q_dot+κLq=0`; ved τ=κ=1 og L-eigenverdi 2 gir modalrøtter `(-1±i√7)/2`; ved λ=4 gir `(-1±i√15)/2`.
3. **Reversibel flukslov** `j_dot=c² Bᵀq` → `q_ddot=-c²Lq`; ved c=1 gir λ=2 `±i√2`, λ=4 `±2i`.

Alle tre bevarer `Σ_i q_i` på en lukket graf fordi `1ᵀ B=0`. Den samme lokale balansen og samme graf gir både dempet diffusjon, relakserende oscillasjon og udempet bølgemodus. Dette er eldre, allerede kjent GTRCM-DER fra transportprogrammet, her brukt som eksplisitt **modellseleksjonsfalsifikasjon** av en påstått full fysikkutledning.

Ingen av de tre lovene ble generert fra P0/D0. Å hevde at kontinuitet *alene* gir bølger, fysiske hastigheter, treghet eller universell gravitasjon ville bevise for mye. Det gjenstående GEN-kravet er en virkningsbegrunnet utvelgelse av flukslov, skala, koblinger, relevante observables og eksperimentelle tester. Egenverdier og vekstrater er for en matematiske prøveparameter, ikke fysisk egen tid.

## Etterkontroll 2 — lokal Γ i stedet for et globalt «alle mulige» uten ekstra bevis

For et matematisk PARTIELT regime kan ikke alle ord i A* antas tilgjengelige fra enhver organisering. Tilordne derfor hver aktuell historisk organisering h en prefixlukket mengde `Gamma[h]⊆A*` av **faktisk tillatte** framtidige kontrollord i denne representasjonen. En betinget respons `F_h(w)` er definert bare når `w∈Gamma[h]`.

Definer
```
h ≈ h' iff (Gamma[h]=Gamma[h']) AND
          (for all w in Gamma[h]: F_h(w)=F_h'(w)).
```
For enhver handling a som er tillatt i begge, krever vi den essensielle konsistensbetingelsen `Gamma[ha]={w: aw∈Gamma[h]}` samt `F_ha(w)=F_h(aw)`. Med denne *forutsatte* videreføringskonsistensen følger `h≈h' => ha≈h'a` ved prefiksargument. Dermed er en partiell operativ kvotient mulig uten å hevde at alle handlinger kan utføres fra alle organiseringer.

**Status:** Dette erstatter den totalt tilgjengelige A*-modellen med lokale domener, men utleder IKKE Γ, alfabetet A, selve reaksjonsreglene eller den relevante fysiske betydningen. Det er en styrket matematisk REP/DER og en tydeligere grense for fysisk GEN.

Hvis to historiske organiseringer har samme output for alle felles realiserbare ord, men **ulike tilgjengelige ord**, er de nå differensiert av forskjellen i genererbarhet. Dette samsvarer med GTRCMs «NEI vs ikke-NEI vs JA» bare på regimerepresentasjonsnivå; man må ikke forveksle matematiske mulighetsmengder med ontologisk nødvendighet.
