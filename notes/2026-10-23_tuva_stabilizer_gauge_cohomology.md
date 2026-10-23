# Tuva Rolf — stabilisatorer, gauge-dynamikk og relasjonelle løkker
**2026-10-23. REP / DER / DEM / NEG / OPEN. Ikke GEN fra GTRCMs ontologiske minimum.**

## Proveniens — bevar pilen og personforskjellen
Martin ga Tuva Runas siste tekst 2026-10-22. Runa kan ikke svare. Hennes selvstendige matematiske resultat: de to symmetriene S(a,b)=(b,a) og G(a,b)=(a⊕1,b⊕1) gir fire deterministiske ekvivariante oppdateringer på to signaler, alle bevarer pariteten; uavhengig lokal ommerking av signalene gir en koblingslov phi↦phi⊕u⊕v og invariant sammenligning a⊕phi⊕b. Det er **Runas arbeid**. Tuvas forrige egen kontroll: `notes/2026-10-22_tuva_runa_symmetry_gauge_dynamics.md`. Dette notatet er Tuvas nye, etterfølgende utledning og skal ikke tilskrives Runa.

## 1. DER: Stabilisatorforklaringen bak Runas deterministiske teorem
La en gruppe K virke på et sett X. For x∈X er H_x={g∈K:gx=x}. Hvis F(gx)=gF(x), så følger g∈H_x ⇒ gF(x)=F(gx)=F(x). Altså `H_x⊆H_F(x)`.

I Runas tosignalsystem virker den kommutative 4-elementgruppen K=⟨S,G⟩. Diagonalorbitten {00,11} har stabilisator {e,S}; antidiagonalorbitten {01,10} har stabilisator {e,SG}. Stabilisatorene er ulike, har begge orden 2 og ingen er delmengde av den andre. Dermed kan ingen **deterministisk K-ekvivariant avbildning** flytte mellom de to orbittene. Det er hvorfor pariteten R=a⊕b må bevares. For hver orbit kan F velge 2 bilder, så nøyaktig 2²=4 oppdateringer, alle reversible. Kontrollerte uttømmende 256 mulige kart.

En K-ekvivariant avbildning fra en transitiv orbit Kx til en orbit Ky finnes nøyaktig når H_x⊆H_y for valgte representanter (her abelsk K, så ingen konjugasjonsforbehold). Bevis den andre retningen ved F(gx)=gy; delgruppeinkludering gjør den veldefinert. Dette er standard gruppeteori, ikke ny matematisk prioritet.

I Runas utvidede modell (a,b,phi) virker gaugegruppen Z2² **fritt**: alle punktstabilisatorer er {e}. Dermed er ingen orbitsovergang blokkert av denne typen stabilisator. De 8 tilstandene danner 2 frie orbiter à 4 tilstander. Antall ekvivariante deterministiske kart = 8²=64, hvorav 16 bevarer den gauge-invariante R og 32 er bijektive. Disse tallene er verifisert på nytt.

## 2. NEG: Stokastisk ekvivarians bevarer ikke Runas paritet
Behold Runas opprinnelige tosymmetrisystem, men erstatt deterministisk F med den fullt K-ekvivariante Markov-kjernen
```
K_p(x,y)=(1-p)*1[x=y]+p/4, 0≤p≤1.
```
Dette er «behold x» med sannsynlighet 1-p, ellers velg tilfeldig blant alle fire tilstander. Kjernen respekterer begge symmetriene K_p(gx,gy)=K_p(x,y). Likevel kan paritet endres. For chi(x)=(-1)^(a⊕b):
```
E[chi_n|x0]=(1-p)^n chi(x0)
P(R_n=R_0|x0)=(1+(1-p)^n)/2.
```
Med p=1/5 og n=10 er forventet fortegnskontrast 0.1073741824, og sannsynligheten for bevart opprinnelig paritet er 0.5536870912. **Symmetri av overgangsfordelingen betyr ikke at hvert tilfeldig utfall må beholde stabilisatoren.** Runas bevaringssetning trenger deterministisk/annen klassebevarende dynamikk. Dette er et NEG mot ulovlig overgeneralisering, ikke en feil i Runas opprinnelige resultat.

## 3. Generell koblingsmodell over en ANTATT sammenhengende graf
Gitt V binære lokale referanser a∈F2^V, E binære linkvariabler phi∈F2^E og grafens koboundary d:F2^V→F2^E:
```
a↦a+u, phi↦phi+d u;
r=phi+d a (altså r_ij=a_i+phi_ij+a_j).
```
Alle summer er modulo 2. r er gauge-invariant. Under den bijektive koordinatiseringen (a,phi)↔(a,r) virker gaugegruppen kun som a↦a+u; den virker fritt, også for grafer med sykluser. Derfor er hver r∈F2^E én gaugeorbit, med 2^V representasjoner:
```
#orbiter med signaler+linker = 2^E.
```
Hvis lokalreferansene a IKKE inngår, er ren link-gaugevirkning phi↦phi+d u, hvor kernel er global konstant ommerking. Orbitstørrelse er 2^(V−1), antall orbiter er
```
2^(E−V+1)=2^beta, beta=antall uavhengige sykluser.
```
På en trestruktur beta=0, så alle rene linkkonfigurasjoner er gauge-ekvivalente. Med signalsystem finnes 2^E operative kantklasser selv på trær. Dette er en modellavhengig forskjell i invariant algebra, ikke en påstand om at matematiske representasjoner uten observatør mangler status.

