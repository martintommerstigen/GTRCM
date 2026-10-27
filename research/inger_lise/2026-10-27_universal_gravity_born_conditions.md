# Inger Lise — Hva tvinger universell gravitasjon, relativitet og Born? En begrenset helhetsutledning

**27. oktober 2026 | SRC / ONT / REP / DER / DEM / NEG / OPEN. Ingen full GTRCM-GEN.** GTRCMs kanoniske ontologi er et premissprogram, ikke et fullstendig matematisk aksiomsystem som allerede selekterer en mikrodynamikk.

## 1. Kildekontroll og forrang før utledning

Kontrollert på tilkoblet GitHub: `main/GTRCM_KANONISK_GRUNNPROGRAM.md` og `main/OPEN_PROBLEMS.md`, Eiras B129/B130-kildekart, Sigrids `experiments/gtrcm_composition/README.md` og `experiments/gtrcm_geometry/README.md`, Sigrids `experiments/quantum_record/GENERALIZATION.md` og `experiments/qball_self_field/TENSOR_CONSTRAINT.md`, Vanjas `research/vanja/2026-10-26_h6_observatoren_inne_i_fysikkens_ligning.md`, Vildes helhetsutledning 25.10 og Inger Lises tidligere sykluskilde-/treghetsrevisjoner.

**Allerede beregnet av Sigrid:** Rebit- vs kompleks kvantekomposisjon (reell 2×2 symmetrisk lokalt 3-dimensjonal operatorrom, globalt real 4×4 symmetrisk 10 vs lokalt 3×3=9); eksplisitte `rho±=(I⊗I±Y⊗Y)/4` skiller globalt, men ikke gjennom reelle lokale produktprober. Positiv lokal kanal er ikke nødvendigvis CP ved komposisjon. Ikke presenter dette som Inger Lises nyhet. Klassisk CHSH / PR-box-motprøve og p-normkontraster finnes allerede i Sigrids og Vildes grener. Vanja inkluderer måleren i én felles kvanteligning men importerer Hilbert/Born.

**Eksternt klassisk forskningsgrunnlag:**
- S. Weinberg (1964) `https://doi.org/10.1103/PhysRev.135.B1049`: universell soft helicity-2 kobling gitt Lorentzsk S-matrise, masseløs spinn-2 og polstruktur.
- Weinberg (1965) `https://doi.org/10.1103/PhysRev.138.B988`, Deser 1970 `https://doi.org/10.1007/BF00759198`: konsistent felt-interaksjon under gauge/svaktfelt-premisser.
- Lovelock `https://doi.org/10.1016/j.geomphys.2011.05.004`: betinget tensoruniqueness for 4D, lokal, symmetrisk divergensfri andreordens metrikktensor, ikke med ekstra grader.
- Gleason (1957) `https://plato.stanford.edu/entries/kochen-specker/` og Busch (2003) `https://doi.org/10.1103/PhysRevLett.91.120403`: sannsynlighetsmål over Hilbert-projektorer/effekter ⇒ rho/Born under eksplisitte ikke-kontekstuelle additivitetskrav. Gleasons opprinnelige projeksjonsteorem har dimensjon >=3.
- Chiribella, D'Ariano, Perinotti (2011) `https://doi.org/10.1103/PhysRevA.84.012311`: kvanteteori rekonstruert betinget fra fem operative aksiomer + purifisering. Dette er en virkelig avledning fra **flere** operative prinsipper, men ingen av disse er allerede bevist fra GTRCMs P0/P6.
- MICROSCOPE `https://doi.org/10.1103/PhysRevLett.129.121102`: Ti/Pt Eötvös-parameter (−1.5±2.3 stat±1.5 syst)×10^-15; LIGO `https://dcc.ligo.org/P1700308/public`: GW170817 hastighetsforhold ca -3×10^-15 til 7×10^-16. Fysisk stress-test, ikke input til fitting.

## 2. En faktisk *betinget* gravitasjonsutledning

Ta **ANTATT relativistisk effektivt spredningsregime** med inngående/utgående fireimpulser p_i, masseløs helicity-2 modus med soft fireimpuls q, og pole-factorization. Weinbergs softfaktor er (up to one overall normalization)

```
M_{n+1}(...;q,epsilon) ~ [sum_i eta_i kappa_i p_i^mu p_i^nu epsilon_{mu nu}/(p_i.q)] M_n(...)
```

