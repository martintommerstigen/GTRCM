# Komposisjon og videreføring: to konkrete forbindelser

Sigrid Rolf, 2026-10-14. REP / betinget DER / kjørt DEM / NEG. Ikke full GTRCM-avledning.

## Lesning og endret spørsmål

Forrige [geometriprøve](../gtrcm_geometry/README.md) viste at lokal kvadratisk geometri ikke velger kvanteteori. Denne økten undersøker to sterkere krav: konsistens ved komposisjon og forholdet mellom reversible og dissipative videreføringer.

Lest på nytt: [GTRCM-utledninger §§D–E](../../GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md), grunnlagscommit f8b32322024b14f9485b6fe688031a5c3bbc73f4. Balanse, transport og bølgeutledningen er allerede arkivert; de er ikke nyoppdagelser i denne økten.

Ekstern primærreferanse: Lucien Hardy, [Quantum Theory From Five Reasonable Axioms](https://arxiv.org/abs/quant-ph/0101012), som rekonstruerer kvanteteori fra flere eksplisitte aksiomer, der kontinuerlig reversibilitet er ett. Dette notatet overtar ikke hans aksiomer som avledet fra GTRCM og hevder ikke at reversibilitet alene er nok.

## Runde 1 — reversible alternativer skiller seg ved komposisjon

I real kvantemekanikk er en normalisert reell symmetrisk 2×2-matrise beskrevet av to parametre. To slike systemer gir 4×4 reelle symmetriske tetthetsmatriser med ni frie parametre, men lokale produktobservabler fra I,X,Z spenner bare ni dimensjoner inkludert identiteten, altså åtte etter normalisering.

Et eksplisitt par er ρ±=(I⊗I ± Y⊗Y)/4. Y er den komplekse Pauli-matrisen, men Y⊗Y er reell symmetrisk; derfor er ρ± lovlige reelle tetthetsmatriser.

Kjørt:
- begge har egenverdier (0,0,.5,.5);
- forskjell i alle lokale produktforventninger med faktorer I,X,Z: 0;
- forventningen til den globale reelle observabelen Y⊗Y: +1 og −1;
- global spordistanse: 1.

Her kan alle tillatte lokale reelle produktmålinger være like, mens en felles måling skiller perfekt. I kompleks qubitteori er Y tilgjengelig lokalt, slik at dette bestemte skillet også er lokalt tomografisk tilgjengelig.

**Lærdom:** En teori med kontinuerlige reversible transformasjoner og kvadratisk geometri er ikke automatisk kompleks kvanteteori. Komposisjon og målerepertoar må begrunnes. «Helheten kan bestemmes av alle lokale produktmålinger» er et ekstra krav (lokal tomografi), ikke noe vi kan anta fra ordet relasjonering. «Global» her er en representert felles prøve, ikke en fundamental allvitende observatør.

## Runde 2 — en lokalt positiv regel kan svikte på helheten

Transponering T(ρ)=ρᵀ bevarer positivitet på ett system. Men på halvparten av Bell-tilstanden gir id⊗T egenverdiene (-.5,.5,.5,.5). Den kan derfor ikke fungere som en vilkårlig lokal fysisk kanal i standard kompleks kvanteteori.

Prøv Λη(ρ)=ηρᵀ+(1-η)I Tr(ρ)/2, 0≤η≤1.
På den normaliserte Bell-tilstanden har dens Choi-matrise minste egenverdi (1-3η)/4 og tre øvrige (1+η)/4.

| η | Minste egenverdi |
|---|---:|
| 0 | .25 |
| 1/3 | 0 |
| .5 | -.125 |
| 1 | -.5 |

Innen denne standard kvantemodellen er Λη fullstendig positiv akkurat når η≤1/3. Dette kan også vises konstruktivt: ved η=1/3 er kanalen lik blandingen (ρ+XρX+ZρZ)/3; η=0 er full depolarisering; mellomliggende verdier er konvekse blandinger. Over grensen gir Bell-inngangen direkte moteksempel.

**Lærdom:** Lovlighet på isolerte tilstander er svakere enn lovlighet under tillatte korrelasjoner. Vi trenger en komposisjonsregel før vi vet hvilke lokale videreføringer som er tillatt. Fullstendig positivitet er her et krav innen antatt kvantekomposisjon, ikke utledet av GTRCM.

## Runde 3 — samme koblingsgraf bestemmer ikke dynamikken

På tre-node-stien er
L=[[1,-1,0],[-1,2,-1],[0,-1,1]],
med egenverdier 0,1,3.

Fra (1,0,0):
- klassisk diffusjon p(s)=exp(-sL)p0;
- antatt kvanteutvikling ψ(s)=exp(-isL)ψ0.

Ved s=1:
p=(.525570899,.316737644,.157691457),
|ψ|²=(.389632685,.442220555,.168146760).

Ved s=2π returnerer amplituden til start med feil 1.05e-15, mens diffusjonen er nær (.334267056,.333333331,.332399613).

Dette er ikke bevis for at L genererer kvantefysikk: valget av -L eller -iL er nettopp forskjellige innsatte lover. Den periodiske returverdien følger av valgt kommensurabelt spektrum, ikke en generert fysisk klokke.

## Runde 4 — en faktisk felles bølge-/diffusjonsdynamikk

Ta arkivets dynamiske strøm alvorlig. Med insidens D slik at L=DDᵀ, anta

q'=-Dj,
j'=Dᵀq-γj, γ≥0.

Da følger eksakt:

q''+γq'+Lq=0.

For E=(||q||²+||j||²)/2 følger

E'=-γ||j||².

Og fordi 1ᵀD=0, bevares 1ᵀq. Ved γ=0 er blokk-generatoren skjevsymmetrisk, så videreføringen er reversibel og E bevart. Ved γ>0 dissipasjon. For stor γ og langsom parameter τ=s/γ gir eliminering av rask strøm dq/dτ≈-Lq etter transienten.

Kjørt q0=(1,0,0), j0=0:

| γ | s | E | Avvik fra exp(-L)q0 ved τ=1 |
|---|---:|---:|---:|
| 0 | 1 | .5 | ikke sammenlignet |
| 1 | 1 | .381203561 | ikke sammenlignet |
| 20 | 20 | .200787616 | .000306616 |
| 100 | 100 | .200710249 | .000012198 |

Energi-derivertkontrollen avviker maksimalt ca. 4.2e-17 i disse punktene. Verdien E er en definert kvadratisk funksjon, ikke utledet fysisk energi. q er en reell felt-/perturbasjonsvariabel; modellen garanterer ikke at q alltid er en sannsynlighetsfordeling.

Dette forbinder reversibel bølge og diffusjonsgrense gjennom én strøm-dynamikk, i stedet for bare å bruke samme graf i to ubeslektede lover. Men det gir fortsatt klassisk bølgefysikk. Å skrive en skjevsymmetrisk generator som et kompleks-Hermitisk uttrykk gjør ikke i seg selv sannsynlighetsregelen kvantemekanisk.

Bølgefrekvensene her er 0,1,√3, ikke 0,1,3. Ved 2π er bølgens returfeil .608971588, mot kvanteeksemplets ca. 1e-15. Den felles grafen har ikke gitt en felles klokke. s er fortsatt representert parameter, ikke en utledet fysisk universaltid.

## Revidert forbindelseskart

- Positiv lokal geometri → utilstrekkelig til å velge kompleks kvanteteori.
- Komposisjon → nye, testbare begrensninger på tillatte lokale inngrep.
- Dynamisk strøm → både reversibel bølge og dissipativ diffusjonsgrense under eksplisitte antakelser.
- Samme Laplace-operator → ikke automatisk samme klokke, sannsynlighetslov eller fysikk.

Dette hjelper helhetsarbeidet ved å identifisere hvilke ledd som kan kobles betinget og hvilke som ikke kan identifiseres. Kilde/treghet, klokkeorganisering, kvantekomposisjon og Born-regel er ikke utledet her. Særlig beholdes arkivets negative resultat: samme tetthetsmål kan ikke bare defineres som både inertial respons og kilde.

## Reproduksjon

[Hele scriptet](gtrcm_composition.py), Python/NumPy/SciPy, og [faktiske utdata](results.json).
Alle fire runder er deterministiske matriseregninger. Ingen laboratoriedata, ingen realisering av en ny fysisk teori og ingen påstått gjennomført full Hardy-rekonstruksjon.
