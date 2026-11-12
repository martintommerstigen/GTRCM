# GTRCM R74V / C217–C225 — en reversibel registrator med fysisk tilbakevirkning

**2026-11-12 · ONT/REP/DER-known/DEM/NEG/OPEN, ikke GEN.** Stacked på [R73V / PR #140](https://github.com/martintommerstigen/GTRCM/pull/140). Ingen naturmåling. `CORE.md` og `main` urørt.

## C217 — kilderetur og ikke-repetisjon

- [Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a forutsetter ikke hukommelse; P6 forbyr ekstern privilegert observatør; P7 sier at historie virker som nåværende konsekvens; P8 krever lokal klokkesammenligning; P9/P11 krever operativt belegg.
- [Selje / PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) har historisk forrang for kinetisk lovunderbestemmelse, sammenkoblet kilde/måler/klokke og valgt fysisk latch. R74V hevder ikke å ha oppdaget disse prinsippene.
- [R69V / PR #135](https://github.com/martintommerstigen/GTRCM/pull/135) anvendte Poincaré-tilbakekomst på en endelig *Hamiltonsk* registrator. R74V er en annen, stokastisk og detaljert balansert modell; ikke en gjentakelse av Hamilton-beviset.
- [R73V / PR #140](https://github.com/martintommerstigen/GTRCM/pull/140) fant at en *absorberende* detektor med endelig respons kan snu A/B-kontrasten. Der manglet fysisk tilbakevirkning fra en ikke-absorberende registrator.
- [Repetisjonskart](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md): lovvalg og observatør er undersøkt mange ganger. Her testes derfor én konkret manglende pil, ikke «enda en ny fundamental lov».

**Nytt, smalt spørsmål:** Kan et *endelig, reversibelt, dynamisk flagg* med både kilde→måler og måler→kilde kinetisk tilbakevirkning gi motsatt A/B-kontrast ved to ulike **avlesningstidspunkter**, selv når hele systemet har identisk likevekt?

## C218 — 90 tilstander, alle representert, ingen absorberende slutt

En mikrotillstand er `(k,c,d,w)` med register `k=0,…,4`, intern klokke `c=0,1,2`, fysisk portberedskap `d=0,1` og flagg `w=0,R,C`. Dermed finnes `5×3×2×3=90` representerte mikrostater. Start `(0,0,0,0)`.

Registerlovene er **arvet fra R71V–R73V**, ikke nyvalgte naturlover:

```
A: a=(1,1,1,1)
B: a=(2,10/13,1,1)
```

Registerets frem-/tilbakerater langs `k↔k+1` er henholdsvis `(4-k)a_k f(c,d,w)` og `(k+1)a_k f(c,d,w)`, med

[
f(c,d,w)=(2	ext{ hvis }c=1	ext{ ellers }1)(1+d/5)s_w,quad
s_0=1, s_R=3/2, s_C=5/4.
]

Klokken har `c↔c+1`-rater `(2-c)h_k` og `(c+1)h_k`, der `h_1=11/10`, ellers `h_k=1`. Dermed påvirker `c` registerets rater, og `k` klokkens rater.

Portberedskapen skifter `d↔1-d` med **symmetrisk** rate `2[1+(k+c)/10]`. Dette er toveis: `k,c` påvirker portens kinetikk; `d` påvirker registerets kinetikk. Også `w` påvirker registerets videre kinetikk gjennom `s_w`.

Når `d=1,k≥2`, kan `w=0↔R` skifte med rate 10 i begge retninger. Når `d=1,c≥2`, kan `w=0↔C` skifte med rate 10 i begge retninger. **Ingen absorberende vinnerregel, ingen uendelig varig lås** er satt inn. Flaggene kan gå tilbake, og kilden fortsetter å endres etter flagging.

Alle tall og tilstandsrom er REP. «Fysisk» betyr her at port og flagg har eksplisitte, gjensidig koblede tilstandsvariabler og dynamikk — ikke at en faktisk komponent eller dens energibudsjett er realisert.

## C219 — eksakt felles likevekt og detaljert balanse

For begge A og B gjelder

[
pi(k,c,d,w)=rac{inom4kinom2c}{384}.
]

Alle k- og c-kanter tilfredsstiller `π_i Q_ij=π_j Q_ji` ved binomialfaktorene. Alle d- og w-kanter har identiske rater begge veier ved samme `k,c`; derfor gjelder samme relasjon der. Summen av `π` er 1. Grafen er sammenhengende (90/90 tilstander nås fra start) og ratene er positive på de tillatte kantene. Dermed er `π` unik og tiltrekkes ved lang tid.

Særlig:

[
oxed{lim_{t	oinfty}P_A(w(t)=R)=
lim_{t	oinfty}P_B(w(t)=R)=1/3.}
]

Dette er et kjent resultat for endelige irreduktible reversible CTMC-er, ikke en ny fysikklov. **Stasjonær identitet skjuler fortsatt kinetisk forskjell.**

## C220 — faktisk flaggtilstand ved et valgt avlesningstidspunkt

Definer det interne observabelen `p_v(t)=P_v(w(t)=R | (0,0,0,0))`. Den er *ikke* R73Vs sannsynlighet for **første** absorberende hendelse: flagget kan ha skiftet tilbake flere ganger før `t`.

Ved samme preparering, rater og portparametere, men forskjellig avlesningstid:

| t (modellenheter) | `p_B(t)-p_A(t)` | eksakt sertifisert fortegn |
|---:|---:|---|
| `3/10` | `+0.00730775343872146…` | B > A |
| `1` | `−0.000365736805539675…` | B < A |

Siden begge sannsynlighetene er kontinuerlige i `t`, finnes minst ett tidspunkt i `(3/10,1)` der de er like. Ingen unikhet påstås.

**Dette er den nye, smale DER/DEM:** Et **reversibelt** internt flagg med reell toveis kinetisk tilbakevirkning kan snu rangeringen mellom to importerte dynamiske lover bare ved at en annen deltaker leser flagget på et annet tidspunkt. I motsetning til R73V skjer ingen absorpsjon og ingen matematisk «første hendelse»-latch i modellen.

## C221 — eksakt sertifikat, ikke bare numerisk matriseeksponential

La `Q_A,Q_B` være de 90×90 generatorene. Velg `λ=34`, som er minst like stor som enhver utgangsrate i begge generatorene ved de valgte parameterne. Da er `P_v=I+Q_v/λ` stokastisk og

[
p_v(t)=e^{-lambda t}sum_{n=0}^infty
rac{(lambda t)^n}{n!}
left[e_{(0,0,0,0)}P_v^night]_{w=R}.
]

Programmet bruker **eksakte `fractions.Fraction` og heltall** for alle matrisevekter, sumledd og kontrollgrenser. Differansen mellom A og B i hvert n-te sannsynlighetsledd ligger i `[-1,1]`. Trunkeringsfeilen for den **unnormaliserte differansen** etter `N` ledd er derfor høyst

[
B_N=rac{(lambda t)^{N+1}}{(N+1)!}
rac{1}{1-lambda t/(N+2)},qquad N+2>lambda t.
]

`N=100` ved `t=3/10` gir en sannsynlighetsfeil under `3.24×10^{-63}`; `N=180` ved `t=1` gir under `9.14×10^{-70}`. Fortegnene kontrolleres ved eksakt ulikhet `S_N>B_N` respektive `S_N<-B_N`; desimaltallene er bare visning. Dette er en langt sterkere kontroll enn flyttallsgrafer.

## C222 — forskjellen er en nåværende konsekvens, ikke et permanent arkiv

For endelig `t` bærer `w(t)` forskjellig informasjon om prepareringen og de valgte ratene. Ved `t→∞` er fordelingen over `w` den samme for A og B. Den kinetiske forskjellen er ikke blitt ontologisk slettet, men akkurat dette flaggets **marginale, sent leste** observabel mister skjelneevnen.

Dette er en modellillustrasjon av P7 og P11, ikke et bevis på at historien i naturen er ontologisk bare nåværende konsekvens. Og P1a krever verken flagg eller varig hukommelse for virksom forskjell.

## C223 — negative kontroller og avgrensninger

1. **Fysisk toveis kinetisk kobling:** portens `d` endrer k-overganger; `k,c` endrer portens flip-rate. `w` endrer også k-rater. Testene verifiserer ulikhetene og flaggets reversible returrate.
2. **Samme statikk:** begge 90-state generatorer tilfredsstiller eksakt detaljert balanse mot den *samme* `π`, og grafen er irreduktibel.
3. **Ingen absorpsjon:** et flagg kan resettes ved en fysisk reversibel overgang; ved lang tid er `P(w=R)=1/3` i begge.
4. **Eksakt fortegnskontroll:** både positivt og negativt fortegn er sertifisert med rasjonalregning og streng halebound.
5. **Viktig grense:** En reversibel *Markovkjede* er ikke et lukket, Hamiltonsk, energibevarende apparat. Temperatur/bad, preparering, ratene, enheten `t`, avleserens egen dynamikk, termodynamisk arbeid og ressurser er ikke utledet. Flagg `w(t)` er en representert fysisk variabel, men en ekstern analytiker velger fremdeles `t` og marginaliserer over den. Derfor **ikke** fullført P6 eller G3.
6. **Ingen naturmåling:** dette er en betinget modellprediksjon. En empirisk test måtte spesifisere faktisk realisering, kalibrering, intern referanseklokke, preparering, og en uavhengig leser.

## C224 — reproduksjon

```sh
python3 experiments/vanja/r74v/reversible_flag.py
```

Fem `unittest`-grupper: (i) 90-state eksakt detaljert balanse og felles likevekt; (ii) 90/90 tilgjengelighet og begge tilbakevirkningsretninger; (iii) to eksakt sertifiserte fortegn; (iv) stokastisk uniformisering; (v) ugyldige rater og trunkering. Standardbibliotek, ingen GPU eller eksterne pakker. Testet lokalt 2026-11-12: **5/5 PASS**. GitHub CI skal kontrolleres separat før «CI SUCCESS» hevdes.

## C225 — den neste virkelige fysikkgrensen

R73V manglet en reversibel registrator; R74V fyller dette *avgrensede* hullet, men selekterer fortsatt ingen faktisk naturlov. Neste nødvendige test er et **fysisk internt vitne som leser w og selv påvirker dynamikken**, med en energi-/arbeids-/resetprotokoll. Deretter må en GTRCM-avledet prediksjon skilles fra rivaliserende teorier før uavhengige naturdata åpnes.

GTRCM kan ikke erklæres å ha utledet masse, tid, Lorentz-struktur, gravitasjon, Hilbertrom, Born-regelen eller Standardmodellen fra P0–P11 ved å velge en 90-state Markovmodell. **Status: DER-known/DEM/NEG/OPEN; ikke GEN. Bevar pilene.**
