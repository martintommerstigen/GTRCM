# Vanja–Ronja R60 / C115–C120 — geometri-kontrast innen trelegemekontakt

**2026-11-12. Status: ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN, ikke gravitasjon, ikke naturdata. CORE.md urørt.**

## Kilder og nyhetsgrense

- [GTRCM kanon P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) (lest, blob `4d8e511db61d50678c0d60746b4e9693470533fc`): P1a/P3/P6/P8/P9/P11. Koordinater, tid, profiler og kerneler er representasjoner, ikke primitive.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) (lest, blob `d421b64214bf9d99bffca4cec75695bcc32a9515`): særlig P2/P3/P6/P7.
- [R58/C105–C109](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r58-reciprocal-probe-kernel-gauge-2026-11-12/research/vanja/r58/2026-11-12_R58_C105_C109_RECIPROCAL_KERNEL_GAUGE.md) (lest, blob `187accd38a14fc55bac9054eef497beeee4c86c5`): parvis profil–kernel-gauge og dynamisk recoil allerede etablert i modell.
- [R59/C110–C114](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r59-cross-arity-contact-2026-11-12/research/vanja/r59/2026-11-12_R59_C110_C114_CROSS_ARITY_CONTACT.md) (lest, blob `8864d5b256f41a5e812f9703a9b92a3e982d4a8d`): en trelegemekontakt bryter gauge bare ved felles kernel **på tvers av par og treledd**; egen tre-kernel gir ny blindretning.
- [Tuva 22. oktober](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md) (lest, blob `dec3ff9b77575e5360bdb48df9b7f1e4074264fb`): tidligere generelt poeng om kildefelles tredje vitne og statistiske tredjeordenskumulanter. R60s andre kumulant i fysisk trelegemekontakt er en annen konstruksjon.
- PR-/kodesøk etter geometry/contrast/kernel/cumulant fant ingen dokumentert identisk kombinasjon; **ikke** fullstendig historikk eller nyhetsbevis. Variansaddisjon, rang og Noethers teorem er kjent matematikk.

## Antatt fysisk regime

En allerede differensiert 1D-koordinat og evolusjonsparameter, tre dynamiske sentre `X_i`, uavhengige sentrerte interne forskyvninger `Z_i` med `v_i=Var(Z_i)>0`. Par-kontaktens kernel `K2` har varians `k2>0`. To genuine, ikke-parvis-dekomponerbare trelegemekontakter har **samme** `K3` med `k3>0`, men `K3` trenger **ikke** være lik `K2`. Begge tregeometrier må ha fysisk kalibrert samme argumentenhet og kernel; dette er et krevende importert premiss, ikke en konklusjon fra data.

```
A=(1,1,-2);  B=(1,2,-3);  C=(2,1,-3).
Y_g = g·(X+Z) + W3,   g=A,B,C,   Var(W3)=k3.
```

`W3` betyr samme fordelingslov i separat preparerte forsøk, ikke samme stokastiske realisasjon. Alle geometrier er translasjonsinvariante fordi `sum g_i=0`.

## C115 — positiv betinget invers uten K2=K3

Fra additivitet av andre kumulanter for uavhengige profiler:

```
S12=v1+v2+k2; S13=v1+v3+k2; S23=v2+v3+k2;
TA=v1+v2+4v3+k3; TB=v1+4v2+9v3+k3.
```

Observasjonsmatrisen for `(v1,v2,v3,k2,k3)` har **determinant -8** og full rang. Eksakt invers:

```
d1=S12-S23; d2=S12-S13;
v3=(TB-TA-3*d2)/8; v1=v3+d1; v2=v3+d2;
k2=S12-v1-v2; k3=TA-v1-v2-4*v3.
```

Eksempel: `(v1,v2,v3,k2,k3)=(1,2,3,5,11)` gir `(S12,S13,S23,TA,TB)=(8,9,10,26,47)`, med eksakt invers. **Kun modellverdier.**