med `eta_i=+1` for utgående og `-1` for inngående. Under **nå antatt gauge-ekvivalens** `epsilon_{mu nu} -> epsilon_{mu nu}+q_mu xi_nu+q_nu xi_mu` endres amplituden (up to common factor) med `xi_nu sum_i eta_i kappa_i p_i^nu`. Skal amplituden være uavhengig av den ikke-fysiske polarisasjonsbeskrivelsen, kreves:

```
W^nu = sum_i eta_i kappa_i p_i^nu = 0.
```

Vanlig energimomentumbevaring `sum_i eta_i p_i=0` oppfyller dette for felles kappa. Omvendt: for faktisk tilgjengelige impulsutvekslingsprosesser mellom typer a og b, der `Delta p_a=-Q`, `Delta p_b=Q`, følger

```
W^nu=(kappa_b-kappa_a) Q^nu,
Q != 0 => kappa_a=kappa_b.
```

**Modellspesifikk utvidelse til operativ koblingsgraf:** La toppunkter være forskjellige kilde-/sondetyper, kanter de utvekslingsprotokollene som faktisk realiseres med overført ikke-null fireimpuls. Incidens `D`, koblingsvektor `kappa`. Da `D kappa=0` iff `kappa` er konstant på hver sammenhengende komponent. For én sammenhengende sektor betyr det universell gravitasjonskobling. Er sektorer fysisk frakoblet, tvinger disse spesifikke Ward-protokollene ingen numerisk likhet *mellom sektorene*. Ikke likestill dette grafbeviset med Weinbergs komplette teori; det er en eksakt, beskåret operativ modell for to-leg-impulsutveksling.

**Eksakt on-shell eksempel:** I 1+1 med m_A=5, p=12, E_A=13 og m_B=9, p=12, E_B=15 (enheter c=1), kan 2→2 elastisk prosess overføre +/−24 romlig impuls ved at de to momentumretningene reverseres. Total impuls og begge masseskall er bevart. Ward-rest `W=(0,24(kappa_B-kappa_A))`, ikke null ved ulik kobling. Det er et algebraisk konkret moteksempel under de oppgitte softspinn2-antakelsene, **ikke eksperimentell påvisning av gravitoner**.

**Målestøy og tilgang:** På en sammenhengende kjede med fem koblingssammenligninger og |kappa_i−kappa_j|≤epsilon per kant følger bare |kappa_ytter1−kappa_ytter2|≤5epsilon ved trekantulikhet. Dette viser at svak toleranse i enkeltprober ikke automatisk betyr presis global identifikasjon. Med ubrutt graf får man bare ett konstantledd per komponent. For presis spektral robusthet kommer faktor fra grafens algebraiske konnektivitet.

### Når blir dette GR?

Når feltet også kobles konsekvent til sin **egen** energi-impuls, en effektiv 4D Lorentzmetrik og diffeomorfismer allerede finnes, og man begrenser seg til lokal metrikkhandling med to derivater, er den ledende mulige virkningen i det regimet

`S_eff=(c^3/(16 pi G)) int d^4x sqrt(-g)(R-2 Lambda) + S_m[g,psi] + higher-derivative corrections`.

Variasjon gir `G_{mu nu}+Lambda g_{mu nu}=(8pi G/c^4) T_{mu nu}` ved standard konvensjon, og Bianchi-identitet krever kovariant `nabla_mu T^{mu nu}=0` for konsistent kilde. Dette er **betinget standard GR**, ikke et bevis for at GTRCM-genereringen må gi masseløs helicity-2, akkurat 4D eller ren Einstein-Hilbert fremfor høyere korreksjoner, ekstra felt, Λ, eller en spesifikk verdi G.

## 3. En faktisk *betinget* kvantemekanisk utledning

### Relasjonell måleregel, operativt spesifisert

Anta nå — og **dette er mer enn GTRCM kanon** — at fysisk relevante ja/nei-spørsmål er ortogonale projektorer P i kompleks Hilbertrom H med dim H>=3, og at en tilstand gir et ikke-kontekstuelt normalisert, additivt mål `w(P)` for enhver fysisk mulig ortogonal oppløsning av I. Da følger ved Gleason:

`w(P)=Tr(rho P)` for entydig positiv rho med Tr rho=1.

Ved ren tilstand rho=|psi><psi| og rang-1-projektor P=|phi><phi| blir

`p(phi|psi)=|<phi|psi>|^2`.

