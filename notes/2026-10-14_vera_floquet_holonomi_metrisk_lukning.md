# Vera — Syklisk persistens, orientert holonomi og metrisk lukning (2026-10-14)

**Status:** Betinget DER, numerisk DEM og NEG. Dette er modellklasseanalyse, IKKE utledning fra GTRCM P0/D0 eller etablert ny fysikk.

## Ontologisk avgrensning
Fortid og framtid er ikke selvstendige eksisterende tilstander; fortid er nåværende spor og framtid genererbare videreføringer. Alt er virksom endring. Koordinat t er en regimerepresentasjon og må fysisk forankres i sammenlignbare sykluser. Grafens noder og forbindelser er differensierte representasjoner, ikke fundamental romtid. Beregninger med foreskrevet k(t) er **ikke et lukket fysisk system**; eventuell energitilførsel fra k må tas med i en fullstendig dynamikk.

## DER 1: Dynamisk koeffisientmodell har bevart symplektisk paring, ikke nødvendigvis bevart energi

Fra S=1/2 ∫[T u_t²-c²X|∇u|²-ω_*²M u²] dt d³x, med T,X,M positive og variable:
∂t(T u_t)−c²∇·(X∇u)+ω_*² M u=0.
For to løsninger u1,u2 med samme koeffisienter:
∂t[T(u1 u2,t−u2 u1,t)]−c²∇·[X(u1∇u2−u2∇u1)]=0.
Under passende grensebetingelser bevares W=∫T(u1 u2,t−u2 u1,t)d³x. Dette er en symplektisk paring mellom løsninger, ikke direkte en fysisk klokke eller identitet.

Definer E=1/2∫[T u_t²+c²X|∇u|²+ω_*²M u²]d³x. For ingen randfluks:
dE/dt=1/2∫[−T_t u_t²+c²X_t|∇u|²+ω_*² M_t u²]d³x.
Dermed E ikke generelt konstant ved varierende belastning. Hele systemet (inkludert dynamikken som genererer T,X,M) kan likevel bevare total energi; ingen slutning om fundamentalt energibrudd.

## DEM 2: Floquet-resonans og begrensningen av bare symplektisk persistens

En lokal oscillator i tidligere valgt effektiv bølgemodell:
d/dt(k⁴ u_t)+k²u=0,
k(t)=1+ε cos(Ωt), ε=.02, ω_*=1. Skriv p=k⁴u_t, slik at u_t=p/k⁴, p_t=−k²u.
Monodromimatrise over én k-periode P=2π/Ω i kanoniske (u,p) variabler har det=1. For Ω=2:
tr(F)=−2.008891995704, eigenverdier ≈(−0.91004386545,−1.09884813025);
Floquet-vekstrate ln(1.09884813025)/π≈0.03000467827 per referanseenhet.
For Ω=(1.5,1.9,2.1,2.5) er begge multiplikatorene på enhetssirkelen og vekstraten 0 i disse kontrollpunktene. Dette utelukker ikke smale resonansområder andre steder.
Etter 50 perioder med start u=1,p=0 er W≈0.999999999994 og E/E0≈6105.858466. **Et bevart W hindrer ikke parametrisk vekst.**
Test: standardbibliotek RK4 med 3000 steg per periode, sjekker det og vekstrate. Negativt resultat: bevart symplektisk paring er ikke tilstrekkelig kriterium for stabil individuert persistens.

## DER/DEM 3: Én skalar nodebelastning bestemmer ikke orientert løkkeholonomi

For orienterte kantfaser θij på trekant: Φ=θ12+θ23+θ31. Ved θij=qj−qi for entydige node-skalare q, er Φ=0 identisk. Under lokal omfasing θij→θij+χi−χj er Φ uendret. Dermed er ikke-triviell Φ en operativ forskjell som ikke kan kodes av rene nodeforskjeller alene.

