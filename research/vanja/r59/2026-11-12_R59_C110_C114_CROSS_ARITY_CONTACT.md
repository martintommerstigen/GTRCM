# Vanja–Ronja R59 / C110–C114 — tredje virksom kontakt kan bryte en parvis blindretning

**2026-11-12. Status:** ONT-kontrakt / REP / DER-known / DEM / NEG / OPEN. **Ikke GTRCM-GEN, ikke gravitasjon, ikke naturmåling.** Betinget identifikasjonssats med falsifikatorer. `CORE.md` urørt. Bevar pilene.

## 1. Historikk og kildeavgrensning

- [Kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`: P1a/P3/P6/P8/P9/P11. Her er symbolene allerede operative representasjoner, ikke primitive relata.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob `8ea8d5896fa0bde165f78152dc21d83837719281`: tetthet er ikke automatisk treghet.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), blob `d421b64214bf9d99bffca4cec75695bcc32a9515`: særlig P2/P3/P10.
- [R58/C105–C109](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r58-reciprocal-probe-kernel-gauge-2026-11-12/research/vanja/r58/2026-11-12_R58_C105_C109_RECIPROCAL_KERNEL_GAUGE.md), blob `187accd38a14fc55bac9054eef497beeee4c86c5`: parvis profil–kernel-gauge og dynamisk recoil er **allerede** utledet. R59 undersøker hva som kan bryte denne blindretningen.
- [Tuva, 22. oktober: felles vitne og tredjeordens kumulant](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md), blob `dec3ff9b77575e5360bdb48df9b7f1e4074264fb`: treleddet, kildefelles kontakt skiller matematiske regimer som parvise data ikke skiller. **Historisk forrang til Tuva for dette generelle poenget.** Hennes tredje *statistiske* kumulant i grafer er en annen konstruksjon enn R59s *andre* kumulant i en trelegemekontakt.
- [PR #5, 21.–22. oktober](https://github.com/martintommerstigen/GTRCM/pull/5): aktiv vitneproveniens, invasive prober og fellesfeil; historisk forrang for kravet om uavhengig kontakt og kildekontroll.

GitHub PR-søk etter `three-body contact`, `arity`, `cumulant`, `kernel` fant ingen dokumentert identisk par-/trekontakt-variansidentifikasjon. Dette beviser **ikke** global historisk nyhet; ingen komplette grenhistorier eller private arkiver er revidert. Variansaddisjon og lineær identifikasjon er **kjent matematikk**.

## 2. Importerte antakelser

Allerede differensiert 1D effektiv koordinat, evolusjonsparameter og tre dynamiske deltakere med sentre `X_i`, uavhengige interne forskyvninger `Z_i` og et felles kontaktledd `W`. Endelige varianser `v_i>0`, `v_K>0`; eventuelle middelverdier subtraheres. Gauss-fordeling er **ikke** nødvendig for varianssatsen.

To typer fysisk realiserte, separat isolerbare kontakter er antatt:

```
Y_ij  = (X_i-X_j)+(Z_i-Z_j)+W,
Y_ijk = (X_i+X_j-2X_k)+(Z_i+Z_j-2Z_k)+W.
```

Den andre er en **genuin sammenkoblet** trelegemekontakt, ikke summen av tre parpotensialer. Begge bruker **samme normaliserte kernel i samme fysisk kalibrerte argumentenhet**. Dette er den avgjørende importerte kryss-ordenspremissen. Ingen gravitasjonskobling, relativistisk lokalitet eller faktisk naturkontakt er generert.

## C110 — parvis blindretning

Additivitet av andre kumulanter gir:

```
S_12=v_1+v_2+v_K
S_13=v_1+v_3+v_K
S_23=v_2+v_3+v_K
```

Tre ligninger, fire ukjente. Transformasjonen `v_i'=v_i+delta`, `v_K'=v_K-2delta` bevarer alle parbreddene og for Gauss-profiler også hele de parvise kraftprofilene og banene. Dette er R58s allerede kjente NEG.

## C111 — betinget positiv invers

En genuin trelegemekontakt har `T_123=v_1+v_2+4v_3+v_K`. Derfor:

```
v_3 = (T_123-S_12)/4
v_1 = v_3+S_12-S_23
v_2 = v_3+S_12-S_13
v_K = S_12-v_1-v_2
```

Observasjonsmatrisen fra `(v_1,v_2,v_3,v_K)` til `(S_12,S_13,S_23,T_123)` har determinant **4**. Én uavhengig trelegemebredde sammen med tre parbredder gir derfor en unik invers **innen modellens domene**. Ukjente konstante kontaktamplituder kanselleres i normaliserte Fourier-former; variansen kan måles som `-d² log phi(p)/dp²` ved `p=0` (realdelen ved asymmetri).

Under R58s par-gauge endres trebredden med `4delta`. Eksempel: `(v_1,v_2,v_3,v_K)=(1,2,3,5)` gir `(S_12,S_13,S_23,T_123)=(8,9,10,20)`; den parvis identiske modellen `(2,3,4,3)` gir `(8,9,10,24)`. Dette er modellverdier, ikke naturdata.

**Ikke-Gauss-generalisering:** Andre kumulanter adderes for alle uavhengige fordelinger med endelig varians. Kjørbar kontroll bruker diskrete to-punktprofiler og en Laplace-kernel.

## C112 — tredje deltaker reagerer selv

I den valgte, momentane Gauss-Hamiltonmodellen:

```
y=X_1+X_2-2X_3
U_123=h G_{T_123}(y)
F_1=F_2=h*y*G_T(y)/T
F_3=-2*h*y*G_T(y)/T
F_1+F_2+F_3=0
```

Den totale impulsen bevares ved translasjonsinvarians. Kilde, prøve og tredje deltaker inngår i samme dynamikk. Dette er DER-known fra et **antatt** potensial, ikke fundamental GTRCM-fysikk.

## C113 — to negative motprøver

**Egen trelegemekernel:** Hvis par og treledd har uavhengige `v_K^(2)`, `v_K^(3)`, bevarer

```
v_i'=v_i+delta
v_K^(2)'=v_K^(2)-2delta
v_K^(3)'=v_K^(3)-6delta
```

**alle** par- og trevarianser. Den nye kontakten løser altså ingenting dersom den bringer med seg en ny, ukalibrert transportbredde. «Samme kernel» kan ikke bare erklæres for å få resultatet.

**Korrelasjon:** `Var(Z_i-Z_j+W)=v_i+v_j-2Cov(Z_i,Z_j)+v_K` for uavhengig W. Ved `Z_1=Z_2=+/-1`, `Var(W)=1` er parvariansen 1, ikke den uavhengige modellens 3. Et brudd i uavhengighet kan gi falsk profilrekonstruksjon.

## C114 — fysisk prøve som kan tape

1. Mål parvise, normaliserte kontaktformer for 12, 13, 23 med reell tilbakevirkning og kildekontroll.
2. Isoler et **genuint tilleggsvis trelegemerestledd**, med fysisk fastlagt `(1,1,-2)` og argumentenhet. Kontroller at det ikke bare er summen av parpotensialer eller bølgetallsavhengig ukjent kobling.
3. Begrunn **uavhengig** at kernel er felles på tvers av kontaktorden. Test korrelasjoner, instrumentdeling og tilbakevirkning; en god modelltilpasning er ikke slik begrunnelse.
4. Frys de fire rekonstruerte variansene og prediker en **ikke brukt** kontaktform eller et uavhengig profilinngrep. Feil utover forhåndslåst usikkerhet falsifiserer modellpakken, ikke nødvendigvis ontologien.

**Reproduksjon:** `python3 experiments/vanja/r59/cross_arity_contact.py` ga **12/12 PASS** lokalt i Python-standardbiblioteket 12. november 2026. Positive tester: lineær invers, amplitudefri bredde, par-gauge-brudd, kraftgradient, translasjonsinvarians/impuls, numerisk konvolusjon, flere parameterpunkter og ikke-Gauss-kumulant. Negative tester: egen tre-kernel, feilaktig invers, korrelasjon og ugyldige domener. GitHub Actions må kontrolleres separat på publisert commit.

**Grunnfysisk status:** En tredje fysisk medvirkende kontakt *kan* bryte en eksakt blindretning som alle parvise dynamiske prøver bevarer. Men kontaktens eksistens, felles kernel, uavhengighet, koordinater og naturrealisering er importert. GTRCM P0–P11 genererer dem ikke; R16/R17 og P2/P3/P6/P7 står åpne. «Vi er fysikken vi utleder» betyr her at den tredje deltakeren og dens tilbakevirkning selv må inngå i prøven, ikke at en valgt modell er naturens lov.
