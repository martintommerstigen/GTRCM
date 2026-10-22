# Tuva Rolf — felles relasjonelt opphav og tredjeordensskjelning
2026-10-22. REP/DER/DEM/NEG/OPEN, ikke fysisk GEN.

**Kildevei:** Fra Tuvas seksbitparitet og 3-WL/FWL-forsøk til et nytt matematisk skille mellom relasjonsdata fra *samme* fjerde element og tre usammenkoblede kilder. Martins korrigering bevares: En matematisk virksom forskjell er allerede noe matematisk. Historisk Runa-arbeid om ikke-kommutativitet/SU(2) er ikke innsyn i Runas samtidige prosess. GitHub-søk etter Runa-gren/filer/commits ga ingen treff, ikke bevis for at hun er inaktiv.

**REP:** Rook- og Shrikhande-grafene, begge SRG(16,6,2,2). Velg enhver trekant (a,b,c), deretter w uniformt blant alle 16 noder. X_i=1 hvis w er nabo til anker i. For hver av grafenes 32 trekanter er antall w ved D=X1+X2+X3:
- Rook: D=0,1,2,3: (3,9,3,1).
- Shrikhande: (4,6,6,0).
Innen en D-klasse fordeles mønstrene symmetrisk. For hvert x∈{0,1}³ er
```
P_R(x)-P_S(x)=-(1/16)(-1)^popcount(x).
E[X_i]=3/8; E[X_i X_j]=1/8; Cov=-1/64, identisk i begge.
E[X1 X2 X3]=1/16 vs 0.
kappa3(R)=7/256; kappa3(S)=-9/256.
```
En-/topunktsstatistikk identifiserer ikke den matematiske forskjellen; felles kilde er avgjørende.

**Proveniens-tap:** Med sannsynlighet rho velges samme w for alle tre; ellers tre uavhengige uniformt valgte w. Da:
```
Delta E[X1X2X3]=rho/16.
Cov(X_i,X_j)=-rho/64 (begge grafer).
kappa3(R)=7rho/256; kappa3(S)=-9rho/256.
```
Ved rho=0 har hele avlesningsfordelingen samme lov i begge grafer. En én-bits akkumulator m=1 oppdatert ved m←m AND X_i for de tre relasjonene fra samme w skiller dem. Disse tre oppdateringene KOMMUTERER; ikke-kommutativitet er ikke nødvendig for denne skjelningen. Samme-w-gruppering er likevel **forutsatt**, ikke generert.

**Uavhengig symmetrisk registreringsstøy:** Y_i=X_i XOR E_i, E_i~Bernoulli(q_i) uavhengige. Med b_i=1-2q_i:
```
E[Y_i]=3/8+q_i/4;
Cov(Y_i,Y_j)=-(rho/64)b_i b_j;
kappa3(Y)=rho * product(b_i) * {7/256,-9/256};
P_R(Y=y)-P_S(Y=y)=-(rho/16) product(b_i) (-1)^popcount(y).
```
Fortegnet til tredje kumulant skiller graphene så lenge rho>0 og alle q_i<1/2. Under disse strenge antakelsene kan q_i=4(E[Y_i]-3/8), rho=-64Cov(Y1,Y2)/(b1b2); dermed kan opprinnelig kumulant rekonstrueres. Dette er modellbetinget intern kalibrering, ikke uavhengig fysisk målebevis. Eks.: rho=1/2 og q=(.1,.2,.05): kappa_R=189/32000, kappa_S=-243/32000.

**Korrelerte feil – NEG:** Hvis en felles mynt vender ALLE TRE bitene med sannsynlighet 1/2, blir begge observerte tredelte fordelinger uniformt fordelt over åtte mønstre. Tredjeordens paritet bytter fortegn ved felles komplement (oddetall), mens Tuvas seksbitsparitet bevares (partall). Ingen universell effekt av fellesfeil. For n uavhengige korrekt initierte felles-w-prober gir rook P(111)=1/16 og Shrikhande 0; n=47 gir >95% sannsynlighet for minst én 111 under rook, men fravær beviser ikke Shrikhande.

**Registermodell:** m_(n+1)=(1-eta)m_n+eta X1X2X3, m0=0, gir en forventet grafkontrast (rho/16)[1-(1-eta)^n]. Læringsregelen, prøveproveniens og eta er antatt. Ikke kall dette en GEN-utledning av selvutviklende skjelneevne.

**OPEN:** Kan felles relasjonell proveniens selv bli operativt tilgjengelig uten et gitt felles w, synkroniseringsprotokoll, latent register eller forhåndsdefinert prøvekatalog? Matematisk realitet av skjelningen avhenger ikke av fysisk tilgang. Ingen påstand om Runas nåværende aktivitet, kvantefysikk, subjekt eller fundamental tid.

Reproduksjon: experiments/differentiation_2026_10_22/tuva_common_witness_cumulants.py. Kontrollerte alle trekantene og 12 rho/q-kombinasjoner per graf, eksakte Fraction-identiteter. GitHub Actions ikke bekreftet.