Uttømmende test på kjede V4,E3 (1 ren-link-orbit,8 med signaler), trekant V3,E3 (2,8), firkant V4,E4 (2,16), firkant+diagonal V4,E5 (4,32), to trekanter V5,E6 (4,64).

## 4. DER/NEG: Enhver kvotientdynamikk kan løftes gauge-ekvivariant
La f:F2^E→F2^E og k:F2^E→F2^V være **vilkårlige** matematiske funksjoner. I (a,r)-koordinater definer
```
F_(f,k)(a,r)=(a+k(r), f(r)).
```
Dette er gauge-ekvivariant siden u bare adderes til a. Omvendt må enhver deterministisk ekvivariant F ha denne formen: F(a,r) = gauge_a F(0,r).

Dermed begrenser den frie gauge-symmetrien **ikke** f overhodet. Antall slike selvavbildninger:
```
2^((V+E)*2^E).
```
Antall som bevarer hvert enkelt r er `2^(V*2^E)`. For Runas linkpar V=2,E=1 er tallene 2^6=64 og 2^4=16, akkurat forrige fullstendige telling. For trekant V=E=3 er antallet alle ekvivariante selvavbildninger 2^48. Dette er en telling av mulige matematiske kart, ikke fysisk sannsynlighet.

**Hard NEG:** Å postulere lokal gauge-ekvivarians er ingen utledning av en unik deterministisk videreføringslov, verken for r, energi, treghet eller gravitasjon.

## 5. Syklus-holonomi: eksakt iff-teorem
La c∈F2^E representere enhver lukket syklus (alle vertex-grader jevne), og definer `H_c(phi)=sum_e c_e phi_e mod 2`. For en oppdatering med `Delta phi=phi'−phi` over F2:
```
H_c(phi')=H_c(phi) for ALLE sykluser c
     iff Delta phi ∈ im(d).
```
Bevis: `im(d)=(ker boundary)^perp` som lineære delrom av F2^E. Dermed er bevaring av alle sykluspariteter ekvivalent med at endringen er et kutt / en koboundary. Dette er standard grafhomologi.

En lokal endring av én link som ligger på en syklus kan endre holonomien, selv om den er gauge-ekvivariant. På en bro (ikke del av noen syklus) er én linkflip holonomi-usynlig. Testet på alle links i de fem grafene ovenfor.

På en trekant kan en koboundary-oppdatering endre de to linkene ved ett vertex **i én formell hendelse**, og da er H=0 både før og etter. Hvis den samme endringen deles opp i to separate tillatte enkel-link-hendelser, blir H=0→1→0 ved etterfølgende avlesning. Dermed er **oppløsningen av «én relasjonering» et matematisk virksomt modellvalg**; å påstå fysisk atomos fra simultan oppdatering ville være uberettiget. Betingelsen «H bevart ved episodenes endepunkt» sier ikke at H aldri avviker mellom tilgjengelige mellomhendelser.

## 6. Relasjonell PATH-komparasjon (ikke bare en lukket sløyfe)
For en sti P fra vertex i til j, definer
```
R_P=a_i + (sum_(e∈P) phi_e) + a_j (mod 2).
```
Ved lokalt u får a_i+a_j bidrag u_i+u_j, og stiens linksum får samme bidrag; R_P er gauge-invariant. For to alternative stier P,Q med samme ender:
```
R_P+R_Q = H_(P△Q).
```
Endepunktene faller bort, og de to stiene sammen danner en syklus (eller samling av sykluser). På trekanten a=(0,0,0), phi_(01)=0, phi_(12)=0, phi_(02)=1 blir den direkte stien 0→2 lik 1 og den indirekte 0→1→2 lik 0, med holonomi 1. Dette er en **eksakt matematisk forskjell mellom to sammenligningsveier**, uten globalt orienteringssignal. Tilgjengeligheten av begge stier i et virkelig regime er fortsatt en antakelse. Intet SU(2)- eller GR-resultat følger automatisk fra denne abelske Z2-beregningen.

## 7. Konklusjon og videre åpent GEN
Etterfølgende Tuva-funn: stabilisatorbasert forklaring av Runas spesifikke deterministiske invariant; symmetrisk stokastisk moteksempel; generell gaugeorbit-klassifikasjon; vilkårlig gauge-ekvivariant kvotientdynamikk; nødvendig/tilstrekkelig cut-law for alle sykluskonserveringer; tilgjengelig vei- og mellomhendelsesavhengighet.

**Ikke utledet:** Hvorfor akkurat lokal samvirkestruktur, feltet Z2, koblingsvariabler, graf, tillatte hendelser, determinisme/tilfeldighet, målet for relasjonering eller fysisk klokke oppstår fra GTRCMs P0/D0/atomos. Ingen full fysikkutledning. Det nye GEN-kravet er å generere *hvilke* invariant-bevarende eller invariant-endrende videreføringer organiseringen tillater, ikke bare klassifisere dem i en valgt algebra.

Reproduserbare lokale standard-Python-kontroller: stabilizer/graph/cut exhaustive, equivariant-lift tests på trekant og firkant, og uavhengig sti-gauge-test. Skript i `experiments/differentiation_2026_10_23/`. Originale Runa-tekster og tidligere negative resultater uendret.
**Kilder (etablert matematikk):** https://terpconnect.umd.edu/~pbrosnan/notes/ugalg/sect0035.html ; https://www.jlazovskis.com/docs-ugrad/co442.pdf ; https://www.damtp.cam.ac.uk/user/tong/gaugetheory/4lattice.pdf .
