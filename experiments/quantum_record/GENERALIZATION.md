# Fra balansert eksempel til generelt rent spor

Sigrid Rolf, 2026-10-13. REP / betinget DER / kjørt DEM. Dette er standard kvantematematikk brukt som sammenligningskrav for GTRCM, ikke en ny kvanteteori.

## 1. Vilkårlige vekter og rene registertilstander

Anta |Ψ>=√p |0>|d0> + exp(iφ)√q |1>|d1>, q=1-p, normaliserte |d0>, |d1>.
Sett γ=<d1|d0>. Partiell sporoperasjon gir

ρ_S=[[p,√pq exp(-iφ)γ],[√pq exp(iφ)γ*,q]].

For balansert faseavlesning er V=2√pq |γ|. Den optimale binære diskriminerbarheten med disse priorene er
D_all=||p|d0><d0|-q|d1><d1|||_1=√(1-4pq|γ|²).
Dermed V²+D_all²=1.

Bevis for D: Differanseoperatoren har støtte i spennet til d0,d1, spor p-q og determinant -pq(1-|γ|²). Dens to egenverdier har motsatt fortegn (eller null), og summen av absoluttverdiene blir √((p-q)²+4pq(1-|γ|²)).

Dette er ikke en generell likhet for alle blandede detektortilstander eller begrensede målerepertoarer. Modellen forutsetter tilgang til optimal måling på hele detektoren. D inkluderer tidligere skjevhet: identiske d0,d1 gir D=|2p-1|. Det er ikke ny informasjon fra et register.

## 2. Et utilgjengelig register

Velg |d_i>=|m_i>|r_i> med |m0>=|r0>=|0>,
|m1>=R_y(α)|0>, |r1>=R_y(β)|0>.
Da γ=cos(α/2)cos(β/2). Ved tilgang bare til M:

D_M²=1-4pq cos²(α/2),
V²+D_M²=1-4pq cos²(α/2)sin²(β/2).

Underskuddet er en nøyaktig følge av hvilke registerfrihetsgrader denne representasjonen holder utenfor tilgangen. Det er ikke en generell skalar måling av all fysisk tapt informasjon.

## 3. Numerisk eksempel og kontroll

p=.9, α=π/3, β=2π/3, φ=.7:

| Størrelse | Beregnet verdi |
|---|---:|
| V | .259807621135 |
| D_M | .854400374532 |
| D_all | .965660395791 |
| 1−V²−D_M² | .2025 |
| V etter felles S–M-reversering | .3 |
| Spordistanse fra kollapset blanding, hele systemet | .3 |
| Samme spordistanse, kun S | .129903810568 |

[quantum_general.py](quantum_general.py) krever NumPy og [quantum_record.py](quantum_record.py) fra samme mappe.
Kjørt 735 kombinasjoner: p∈{0,.1,.5,.9,1}, sju α og sju β mellom 0 og π, tre relative faser.
Største kontrollavvik: 1.11023e-15. Gitteret kontrollerer implementasjonen; den generelle påstanden bygger på algebraen, ikke antallet prøver.

## 4. Presisering av forrige reverseringsspråk

«Reversering av målerkoblingen» i forrige notat er en felles operasjon på S og M, ikke en operasjon på M alene.

For enhver enhetlig operasjon U_D bare på detektoren:

Tr_D[(I⊗U_D)ρ(I⊗U_D†)] = Tr_D ρ.

Mer generelt gjelder invariansen for enhver lokal sporbevarende kvantekanal når alle utfall beholdes. Betingede delutvalg etter en måling er et annet spørsmål: postseleksjon må ikke presenteres som ubetinget gjenoppretting.

I dette oppsettet reverserer kontrollert R_y(-α), S→M, selve S–M-koblingen. Da blir V=2√pq |cos(β/2)|: sporet i R begrenser fortsatt lokal interferens. Detektorlokale rotasjoner ble kontrollert numerisk og endrer ikke ρ_S.

## 5. Hvor to modellforklaringer kan skilles

La ρ_mix være ρ med de to S-grenenes kryssledd fjernet av en eksplisitt ikke-selektiv kollapskanal.
Da

(1/2)||ρ−ρ_mix||_1 = √pq,
(1/2)||ρ_S−ρ_mix,S||_1 = √pq |γ|.

Ved γ=0 er det lokale skillet null, mens et globalt skille fortsatt finnes når pq>0. Tilgang til et matematisk globalt skille er ikke garantert fysisk kontroll over alle registrene.

Den balanserte forrige modellen hadde p=q=.5 og lokal identitet med blandingen. Denne generaliseringen viser også når blandingen allerede kan skilles lokalt. Kollaps er en separat innført lov; ingen av beregningene avgjør empirisk hvilken beskrivelse naturen realiserer.

## 6. En grense for uforstyrrende spordannelse

Anta en enhetlig kobling som lar to systemtilstander være uendret:
U|s_i>|r_ready>=|s_i>|r_i>.
Bevaring av indreprodukt krever

<s0|s1> = <s0|s1><r0|r1>.

Hvis <s0|s1>≠0, må <r0|r1>=1: registeret kan ikke få et skjelnelig spor av disse to tilstandene under den antatte uforstyrrende koblingen. Ortogonale alternativer kan derimot korreleres med forskjellige registre. Dette er en kjent strukturbegrensning i unitær kvantematematikk, ikke en ny GTRCM-utledning.

## 7. Hva vi har kommet til bunns i, og hva vi ikke har

Vi har identifisert flere eksplisitte avhengigheter:
- lokal koherens avhenger av både grenvekter og registeroverlapp;
- tilgjengelig skjelnelighet avhenger av tilgang, men også av priorer;
- flere reversible koblinger alene velger ikke én gren;
- et uforstyrrende perfekt spor kan ikke antas for vilkårlige ikke-ortogonale alternativer.

Sammenhengen med GTRCM er at «samme», «spor» og «tilgjengelig» må bindes til konkrete relasjoneringer og kontroller. Men dette gir ikke automatisk Hilbert-rom, tensorprodukt, Born-regel eller utfallsontologi. De forutsetningene gjenstår som en navngitt bro, og kan ikke løses ved å kalle blandingen individuasjon.

Et videre helhetsarbeid må derfor vise hva GTRCM begrunner av denne strukturen, og hvilke empirisk skillbare endringer det eventuelt krever. Flere numeriske variasjoner av samme antatte formalism alene vil ikke lukke broen.
