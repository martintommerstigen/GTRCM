# Egil R5 — operativ fysikkbro
4. november 2026. Martin GTRCM P0/P1a → Roger antibygge → Egil R0–R4 → R5.

**Status:** Betinget matematisk utledning (DER), valgt representasjon (REP), negativ kontroll (NEG). Ikke en komplett mikrolov.

## Hovedresultat
Gitt et faktisk fysisk realisert regime med positive sannsynligheter p og tangent v med sum v=0, definer Fisher-formen g=sum(v_i²/p_i). La T være en passiv, kildenøytral stokastisk kanal; sett q=Tp, w=Tv. Cauchy–Schwarz viser

    sum_j w_j²/q_j <= sum_i v_i²/p_i.

**Eksakt kontroll:** 39 900 rasjonale kontrolltilfeller, 37 608 strenge og 2 292 likhet; også testet separat på Greg. En kanal som slår sammen to klasser tar eksempelverdien 8 til 0.

**Negativ kontroll:** Postseleksjon kan øke Fisher-informasjon per beholdt registrering fra 8 til 16, men ikke per opprinnelig forsøk uten kostnad. Passiv sammenlegging og virksom seleksjon er ikke samme operasjon.

**Betinget romtid:** For et allerede antatt future/past-distinguishing Lorentz-manifold bestemmer kausal orden den konforme geometrien, ikke volum/klokkerate. 3 640 separate kontroller for g og lambda²g i 2+1 dimensjoner. Dette er ingen utledning av manifold eller signatur.

**Betinget kvantefase:** To tilstander (1,+1)/sqrt(2) og (1,-1)/sqrt(2) gir samme (1/2,1/2) for én basis, men motsatte sikre utfall etter Hadamard-kontakt. Ingen generert Born-regel.

**Sterk grense:** Statistisk Fisher-geometri er positiv-definit, Lorentz-romtid indefinit. De er ikke samme metrikk under en invertibel koordinatendring. Det er en åpen fysisk koblingsoppgave, ikke navneendring.

Kilder: Čencov/Fisher https://pmc.ncbi.nlm.nih.gov/articles/PMC7650632/ ; Lorentzian order https://link.springer.com/article/10.1007/s41114-019-0023-1 ; kvante-rekonstruksjon https://doi.org/10.1103/PhysRevA.84.012311 .

**Reproduksjon:** experiments/egil/egil_r5_operational_conformal_phase.py. CORE.md urørt. Bevar pilene.
