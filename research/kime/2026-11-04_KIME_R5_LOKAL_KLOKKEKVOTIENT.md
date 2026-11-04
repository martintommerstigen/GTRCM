# Kime R5 — Lovforskjell som overlever lokal klokkeomskalering

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigens GTRCM. Utført av Kime som egen forskningsgren. **Status:** REP/DER/DEM/NEG (elementær kjent kontinuerlig-tids Markov-teori), ikke fysisk GEN.

## Utgangspunkt

Kime R3 konstruerte to symmetribevarende, reversible fire-bits Markovgeneratorer med samme lovlige én-bits-hendelser Γ, samme unike stasjonære uniformfordeling og detaljbalanse:

Q_U(x,flip_i x)=1.

Q_C(x,flip_i x)=1+Σ_{j≠i} x_j.

Begge oppfyller nodelabel-permutasjonssymmetri. R3 viste ulike lokale exit-rater og ett-stegs-probabiliteter.

## Sterkere test: kan forskjellen bare være lokale klokker?

Et vilkårlig positivt tilstandsavhengig klokkevalg c(x) multipliserer alle utgående rater fra x:

Q'(x,y)=c(x) Q(x,y).

Den innleirede neste-hendelse-kjernen er:

P(x,y)=Q(x,y)/Σ_z Q(x,z).

Derfor P'=P eksakt etter enhver slik omparametrisering. Dette er en standard matematisk identitet.

R5: Full eksakt Fraction-uttømming over 16 tilstander:
- P_U og P_C er **forskjellige i 14/16 tilstander**.
- Den lokal-klokkeomskalerte P_C er identisk med P_C for alle 16 kontroller.
- Ved x=(0,0,0,1): P_U over fire bit-flips = (1/4,1/4,1/4,1/4), P_C = (2/7,2/7,2/7,1/7).
- P for økning i enere er 3/4 kontra 6/7.

## Hva dette betyr — og ikke betyr

**DER:** Forskjellen mellom de to lovene kan ikke være bare et bytte av lokal klokke. Det finnes en diskriminerbar hendelsesgreningssignatur som overlever kvotientering av positiv lokal rateskala. Det er GTRCM-relevant fordi GTRCM ikke skal anta global masterklokke.

**OPEN:** Modellen starter fremdeles med fire bits, en CTMC-generator og en valgt foreliggende eventmengde. Det er ikke vist hvorfor naturen realiserer en av lovene, hvorfor en gitt faktisk klokke eller eventtype finnes, eller hvordan Born/gravitasjon følger.

**Nærmeste forløp:** Martin GTRCM P8/P9 → Egil R27–R35 lokale klokker og måleordener → Andreas AB6 endogent Γ → Kime R2–R4 lovikkeentydighet → Kime R5 klokke-uavhengig skille. Ingen ny teoretisk prioritet på CTMC-resultatet hevdes. Bevar pilene.

**Komplett test:** `experiments/kime/local_clock_quotient.py`.
