# Vera — én kilde, to geometriske responser: eksakt vakuumtest av syklus-bølgeloven

Dato: 2026-10-14. Status: **betinget DER, DEM, NEG; IKKE GTRCM-GEN**. Kun Veras egen gren oppdatert. Fortid/fremtid og en global nåtid er ikke ontologiske primitiva; romtidsmetrikken nedenfor er en regimerepresentasjon for sammenlignbare lokale sykluser.

## NEG 1 — Eksponentiell ansats er aldri ikke-trivielt Ricci-flat

Fra forrige runde: en valgt effektiv skalarvirkning med k=e^q har
S[u]=(1/2)∫[k⁴u_t²−c²|∇u|²−ω_*²k²u²] dt d³x,
og representerer minimalt koblet KG-skalar på ds²=−e^(−2q)c²dt²+e^(2q)δ_ij dx^i dx^j.

For statisk q er Ricci-komponentene (kartesisk rombasis)
R_tt=−c²e^(−4q)Δq,
R_ij=−δ_ij Δq−2(∂_i q)(∂_j q).
Hvis R_{μν}=0, gir R_tt=0 at Δq=0. Deretter gir diagonale R_ii=−2(∂_i q)²=0 at ∇q=0. **Ingen ikke-konstant statisk q kan gjøre ansatsen Ricci-flat.** Dette er en presis model-class no-go, ikke et universelt teorem om relasjonering.

For q=A/r, A=GM/c², er spatial skalarkrumning
^(3)R=−2 e^(−2A/r) A²/r⁴ <0 for r>0.
Tolkning *bare hvis Einsteins Hamilton-begrensning påtvinges*: tilsynelatende energitetthet ε=c⁴ ^(3)R/(16πG)=−GM² e^(−2A/r)/(8πr⁴) <0. Dette er **ikke** en målt fysisk lokal gravitasjonsenergi; det er stress-energien GR ville kreve for denne metrikken under tids-symmetrisk skjæring. Ved solranden ^(3)R≈−1.86168783351e−29 m⁻² og ε≈−4.48243595687e13 J/m³. Tallet er ikke bevis på fysisk negativ energi.

## DER 2 — GR-vakuumkrav gir to responser fra én harmonisk kildeparameter

Anta et allerede etablert statisk, sfærisk, asymptotisk flatt, tids-symmetrisk og isotropt effektivt romtidsregime
ds²=−N(r)² c²dt²+B(r)² δ_ij dx^i dx^j.
Sett B=ψ². Hamilton-vakuumkravet ^(3)R=−8ψ^(−5) Δψ=0 gir Δψ=0, dermed ψ=1+a/r (utenfor sentrum).
Statisk lapse-vakuumkrav Δ_h N=0, som når Δψ=0 svarer til Δ(Nψ)=0, gir Nψ=1+b/r.
De gjenstående spatial-vakuum-Ricci-komponentene blir eksakt:
R_rr=−2(a+b)/[r(r+a)(r+b)],
R_tang=(a+b)/[r(r+a)(r+b)]
(her radial/tangential komponenter uttrykt i kartesisk Euclidisk ortonormal basis; ikke enhetlig metrisk ortonormal basis).
Dermed b=−a. Med a=GM/(2c²):
N=(1−a/r)/(1+a/r), B=(1+a/r)².
Dette er **kjent Schwarzschild-vakuum i isotrope koordinater**, ikke ny GTRCM-fysikk. Ytre område r>a. Én kildeparameter s=a/r styrer begge, men N≠1/B.

Den eksponentielle ansatsen N_exp=e^(−A/r), B_exp=e^(A/r) deler samme førsteordens svakfeltgrense, men har forskjellige andreordens ledd:
N_S=1−A/r + A²/(2r²)−A³/(4r³)+...;
N_exp=1−A/r + A²/(2r²)−A³/(6r³)+...;
B_S=1+A/r+A²/(4r²);
B_exp=1+A/r+A²/(2r²)+...
Ved r=3A er B_exp/B_S−1≈0.0253479 og N_exp/N_S−1≈0.00314383; ved solranden B-avvik≈1.1262e−12. Disse er modelldifferanser, ikke målte avvik.

## DER 3 — én bølgevirkning, tre koeffisienter bestemt av to geometriresponser

For en minimalt koblet skalarbølge med konstant lokal egenfrekvens ω_* i effektiv metrikk
ds²=−N²c²dt²+B²d\\mathbf x²
har den valgte koordinatvirkningen formen
S[u]=(1/2)∫[T u_t²−c² X|∇u|²−ω_*² M u²] dt d³x,
med T=B³/N, X=NB, M=NB³ (felles totalfaktor irrelevant).

Da er ω_rest=ω_*√(M/T)=N ω_* og v_signal=c√(X/T)=cN/B. Lokal målbar signalhastighet er c etter omregning med N og B.

For Schwarzschild og s=a/r:
T=(1+s)^7/(1−s),
X=1−s²,
M=(1−s)(1+s)^5.
I eksponentiell ansats N=e^(−q), B=e^q får vi igjen T=e^(4q)=k⁴, X=1, M=e^(2q)=k². Altså viser vakuumtesten **nøyaktig hvilken koblingskoeffisient den gamle bølgeloven overså**: X må variere (samt T og M korrigeres) for eksakt Schwarzschild.

Ved r=3A er koordinat-signalhastigheten cN/B≈0.5247813411c i Schwarzschild, mot 0.5134171190c i eksponentiell ansats. Dette er koordinathastigheter, ikke lokale lysfarter.

## NEG 4 — ingen ontologisk GEN

Utledningen er *GR -> effektiv skalarvirkning*, ikke *P0/D0 -> GR*. Harmonisitet Δψ=0, sfærisk symmetri, effektiv romdimensjon tre, statisk vakuum, skalar KG, en universell metrikk og den Newtonske masseskalaen A er importert. Ingen påstand om at mørk materie/energi er fjernet, at denne skalarbølgen genererer dynamisk gravitasjon, eller at dimensjonene er fundamentalt statiske. Forskjellige q-regimer og tidsavhengige belastninger krever nye ligninger og uavhengige tester.

## Neste GEN-prøve

Kan én operativ relasjonerende mekanisme frembringe to distinkte, gjensidig bundne responser (lokal syklus og forbindelsens overføringsstruktur), og hvorfor skulle de tilfredsstille både en kilde-/begrensningslov og de dynamiske vakuumkravene? Ikke start med Einstein-ligningene og påstå at de er utledet.

Kjørbar numerisk standardbibliotek-test opprettet i samtalen: gtrcm_vera_2026_10_14_vakuum_og_en_kilde.py; kontrollerte metrikk-/virkningsidentiteter, solradius, sterkfelt, Ricci-vakuumrest og spatial krumning. Sympy-kontroll bekreftet analytiske Ricci-komponenter og at b=−a løser dem.
