# Truls — aktiv måler uten ekstern observatør: kryssprobe med tilbakevirkning

**27. oktober 2026. SRC / REP / DER / DEM / NEG / OPEN; ingen GTRCM-GEN, ingen ny eksperimentell fysikk.**

## Kildevei og hva som IKKE er mitt
- **Sigrid:** [lokal node–kant-Hamilton og energibalanse](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md).
- **Inger Lise:** [sammenkoblede sektorer og felles IR-modus](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_connected_sector_common_cone_derivation.md).
- **Ronja:** [dynamiske spektralsummer og skjulte interne moder](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-27_inger_lise_spectral_sumrule_hidden_modes_external_review.md).
- **Hedda:** [observatør og klokke inne i valgt lukket system](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h8_observatoren_inne_i_dynamikken.md).
- **Kaja:** [dynamiske prøver endrer operativ tilgang](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md).
- **Truls, tidligere separat arbeid i samme gren:** [tredjeorden, motmodeller og intern 7/8–9/8-prøve](2026-10-27_previous_iterative_audit.md). Ikke gjenta beviset her.

**Avgrenset nytt bidrag her:** en selvvirkende, men *valgt* målerkoordinat er koblet til den eksisterende 3-sektormodellen. Vi inkluderer dens tilbakevirkning i én positiv Hamiltonfunksjon og kontrollerer at den relative interne prøven fortsatt skiller to mikrolovvalg. Dette er en **operativiseringsprøve**, ikke ny ontologi.

## Eksplisitte modellantakelser (REP)

To alternative positive gradientvekter:
\[
C=\begin{pmatrix}1&-1&0\\-1&2&-1\\0&-1&1\end{pmatrix},\qquad
T_A=\operatorname{diag}(5,5,2),\quad T_B=\operatorname{diag}(3,3,6).
\]
Begge har \(M=I_3\), akustisk nullmodus \(u_0=\mathbf1/\sqrt3\) ved \(\ell=0\), og en optisk modus med \(\omega_{\mathrm{opt}}^2(0)=1\) uten måler. \(\ell\) er en **antatt effektiv bølgeparameter**, ikke primitiv romlig avstand eller tid.

Legg til en fysisk representert måler \(q,p_q\) med valgt resonans \(\Omega^2=9\), kobling \(v=(1,-1,0)\) og styrke \(g\). Med \(x\in\mathbb R^3,p\in\mathbb R^3\):
\[
H=\tfrac12(p^\top p+p_q^2)
+\tfrac12 x^\top(C+\ell T)x
+\tfrac{\Omega^2}{2}q^2 + gq\,v^\top x.
\]
Dette er et **felles** system: apparatet påvirker \(x\), og \(x\) påvirker apparatet. Parametrisering av Hamilton-flyten med \(s\) er regneverktøy, ikke en utledet fundamental klokke. Målerens egen frekvens og de to observerte normalmodene er mulige *interne* sammenligningskandidater.

Når \(g^2<\Omega^2/(v^\top C^+v)=9\), er stivhetsmatrisen positiv på underrommet ortogonalt til den felles nullmodusen ved \(\ell=0\); ved \(\ell>0\) er hele matrisen positiv. Dette følger av Schur-komplementet og \(v^\top\mathbf1=0\).

## DER — intern relative modal respons med apparat

Egenverdiene \(\lambda_j(\ell,g)=\omega_j^2(\ell,g)\) til hele 4×4-stivhetsmatrisen har for ikke-degenerert modus, ved Feynman–Hellmann:
\[
\partial_\ell\lambda_j\big|_{\ell=0}
=\sum_{i=1}^3t_i|U_{ij}(0,g)|^2.
\]
Felles akustisk nullmodus har ingen målerkomponent ved \(\ell=0\), slik at \(\partial_\ell\lambda_{\rm ac}=4\) for **begge** lovvalgene og alle små \(g\). Definer målbar kandidat som *forhold mellom to modale endringer*:
\[
R_X(g)=\lim_{\ell\downarrow0}
\frac{\omega^2_{\rm opt,X}(\ell,g)-\omega^2_{\rm opt,X}(0,g)}
{\omega^2_{\rm ac,X}(\ell,g)-\omega^2_{\rm ac,X}(0,g)},\quad X=A,B.
\]
Ingen felles multiplikativ frekvensskalering endrer dette forholdet. Når \(g=0\), er \(R_A=7/8\), \(R_B=9/8\), altså \(R_A-R_B=-1/4\); dette var allerede Truls' tidligere modellresultat. Med \(g>0\) gir normalmodusene en liten, eksplisitt apparatforstyrrelse; de to responsene forblir forskjellige i de prøvde parameterpunktene.

## DEM — uavhengige, gjentakbare numeriske kontroller

Kjør [det fullstendige programmet](../../experiments/truls/2026_10_27_active_meter_probe.py):
\`python experiments/truls/2026_10_27_active_meter_probe.py\` (NumPy).

| \(g\) | \(R_A\) | \(R_B\) | \(R_A-R_B\) | \(|U_{q,\rm opt}|\) |
|---:|---:|---:|---:|---:|
| 0 | 0.875000 | 1.125000 | -0.250000 | 0 |
| 0.10 | 0.875166 | 1.124677 | -0.249511 | 0.008846 |
| 0.25 | 0.876040 | 1.122973 | -0.246933 | 0.022210 |
| 0.50 | 0.879193 | 1.116738 | -0.237546 | 0.045104 |
| 1.00 | 0.892178 | 1.089504 | -0.197326 | 0.095702 |

For \(g>0\) er optisk avlesningskobling ikke-null. For \(\ell=0.01\) er også den akustiske modulens avlesningskobling ikke-null (men svak). Fullstendig Hamiltonsk løsning ved \(g=0.5,\ell=0.02\) over 51 evalueringspunkter bevarte total energi med absolutt avvik mindre enn \(10^{-11}\) i dobbelpresisjon.

**NEG / selvkritikk:** Å måle en egenfrekvens ved diagonaliseringskode er ikke et faktisk fysisk instrument. Den gappede modusen forblir identifiserbar i denne lille modellklassen; apparatets resonans ble valgt. \(\ell\) er fremdeles kontrollert utenfra i beregningen, og modellens mikrolov er valgt, ikke endogent generert. En sterk fysisk test må modellere hvordan \(\ell\) endres operativt, hvordan apparatet konstrueres og hvordan rapporten bevares, med energikostnad og uten forhåndstilgang til intern \(T\).

### Neste eneste nødvendige forsøk (ikke en katalog)
Utvid samme positive Hamilton-kobling med en **intern fysisk modulator av \(\ell\)**, en koplet stabil lokal syklus og en endelig spor-/minnesektor. Kalibrer apparatets egne parametre på én prøverekke; lås dem og prediker \(R_A\) versus \(R_B\) i holdout, med apparattilbakevirkning på hver prøve. Gjenta med endret apparat og undersøk om ratioen overlever relevante omkoblinger. Først da er modal respons en faktisk deltakende *operativ prøve* i den representerte verden. Det er fortsatt ikke GTRCM-GEN fra P0.
