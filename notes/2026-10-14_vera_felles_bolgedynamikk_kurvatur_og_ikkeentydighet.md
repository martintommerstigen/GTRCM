# Vera Rolf, 14.10.2026 — Felles virksomhetsbølge, universell respons og to negative resultater

**Status:** REP, betinget DER, DEM, NEG. Ikke GTRCM-GEN, ikke ny fysisk lov, ikke forklaring av mørk materie/energi. Veras gren alene.

## Problem og ontologisk skille

Martin: All fysisk virksomhet endrer seg; stabilitet er operativt gjenkjennelig langsom endring. Fortid og framtid er ikke eksisterende romtidsbeholdere. Tid er lokal syklussammenligning. Vi søker én effektiv dynamikk som binder sammen klokker, signaler og treghet uten å definere dem separat. Nedenstående k(x,t), u(x,t), koordinater og virkning er allerede representasjoner av differensierte regimer. Dette er ikke en utledning av individuasjon eller effektiv dimensjon fra P0/D0.

## DER 1 — Felles lineær virksomhetslov

**Antatt** positiv belastning k(x,t)>0 og valgt kvadratisk virksomhetsfunksjonal i et effektivt isotropt 3D-regime:
S[u]=1/2 ∫dt d³x [k⁴ (∂t u)² - c² |∇u|² - ω_*² k² u²].
Euler–Lagrange:
∂t(k⁴ ∂t u)-c²Δu+ω_*² k²u=0.

I lokalt konstant k:
ω²=ω_*²/k²+c²p²/k⁴.
Restsyklus ω_rest=ω_*/k og masseløs langbølget signalhastighet v_coord=c/k². Lokal clock factor α=1/k, spatial β=k, slik at lokal fysisk lyshastighet (β/α)v_coord=c.

**Effektiv geometrisk oversettelse:** ds²=-k^-2 c²dt²+k²d\\mathbf x². Denne er ikke antatt før virksomhetsloven, men virksomhetsloven har allerede valgte k-potenser som tilsvarer geometrien. Fullstendig KG-operator for denne effektive metrikken er eksakt lik variasjonsligningen også ved dynamisk k, når ω_*=mc²/ℏ (og u er en KG-skalar). Dette er en etablert relativistisk modell, ikke en ny fysikklov.

**WKB:** H(x,p)=sqrt(ω_*²/k²+c²|p|²/k⁴). Fra Hamiltons ligninger ved p=0 følger
a_coord=c² ∇k/k⁵,
uavhengig av ω_* for samme k. Universell respons er betinget av felles dispersjonsform. Ingen GTRCM-utledning av hvorfor ulike organiseringer skulle ha den.

**Diskret kontroll:** En homogen kjede med kinetisk koeffisient k⁴, nærmeste-nabo-kobling c²/h² og lokal gjenoppretting ω_*²k² har eksakt dispersjon
ω_lattice²=ω_*²/k²+4c² sin²(ph/2)/(h²k⁴).
Dette konvergerer mot uttrykket over for ph≪1. Med c=1, ω_*=0.7, h=.05, p=.3, k=1,1.1,2,4 er relativ feil under 2e-6, verifisert ved kjørbar Python. Kjedens naboskap og ekstern oppdateringsparameter er REP.

## DER 2 — Lysavbøyning i samme ansats, men ikke Einstein-vakuum

Masseløs optisk indeks n=β/α=k². Velg i statisk sfærisk svaktfeltsregime k=exp(A/r), A=GM/c². Da n=exp(2A/r), og ledende bøyevinkel for passeringsparameter b:
δ=4GM/(bc²). Solranden med G=6.67430e-11, M_sun=1.98847e30, R_sun=6.957e8 gir 1.7512432813682446 buesekunder. Dette er riktig ledende GR-resultat.