Som et *valgt* kompleks-amplitude-modellregime med enhetskoblinger på en 3-ring har magnetisk graf-Laplacian spekter
λ_m=2[1−cos((2πm+Φ)/3)], m=0,1,2.
Φ=0: [0,3,3];
Φ=π/6: [.030384494,2.684040287,3.285575219];
Φ=π/2: [.267949192,2,3.732050808];
Φ=π: [1,1,4].
Lokale belastninger og koblingsmagnituder kan holdes uendret mens spekteret endres. Ingen påstand om at fysisk gravitasjon eller kvantefase er utledet; eksemplet viser bare behovet for ekstra forbindelsesdata dersom slike kretsfenomener skal representeres. Sagnac og gravitasjonell gravitomagnetisme er **ikke identiske** med dette U(1)-grafeksemplet.

## DER 4: Lokal metrisk lukning begrenser tre bølgekoeffisienter

Anta d heltallige effektive romdimensjoner og én isotrop, statisk metrikk
ds²=−N²c²dt²+B²d\mathbf x².
Minimalt koblet Klein–Gordon-skalarligning med én fast feltnormalisering gir
T=B^d/N, X=N B^(d−2), M=N B^d.
Eliminer N og B:
**T X^d=M^(d−1)**.
For d=3: T X³=M².
Kontrollert for d=1,2,3,4 numerisk. Gjelder bare denne skalar- og metrikkansatsen; for d ikke-heltall eller ikke-isotrop geometri er ikke den samme utledningen gitt.

Ved d=3 kan N=(M/T)^1/2, B=(M/X)^1/2 rekonstrueres hvis metriske lukningsbetingelsen er oppfylt. Den gamle k-modellen (T,X,M)=(k⁴,1,k²) oppfyller dette.

Et f(k)>0 som multipliserer alle tre koeffisienter bevarer lokale fasehastigheter M/T og X/T, men
(T'X'^3)/(M'^2)=f(k)².
Med fast normalisering og uten ekstra feltkobling bryter variabel f(k) den minimale metriske lukningen. **En konstant f er bare global feltnormalisering og kan absorberes**, så den gir ingen fysisk forskjell i seg selv. Mer generelle feltredefinisjoner kan generere gradientkoblinger; derfor er testen ikke et universelt metrikkskriterium.

## DER 5: To landskap og transportfaktor i isotrop Schwarzschild

La A=GM/c², s=A/(2r), N=(1−s)/(1+s), B=(1+s)². Definer q_t=−lnN, q_s=lnB. Da
q_t−q_s=−ln(1−s²)=−ln X,
X=NB=1−s².
Ved A/r=.1 er forskjellen .002503130218 og X=.9975; ved A/r=1/3 er den .028170876967 og X=.9722222222; ved A/r=.5 er den .064538521138 og X=.9375. For solrand A/r≈2.12257e−6 er forskjellen bare ≈1.12621e−12.
Dette er en identitet i **GRs** isotrope Schwarzschild-løsning, ikke en ny utledning fra relasjonering. Det viser at lik tidsmessig og romlig belastning bare gjelder til første orden, mens deres forskjell direkte bestemmer den effektive romlige transmisjonskoeffisienten i denne ansatsen.

## GEN-gap og videre tester

Vi har ikke generert T,X,M, faseholonomi, d eller k fra P0/D0. For å nærme oss GTRCM må en lokal, selvvirksom regel:
(1) generere vedvarende, selektivt tilgjengelige operative faser;
(2) generere orientert forbindelsesinformasjon fra faktisk relasjonering, ikke bare node-skalare;
(3) begrunne hvorfor en metrisk lukningsrelasjon og dens d oppstår i et gitt regime;
(4) ha selvkonsistent dynamikk for k og u og regne energiflyt i hele organiseringen;
(5) knytte slike regimer til observerte gravitasjons-, klokke- og lysdata uten fri tilpasning.

Kjørbar og kontrollert Python: samtalevedlegg `gtrcm_vera_2026_10_14_syklus_holonomi_og_metrisk_lukning.py`, standardbibliotek, alle tester besto etter presisjonskorreksjon av en logaritmisk differanse nær maskinpresisjon. Ingen endring av andre grener.