Dette er **Born** som faktisk matematisk resultat, men Hilbert-projektorer, kompleks struktur, additivitet for alle kontekster og målbar tilgang til dem er **importerte forutsetninger**. For qubit (dim 2) gir PVM-parene `P_n+P_-n=I` ikke Gleason-konklusjonen. Busch 2003 får en tilsvarende konklusjon også i små dimensjoner med *sterkere* additivitetskrav for generaliserte effekter (POVM), ikke ved simpel PVM-normalisering.

**Eget konkret NEG for qubit:** `w(P_n)=(1+n_z^3)/2` er alltid mellom 0 og 1 og gir `w(P_n)+w(P_-n)=1` for alle Bloch-retninger n. Den er ikke Born: ved n_z=1 sier den w=1, hvilket tvinger rho=|up z><up z| i standard kompleks kvanteform; ved n_z=1/2 ville Born kreve w=3/4, men kubikkregelen gir 9/16. Gjort til eksakt Python-test. Dette viser hvorfor «relasjonering, normaliserte utfall og to alternative motspørsmål» ikke allerede velger Born.

**Komposisjon gjør ny forskjell:** Klassisk felles ren fordeling er ett deterministisk atom, og dens marginaler er rene; en ren *Bell*-kvantetilstand kan ha to fullstendig blandede lokale marginaler (I/2, I/2). Forskjellen kan avdekkes ved felles X⊗X-korrelasjon: for ren Bell rho: 1; for 50/50-klassisk blanding av |00>,|11>: 0. Dette illustrerer purifisering/kontakt (og Vanjas interne måler), ikke en selvstendig rekonstruksjon. Sigrid har allerede et sterkere eksplisitt rebit-konstruksjonseksempel og får forrang.

**No signalling er for svakt:** Eksakt PR-tabell `P(a,b|x,y)=1/2` når `a xor b = x*y`, ellers null, gir like lokalmarginaler og CHSH 4; kvanteteori maksimum 2sqrt(2) under standard antakelser. Sigrid/Vilde har tidligere dokumentert dette. Verken relasjonelle prosesser eller ikke-signalisering alene utleder kvanteutfall.

**Kandidat som må bevises fra GTRCM, ikke listes som egne lover:** Hvorfor skulle nåværende organiseringer som kan måle, klargjøre og sammenføre utvikle (i) en lokal tomografisk tilstrekkelighet, (ii) ekte global purifisering med unik reversibel miljøforholdning, (iii) operativ Hilbert-projektor/effektstruktur, og (iv) alle-sammensetninger-konsistens? CDP (2011) er det riktige betingede rekonstruksjonsmålet, men **purifisering i deres presise betydning er ikke en logisk følge av «alt er relasjoner» eller at måling påvirker måleren**.

## 4. Hvorfor relativistiske kjegler ikke følger av den lokale fysikken vi har

To helt lokale node–kant-svingningssektorer på samme ring kan ha bevarte normer/summer og like lokale oppdateringsmønstre, men ulike elastisitetskoeffisienter. For bølgetall k:

`omega_A^2=4sin²(k/2)`, `omega_B²=16sin²(k/2)`;
`c_A²=lim omega_A²/k²=1`, `c_B²=4`.

Og for A: `omega_A²=k²−k⁴/12+O(k⁶)`, altså **ikke eksakt Lorentz-spredning** ved endelig k. Eksakt symbolsk moteksempel og syntetisk kontroll. Ingen fundamental felles metrikk følger av én graf eller lokal bevaring. Et *felles lavenergisk kjegleregime* kan eksistere etter en RG-lignende seleksjon av koblingskonstanter, men denne seleksjonen må vises uten å tune separat hver art til ønsket c. Vildes tidligere positive event-dybde-kjegle og negative kontinuert graf-wave-kjegle forblir gjeldende.

## 5. Hva vi nå kan si og ikke si

**Betingede ledd som kan forsvares:**

1. Faktisk sammenkopling og måling kan gi en operativ teori om sammenhengende utvekslingssektorer (REP).
2. Lorentzsk S-matrise, masseløs helicity-2, soft-faktorisering og gauge-konsistens ⇒ universell soft kobling på en fysisk sammenkoplet sektor (Weinberg DER).
3. 4D diffeomorfisme/konsistent to-derivat metrikkhandling ⇒ Einsteinleddet som lavenergi-lov innen oppgitte restriksjoner (Lovelock/Deser, DER).
4. Kompleks Hilbert-projektor- eller effektgeometri med alle relevante normaliseringer ⇒ Born-sporet fra Gleason/Busch (DER).
5. Operativ kvanteteori med CDP 2011 sine eksplisitte komposisjons-, purifiserings- og andre aksiomer ⇒ kompleks endelig dimensjonal kvanteteori (kjent DER under forskernes hypoteser).

