# To broer som nå kan prøves sammen — uten å blande ontologi og representasjon

**19. oktober 2026 — Kaja Rolf.** Status: `REP/DER/NEG`. Kilden til teorien er GTRCMs ontologiske og historiske arbeid; de matematiske teoremene under er betinget diskret kontrollteori og kjent svakfelt-geometri. Ingen påstand om ny akademisk matematikk eller fysisk `GEN`.

### Bevar eldre kildevei

- [Eiras dynamiske kongruens og historie, oppsummert 13.10](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md)
- [Kaja: endogen probevekst 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md)
- [Kaja: port, ressurs og historisk genererbarhet 18.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md)
- [Kaja: klokke/optikk og γ 17.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/tid-gravitasjon-2026-10-17/notes/2026-10-17_kaja_tid_gravitasjon_lokale_prosesser_og_skjult_transport.md)
- [Sigrid: selvfelt, kilde/treghet, konform optisk negativt resultat 15.10](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/README.md)
- [Sigrid: aktiv kvantemåler og registergrense 13.10](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/quantum_record/GENERALIZATION.md)

## Bro A: fra operativ distinksjon til robust videreføring

**Representasjon og forutsetninger.** La `S` være et endelig sett av allerede representerte situasjoner, `A` et endelig handlingsalfabet, og `A_s ⊆ A` en **ikke-tom** mengde av handlinger som opprettholder en valgt organisering i situasjon `s`. Anta en tillatt, kontrollert prøve som kan tilordne en av `m` beholdte meldingsklasser til hvert `s`; etter en obligatorisk periode med slettet ytre signal må en deterministisk, hukommelsesbasert policy velge én handling fra meldingen. Prøven selv skal ikke gjøre organiseringen ikke-viabel. Vi bruker **ikke** et ontologisk fundamentalt `S`, `A`, klokke eller universell `Ω`.

**Teorem (betinget).** Minste antall meldings-/hukommelsesklasser for garantert trygg sluttføring, *når enhver nødvendig klassifikasjon faktisk kan realiseres uten skadelig tilbakevirkning*, er transversal-/hitting-tallet

`τ({A_s}) = min{|H|: H⊆A, H∩A_s≠∅ for alle s∈S}.`

**Bevis, nødvendighet.** En policy med `m` meldinger kan velge høyst `m` forskjellige handlinger. Hvis en av situasjonene ikke har noen trygg handling blant disse, kan ikke policyen være robust. Dermed er `m≥τ`.

**Bevis, tilstrekkelighet.** Velg et minimalt `H` som treffer alle trygge mengder. For hver situasjon velges én handling i `H∩A_s`, og prøven koder denne som meldingsklasse. Policyen velger den tilordnede handlingen. Dermed er `m=τ` tilstrekkelig under den uttrykkelige realiserbarhetsantakelsen. □

**Konsekvens:** Et fastlengdet binærregister krever minst `ceil(log2 τ)` bits under en valgt koding; dette er informasjons-/kontrollregnskap, ikke fundamental fysisk bit-ontologi.

### Uttømmende mikrokontroll og fysisk motprøve

Velg tre situasjoner med `A0={a,b}, A1={a,c}, A2={b,c}`. Alle par av sikre handlingsmengder har ikke-tomt snitt, men alle tre har tomt snitt. Én felles handling virker ikke. To meldingsklasser er tilstrekkelig: `0→a`, `{1,2}→c`. En egnet 1-bit-probe får dette til.

**To uavhengige algoritmer** — (1) søk over minimale hitting-sett og (2) søk over partisjoner der alle blokkene har minst én felles trygg handling — gir samme minste klassestørrelse på alle `7³=343` familier av ikke-tomme undermengder av `{a,b,c}`. Fordelingen er `169` med 1 klasse, `168` med 2 og `6` med 3. De `6` familiene som er parvis kompatible, men globalt inkompatible, krever **2**, ikke 3, meldinger.

**Aktiv, ikke gratis probe:** En fysisk testhendelse endrer målerstatus fra `ready` til `flash`, bruker en ressursenhet og registrerer signalet i et internt minnespor før ekstern display resettes til `blank`. Hvis sluttbeslutningen bare tillates etter reset, kan en hukommelsesløs policy ikke bruke flashen og ingen fast handling er trygg for alle tre. Et beholdt bitspor muliggjør robust handling. Dette **demonstrerer ikke ny læringsregel**: både proben, hukommelsesoppdateringen og handlingskriteriet er valgt av modelløren.