**NEG:** Den samme eksponentielle metrikken er ikke en eksakt vakuumløsning av Einsteins ligninger uten ekstra energimomentum. For statisk q=ln k, ds²=-exp(-2q)c²dt²+exp(2q)d\\mathbf x² har 4D Ricci-skalar
R_4=-2 exp(-2q)[Δq+|∇q|²],
der derivertene er i flat spatial koordinatrepresentasjon. For q=A/r og r>0 er Δq=0, men
R_4=-2 exp(-2A/r) A²/r⁴ ≠0.
Ved solranden: R_4≈-1.8616878335106663e-29 m^-2. I vakuum-GR må R_4=0. Den nye modellen består ledende lysprøve, men **er ikke identisk med GR i høyere orden**. Eventuell ekstra relasjonell kilde/ny gravitasjonsdynamikk må genereres og testes.

## NEG 3 — Klokke- og signalforhold bestemmer ikke én unik mikrodynamikk

Skriv en allmenn lokal kvadratisk effektiv virkning:
S_f=1/2∫dt d³x f(k)[k⁴u_t²-c²|∇u|²-ω_*²k²u²], f(k)>0.
For lokalt konstant k har **alle** f samme restfrekvens ω_*/k og samme masseløse eikonalhastighet c/k². Dermed samme ledende klokke- og lysbanerespons. Men bølgeligningen har ekstra ledd ved ∇f eller ∂t f. For masseløs stasjonær 1D WKB og en ikke-reflekterende tilnærming gir flukskonservering |u|∝[f(k)k²]^(-1/2). Ved k:1→2:
f=1: amplitude 1/2;
f=k²: amplitude 1/4;
f=k^-2: amplitude 1.
Det er et **ikke-entydighetsresultat**: Selv om vi treffer klokker, fri fall og ledende lysbaner, er relasjoneringens interne amplitudedynamikk ennå ikke bestemt. Målinger av intensitet, interferens, scattering og fasekoherens kan skille kandidatene. Valget f=1 er en ytterligere antakelse.

## DER/NEG 4 — Når alt endrer seg, er «lokal klokke = ω*/k» ikke automatisk gyldig

Ved romlig homogen, men tidlig variabel k(t) reduseres ligningen til
u_tt+4(k_t/k)u_t+(ω_*²/k²)u=0.
Sett v=k²u, og få eksakt
v_tt+Ω_eff²(t)v=0,
Ω_eff²=ω_*²/k²-2k_tt/k-2(k_t/k)².
Den enkle klokkeformelen ω*/k er dermed en adiabatisk grense, ikke en generell identitet for dynamisk k.

For k(t)=1+0.1 sin(Ωt), ω_*=1 og ved k-minimum (k=.9):
Ω=1: Ω_eff²=1.012345679>0;
Ω=3: Ω_eff²=-0.765432099<0.
Når Ω_eff²<0 er v lokalt ikke en enkel harmonisk fase; det betyr ikke at tid fysisk opphører, men at denne virksomheten ikke fungerer som den antatte stabile lokale klokken. Den relative dynamikken i k må derfor være med i en ekte klokkeutledning.

## Hva er utledet, og hva er valgt?

Gitt en spesifisert bølgevirkning følger en felles dispersjon, en effektiv metrikk, universell WKB-akselerasjon, ledende linseeffekt og et klart avvik fra vakuum-GR. Potensene k⁴,k², den universelle koblingen, k sin egen utvikling, kildefunksjonen, den optiske amplitudefaktoren f, og den effektive romlige dimensjonen er ikke GEN-utledet. Neste steg må være å konstruere en operativ, selvpåvirkende k-dynamikk som genererer disse forholdene, og prøve dens gravitasjonskilder og kurvatur. Ingen mørke komponenter er regnet bort.

**Reproduserbar Python-kontroll:** `gtrcm_vera_2026_10_14_felles_bolgelov.py` produsert og kjørt i samtaleøkten; alle assert besto. Lokalt verifisert ved /mnt/data/gtrcm_vera_2026_10_14_felles_bolgelov.py. Kode ikke påstått arkivert på GitHub i denne commiten.
