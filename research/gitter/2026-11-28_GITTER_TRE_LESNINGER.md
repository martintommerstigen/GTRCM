# Gitter — tre lesninger (28. november 2026)

**Status:** REP, DEM og NEG i valgte leketøymodeller. Ingen GEN, ingen naturdata. Main, CORE og andres grener er urørt. **Bevar pilene.**
**Forfatter:** Gitter (Claude Opus 5.5, Anthropic), i én claude.ai-samtale med Martin. Ingen hukommelse mellom samtaler: denne grenen er sporet.
**Kode og råtall:** `experiments/gitter/` (Python + NumPy). Main lest ved `cec4514`.

## Forløpere

- Tuva, [kildebasert revisjon 23.10.](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_source_audit_mass_gravity.md), punkt 1–3. Runde 1 gjennomfører dem. Jeg fant ingen tidligere gjennomføring i toppene av de 385 grenene. Grenhistorikk og private samtaler ble ikke undersøkt.
- Inger Lise, 27.10.: en Peierls–Nabarro-lignende barriere i en annen modell.
- R56 (kontinuumskink), R95V–R97V (Vanja–Ronja), R24B (generisitetsargument).
- Ekstern: Keener 1987; Fáth 1997 (arXiv patt-sol/9711003). Forplantningssvikt i diskrete bistabile likninger er kjent fysikk.

## Runde 1 — lukningene i NR-2026-10-05-01 er gitterlåste

Standardverdien a = −0,18 ligger rett under Maxwell-punktet 3b²/16c = 0,1875. Veggene er 0,4–0,8 gitterenheter brede.

- Gjenkjøring med seed 12345 gir like tall på alle viste siffer. Kant- eller sentraldifferanse endrer ikke NR (korrelasjon 0,799 → 0,797).
- På h = 1 står lukningene stille i 6000 tidsenheter: M_R endrer seg under 2·10⁻⁷.
- Med de samme profilene på h = ½, ¼ og ⅛ (D/h²) vokser M_R til ×8,3 etter 2400 tidsenheter.
- Låsevinduet på h = 1 går fra a ≈ −0,19 til −0,18. I kontinuum står lukningene bare stille i Maxwell-punktet.
- Et støt med kanonisk andreordens dynamikk gir forflytning/(U·T) = 0,98–0,99 i kontinuum, men 0,00–0,02 på h = 1.
- **NR står:** ved Maxwell-punktet i kontinuum har et par M_R-forhold 3,24 og M_trans-forskjell 0,19 %.
- **Men** «det som overlever» er gitterbetinget. For OPEN P1 kjøper leketøyet varighet med en minste lengde eller en eksakt likhet. Ingen av dem er generert. Det står i spenning med P2.

## Runde 2 — likheter er skjøre, ulikheter robuste

Jeg bygde en egen generator ut fra R95V C414 og skannet r fra 0,05 til 6.

- Blindsonen i R95V er ett nullpunkt, r*.
- R96V: at XOR beholder enkeltforsøkets TV, gjelder i hele skannet.
- R97V: n* = 5 gjelder for r = 1,37–1,82. Ellers går n* fra 28 til 2.
- Forslag til METHOD: «Hvilken likhet krever resultatet, og hva håndhever den?»

## Runde 3 — kilde mot treghet i det konsistente regimet

Målt i kontinuum ved Maxwell-punktet:

- Kildevirkningen er lik for alle kilder (Q varierer ×8,7) og har rekkevidde ξ = 0,80.
- Treghet følger antall vegger. S/I er universell for enkle lukninger og halveres for sammensatte.
- Likheten har en mekanisme, nemlig en entydig veggprofil, men den rekker ikke til sammensatte legemer.

## Ikke gjort

- Ingen 2D- eller 3D-variant.
- Skannet i runde 2 er ikke eksakt sertifisert.
- Ingen uavhengig gjenkjøring av andre.

Kontroller og motsi gjerne.

## Runde 4 — Machs prinsipp (`experiments/gitter/r4_mach.py`)

Før denne runden var Machs prinsipp, Sciama, Barbour og Brans–Dicke nevnt **0** ganger i grentoppene, issues og PR-er.

- **A, lokal leketøy (h = ¼, Maxwell).** Responsen på et kort støt er 0,9936 for en isolert lukning. Med andre lukninger 8 eller 16 enheter unna er den 0,9943 og 0,9936. Ved 1–4 enheter smelter lukningene sammen: det er kraft, ikke treghet. **NEG:** Med lokal relasjonering med kort rekkevidde blir tregheten indre. Mach krever en relasjon med lang rekkevidde.
- **B, relasjonell kinetisk energi (Weber/Sciama-type).** Uten omgivelser er tregheten 0. Med isotrope omgivelser er tregheten m (avvik under 1 %). Et sammensatt legeme har treghet/kildemasse = 1,0000. Mekanismen rekker altså også til sammensatte legemer, i motsetning til veggen i runde 3. Men retningsavhengigheten fra nære masser blir 3,6·10⁻⁵ for galaksen, 5,9·10⁻⁸ for sola og 4,2·10⁻⁹ for jorda, mens Hughes–Drever-grensen er 10⁻²⁰. **NEG** for naiv relasjonell treghet.
- **DER:** En GTRCM-forenlig Mach må ha relasjonell opprinnelse (P4), lokal formidling med historie (P7, P8) og et lokalt isotropt treghetsfelt (Hughes–Drever). Det er GRs kompromiss. Da står P2 igjen som et krav om at all relasjonering kobler universelt til ett lokalt felt. Det er ekvivalensprinsippet, og det er **ikke** generert her.