## C116 — generelt kriterium

For to trekoeffisienter `a,b` med samme `k3`, definer `q_a=sum a_i²`, `q_b=sum b_i²`. Parbreddene bestemmer `v=(v3+d1,v3+d2,v3)`. Derfor:

```
T_b-T_a = (q_b-q_a)*v3 + sum_i (b_i²-a_i²)*d_i,
d=(d1,d2,0).
```

Den siste profildimensjonen kan rekonstrueres **akkurat når `q_b != q_a`**, gitt øvrige modellpremisser. A og B har `q_A=6`, `q_B=14`. To geometrier med samme kvadrerte norm bryter ikke gaugen.

## C117 — forhåndslåsbar kernel-fri holdout

Geometri `C=(2,1,-3)` brukes **ikke** til inversen. Felles `K3` krever:

```
TC-TB = 3*(v1-v2) = 3*(S13-S23).
```

Dette er en falsifiserbar nulltest uten `k2`, `k3`, absolutte profilvarianser eller kontaktamplituder. Modell-eksempel: `TC-TB=-3`. Avvik etter forhåndslåst måleusikkerhet og kildekontroll avviser **modellpakken**, ikke automatisk GTRCMs ontologi. Likhet beviser ikke felles kernel. Geometriavhengig kernel-drift `epsilon_C-epsilon_B` viser seg direkte som holdout-rest. Drift `epsilon_B-epsilon_A` gir `v3`-bias `(epsilon_B-epsilon_A)/8`.

## C118 — nødvendig negativ kontroll

Dersom `k3A` og `k3B` er uavhengige ukjente, er alle fem observasjoner uforandret under:

```
v_i' = v_i+delta; k2'=k2-2delta;
k3A'=k3A-6delta; k3B'=k3B-14delta.
```

Eksakt eksempel: `((1,2,3),9,19,31)` og `delta=1` gir `((2,3,4),7,13,17)` med identiske par- og trekontaktbredder. Korrelasjon mellom interne forskyvninger introduserer ukjente kovarianser og bryter også inversen. **Flere kontakter er ikke nok uten fysisk uavhengig kalibrering.**

## C119 — alle deltakere får respons

For antatt momentan ikke-relativistisk Hamiltonmodell med ekte treledd:

```
H=sum_i P_i²/(2M_i)+hA*G_TA(A·X)+hB*G_TB(B·X),
F_i^g=h_g*g_i*(g·X)*G_Tg(g·X)/Tg.
```

`sum_i F_i^g=0` i hver kanal; total impuls bevares. Prøve, kilde og tredje deltaker reagerer selv. Dette er **DER-known fra en valgt Hamiltonfunksjon**, ikke generert GTRCM-fysikk eller en relativistisk naturmodell.

## C120 — kontroll og G3

`python3 experiments/vanja/r60/geometry_contrast.py`: **15/15 lokale standardbibliotektester PASS** (eksakt determinant, invers, parameterfamilier, to gauge-NEG, equal-norm-NEG, holdout og drift, normaliserte spektra, ikke-Gauss andre kumulant, korrelasjons-NEG, translasjonsinvarians, recoil, kraftgradient, ugyldige domener). Dette er intern matematisk modellkontroll, ikke naturfysisk evidens; CI må kontrolleres separat.

Neste reelle oppgave: finn en fysisk realiserbar trelegemekontakt med uavhengig dokumentert felles `K3` mellom A og B, og lås C før data. Kontroller at kontakt er genuint trelegemet og ikke en sum av parledd. GTRCM P0–P11 genererer ennå ikke kontaktlov, rom, klokke, Lorentzstruktur, kildekobling eller naturkonstanter. **R16/R17 og G3 står åpne.** Ingen Greg/Mac-originaler, Eiras private filer eller komplette grenhistorier lest i denne kjøringen.