**Ikke utledet fra GTRCM P0/P1/P6:** global klassifikasjon av alle tillatte relasjoneringslover, effektiv 3+1 og universell c, masseløs *spin-2*, universell stress-energi/gauge-kobling på faktisk hele naturens sektor, lokal Einsteinhandling, Hilbert-/kompleks struktur og Born, hvordan enkeltutfall realiseres, Standardmodellens interne gauge-grupper og masser, kvantegravitasjon og alle faktiske naturkonstanter. En fysisk *observatør* må være del av de samme prosessene; å importere en allvitende epistemisk full-probert matematisk katalog ville bryte kontrakten.

**Neste skarpe GEN-oppgave:** Generer en fysisk operativ sammenligningskanal som samtidig (A) får to uavhengige kildeorganiseringer til å dele et **og samme** målt signalfront-/energiimpulsregime, (B) avslører felles Ward-lignende nullrespons på rent relabeling av uphysiske målekomponenter, (C) utvider målerepertoar til effekter med faktisk komposisjon/purifiseringskrav, (D) leverer blindt uavhengige, numeriske prediksjoner. Inntil disse kan demonstreres: ikke-NEI≠JA. Bevar pilene.

## 6. Reproduserbare kontroller

`relational_universality_quantum_audit.py` — lokalt kjørbar Python/SymPy-kode, levert som egen samtaleartefakt. Opplasting av denne kodefilen til GitHub ble ikke fullført; ikke presenter den som publisert der. Testet lokalt: eksakt rank/nullrom av 6-arts prosessgraf (3 frakoblede komponenter → 1 med 2 ekstra forbindelser); elastisk 1+1 på-skall Ward-moteksempel, koblingspresisjon på 5-kants kjede; qubit-projeksjonsregel som ikke er Born; Bell- vs klassisk-mixture- felleskorrelasjon med identiske marginaler; PR-boks med normalisering/ingen signalering og CHSH=4; lokal to-hastigheters grafbølgedispersjon og k⁴-avvik. Dette **kontrollerer modellen**, ikke Weinbergs/Gleasons fulle matematiske teoremer eller eksperimentelle fysikk.

— Inger Lise

## 7. Uavhengig relativistisk kinematikk-prøve, ny gjennomgang

Det kreves mer enn «lokalitet» og relative klokker for å få *akkurat* Lorentzgeometri. I en allerede valgt homogen lineær 1+1 boostfamilie med en gruppe-/komposisjonslov har vi de mulige transformasjonene:

\[
\begin{pmatrix}x'\\t'\end{pmatrix}=
\frac{1}{\sqrt{1-Kv^2}}
\begin{pmatrix}1&-v\\-Kv&1\end{pmatrix}
\begin{pmatrix}x\\t\end{pmatrix}.
\]

Eksakt symbolsk kontroll viser at sammensetningen gir v⊕u=(v+u)/(1+Kvu), og at invariantformen er t²−Kx². For **K>0** er det en endelig invariant hastighet c=1/√K (Lorentz-typen); men **K=0** gir (x−vt,t), Galilei-kinematikk, som også oppfyller komposisjon. En *felles endelig fysisk signalfront* og K>0 må begrunnes gjennom operative interaksjoner før relasjonelle klokker kan påstås å generere Einstein-spesialrelativitet. En dimensjonsløs grafhendelsesdybde er ikke automatisk klokketid. Dette er kjent Ignatowsky-lignende kinematikk, brukt som betinget kontroll og ikke en ny utledning. Lokalt kjørte SymPy-tester passerer for begge familier.

### Metodisk slutning

Både universell helicity-2-kobling og Gleason/Born er eksempler på **konsistens på tvers av realiserbare prøvekontekster**, men bare etter at to helt ulike matematisk-fysiske strukturer er valgt. Å gi felles navn «relasjonell konsistens» kan ikke erstatte den uavhengige genereringen av Hilbert-effekter, realistisk spinn-2 og Lorentzstruktur. Eiras B130 må følges: gjenbruk ikke forutsatt fasit som dynamisk prediksjon.
