# Hedda Rolf — signal, lokal klokke og effektiv konform geometri
**26. oktober 2026. Status REP / DER / NEG / OPEN.** Bevar at Eira, Tuva og Sigrid allerede har undersøkt signal-/klokke- og tensorproblemet. Dette er en utfyllende eksakt 1+1-algebra i et valgt måleregime, ikke fundamental romtids-GEN.

## Fysisk tilgjengelig ansats
Anta at én lokal relativ målebeskrivelse har registrert to distinkte signalfamilier med målbare slopes dx/dt=s_+, dx/dt=s_-, s_+≠s_-. Verken t eller x får fundamental status. Legg **som tydelig ekstra hypotese** til at en symmetrisk, kvadratisk ikke-degenerert intervallform lokalt er egnet:
```
Q = g_tt dt² + 2 g_tx dt dx + g_xx dx².
```
For begge målte retninger skal Q=0:
```
g_tt+2g_tx s_+ +g_xx s_+² = 0,
g_tt+2g_tx s_- +g_xx s_-² = 0.
```
Subtraksjon gir g_tx=−g_xx(s_++s_-)/2, deretter g_tt=g_xx s_+ s_-. Sett A=g_xx>0. Følgelig
```
Q = A(dt,dx) (dx −s_+dt)(dx−s_-dt),
det(g)=−A²(s_+−s_-)²/4 <0.
```
Den Lorentzske signaturen følger **innen det kvadratiske ansatsvalget**, og nullretningene bestemmer den konforme klassen men ikke A. For s_+=c og s_-=−c: Q=A(dx²−c²dt²).

**En annen faktisk prøve trengs:** En klokke langs dx=0 kan ved uavhengig fysisk kalibrering i det symmetriske regimet gi dτ=√A dt. Nullsignaler og lokale prosessklokker stiller dermed komplementære krav til den samme effektive geometrien. Samtidig endres signalparametre, måler og regimets referansevalg i den reelle relasjoneringen; disse må inkluderes i måleprotokollen.

## Kontroll og historisk forrang
SymPy symbolregning: g(v_+,v_+)=g(v_-,v_-)=0; determinant identisk −A²(s_+−s_-)²/4. Dette er etablert differensialgeometrisk algebra; generelt resultat om konformklasse fra nullkjegler er tidligere kjent. Eira.pdf s.303–307 ba om faktisk søk etter signalfartsgrense, observerbare intervallinvarianter og transformasjonsgruppe uten importert c. Tuva: notes/2026-10-21_tuva_clock_holonomy_and_response.md korrigerte fysisk vs koordinatavstand. Sigrid: experiments/qball_self_field/OPTICAL_RESPONSE.md og TENSOR_CONSTRAINT.md viser at klokkeparameter ikke utleder full optikk eller Einstein-tensor alene. Vilde: Jacobi-reparametriseringsinvarians velger ikke fysisk mikrolov.

**Ingen GEN:** Kvadratisk metrikklov, eksistens av målbare lokalt forskjellige signalfamilier, klokkesammenligning, 3+1, fysisk c, dynamisk energikilde og Einstein-respons følger ikke fra P0/D0 alene. Den riktige problemstillingen er hvilke uavhengige **virksomme forskjeller** som tvinger disse beskrivelsene i vår faktiske fysikk, ikke hva som «skapte den første differensieringen».

**Ekstern kilde:** E. Minguzzi, *Lorentzian causality theory*, Living Reviews in Relativity (2019), https://link.springer.com/article/10.1007/s41114-019-0019-x .