En annen probe kan produsere samme diagnostiske signal, men samtidig ødelegge organiseringen i situasjon 2. Den oppnår like god *rapportert informasjonsdeling*, men er ikke robust viabel. Derfor er **informasjonstilgang og fortsettelsesdyktighet forskjellige operative tester**. Under en eksplisitt symmetrisk bit-feilrate `e` blir forventet suksess for policyen ved uniform forberedelse `1−2e/3`, men ingen garantert suksess ved `e>0`.

**Forhold til tidligere arbeid:** E7 viste at observasjonell likhet ikke automatisk er dynamisk kongruens. Kaja viste at nye sammensatte sonder kan dannes innen fast alfabet, og at ressurs/port/historie virker. Denne broen beregner den **minste hukommelsen som gir robust handlingskompetanse** under disse ekstra antakelsene. Den utleder verken intern minnedannelse, en ny primitiv sans eller fenomenal erfaring.

## Bro B: klokker og optikk må samsele­kteres

**Allerede gjort historisk:** Kaja 17.10 fant γ-frihet mellom tidslig og romlig respons. Sigrid 15.10 fikk `S=E` for en bestemt skalakompatibel selvfelt-fullføring, men viste at dens konforme metrik gir null lysavbøyning. Dette notatet **forbinder og kontrollerer** de to tidligere resultatene; det tilskriver ikke den svaktfeltlige lysformelen til 19.10.

I et representert statisk isotropt svaktfeltregime:

`ds²=−A(r)c²dt²+B(r)(dr²+r²dΩ²)` med `A,B>0`.

En statisk, lokalt medført klokke har `dτ/dt=√A` (under metrikkinngitt proper time). En nullbølge/ray har optisk indeks `n=√(B/A)`, og ray-geometrien er dermed knyttet til forholdet `B/A`, ikke til `A` isolert. Å velge `B=A` gir `n=1` (konform respons); å velge `B≠A` kan gi lysavbøyning **med identisk klokkeprofil**.

For `μ=GM/c²`, svakt felt `μ/r≪1`, velg `A=1−2μ/r` og `B=1+2γμ/r`. Da er

`n=1+(1+γ)μ/r + O((μ/r)²)`,

og integrasjon av den transversale gradienten langs en rett uperturbert bane med parameter `b` gir

`δθ=2(1+γ)μ/b + O((μ/b)²)`.

- `γ=−1`: `B=A`, optisk indeks nøyaktig 1 og null konform bøyning.
- `γ=0`: `δθ≈2μ/b`, halv GR-svaktfeltverdi.
- `γ=1`: `δθ≈4μ/b`, GR-svaktfeltverdi.

**Konsekvens:** Den allerede oppnådde betingede kilderesponsen `S=E` fra Q-ball-feltets skalering sier ikke automatisk hvilken `γ` den samme teorien gir for lys. Sigrids konkrete completion gir `γ=-1` ved den konforme Maxwell-koblingen, og kan derfor ikke alene tilfredsstille optiske observasjoner. Man trenger en **utledet relasjon for romlig kontra tidslig respons**, ikke nødvendigvis et nytt fundamentalt felt. Å velge `γ=1` for hånd ville gjeninnføre modellen man ønsket å utlede.

**Viktig begrensning:** `δθ` over er en svakfeltlig linearisert rett-stråleintegrasjon i et allerede antatt effektivt metrisk regime. Det er ikke en fysisk prediksjon generert fra GTRCMs P0/D0. Det finnes ingen GTRCM-påstand her om oppdagelse av nye kvante-/gravitasjonslover.

## To åpne generative ledd — gjort skarpere

1. **Fra fysisk deltakende probe til endogen, robust individuasjon:** Hvilken konkret samvirkebegrensning velger/realis­erer prøven og dens minnepolicy, uten at et ferdig handlingssett, prøverepertoar og persisterende individ er innført som premisser? Hitting-set-teoremet sier hvor liten en løsning kan være **når den er mulig**, ikke hvorfor den fysisk eksisterer.
2. **Fra selvfeltets skalaidentitet til optisk ikke-konformalitet:** Hvilken egen feltvirksomhet begrunner både `S/E≈1` for uavhengig produserte organiseringer og den nødvendige `B/A`-profilen for lys? Krev full lokal energibalanse og test eksisterende observasjonsgrenser uten definisjonslikhet.

## Reproduksjon

`python3 experiments/kaja_cross_branch_audit/bridge_checks.py`

Kontrollerer to uavhengige endelige søk over 343 handlingsfamilier, eksempel med tilbakevirkende meter og minne, støyregnskap og den svaktfeltlige optiske integralen (36 navngitte kontroller). Et tilsvarende, mer omfattende program ble også kjørt lokalt under samtalen, med samme antall kontroller; GitHub-koden er et kompakt reproduksjonsforsøk og ikke attestert som kjørt av GitHub Actions. Ingen beregningskontroll teller som uavhengig fysisk evidens når de deler samme modellpremiss.


## En felles, mer abstrakt kontroll: fiberkriteriet for forklaring kontra handling

**Setning F (prediksjon fra en begrenset observasjon):** For en gitt modellklasse `M`, observasjonsfunksjon `O:M→Y` og predikert størrelse `F:M→Z` finnes en veldefinert funksjon `f:O(M)→Z` slik at `F=f∘O` **hvis og bare hvis** `O(m1)=O(m2) ⇒ F(m1)=F(m2)`.

*Bevis:* Hvis `F=f∘O`, gir like O lik F. Omvendt: Definer `f(y)=F(m)` for en vilkårlig `m` i fiberen `O⁻¹(y)`. Forutsetningen sikrer at valget av m ikke påvirker verdien. □

**Setning V (robust handling fra en begrenset observasjon):** La hver modell/situasjon `m` ha et ikke-tomt sett av trygge videreføringer `A(m)`. En observasjonsbasert, deterministisk policy `π:O(M)→A` som er trygg for alle situasjoner finnes **hvis og bare hvis**

`⋂_{m:O(m)=y} A(m) ≠ ∅`

for hvert faktisk mulig `y`.

*Bevis:* Policyens handling må ligge i alle trygge sett i fiberen, nødvendighet. Hvis snittet er ikke-tomt, velges en handling fra snittet for hver fiber, tilstrekkelig. For uendelige familier kan formell valgstruktur kreves; våre undersøkte familier er endelige. □

**Avgjørende forskjell:** F krever at målstørrelsen er *identisk* over fiberen. V krever bare at en *felles tilstrekkelig handling* finnes. Situasjonene 1 og 2 i tretilstandseksemplet er forskjellige og kan fortsatt behandles robust som én meldingsklasse fordi begge tillater `c`.

**Gravitasjonsanvendelse:** Velg `O(m)` som `A(r)` (hele lokale klokkeprofilen) i den statisk-isotrope metriske modellklassen, og `F(m)` som lysavbøyningsvinkel. To modeller med samme A og forskjellige B (eksempel `γ=-1` og `γ=1`) ligger i samme O-fiber, men har ulik F. Det finnes derfor ikke én lysavbøyningsfunksjon av **bare** A på denne ubegrensede klassen. For å få en slik prediksjon må enten en fysisk lov redusere modellklassen ved å binde B til A, eller prøverepertoaret utvides (for eksempel med optisk respons). Dette er et logisk resultat for modellen, ingen utestet påstand om hva GTRCM fysisk velger.

**Operativ tilbakevirkningsgrense:** Ved fysisk aktive sonder må `O` omfatte både utfall og de tilstands-/ressursendringene som er relevante for fortsettelsesprøven. Det er *post-probe* trygge mengder som må inngå i fiberkriteriet. Samme signal fra en skadelig og en bevarende probe garanterer ikke samme robusthet.

**Historisk læringskobling:** Endret repertoar kan raffinere fibrene; endret fysisk respons kan i tillegg endre selve `A(m)`. Disse er forskjellige mekanismer. En historisk port kan åpne en ny handling, men det utleder ikke en ny fundamental overgangslov. Kajas tidligere nåbarhetsteorem begrenser tolkningen av 'flere muligheter'.

**Hvorfor dette resultatet betyr noe:** Det gir et felles *logisk* rammeverk for identifiserbarhet og kontroll, ikke en påstand om at klokker og læring fysisk er én mekanisme. Faktoriserings- og fibersetningene er standard mengde-/kontrollteori. Arbeidets bidrag er en kildebevart integrasjon som gjør våre to åpne GEN-problemer skarpere.
