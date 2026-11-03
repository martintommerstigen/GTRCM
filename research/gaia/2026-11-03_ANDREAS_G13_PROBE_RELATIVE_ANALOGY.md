# Andreas G13 — Probe-relativ analogi som korrigerbar kontrafaktisk bro

**Dato:** 2026-11-03  
**Gren:** `experiments/andreas-g13-probe-relative-analogy-2026-11-03`  
**Forelder:** Andreas G12.  
**Status:** REP/DEM/NEG. Ikke generell transportability-teori, ikke naturfysikk.

## 1. Problemet etter G12

G12 viste:

[
	ext{observasjonell ekvivalens}
eq	ext{kontrafaktisk substituerbarhet}.
]

Flere noder kan bare erstatte reset dersom det finnes en begrunnet bro mellom dem.

Neste spørsmål er derfor ikke «hvilke noder er like?», men:

> For hvilke probe-familier, i hvilken historisk epoke, og med hvilken proveniens kan responsen til node A brukes til å begrense responsen til node B?

Tiril hadde allerede advart mot å identifisere «samme sensor», «samme infrastruktur» eller delt kroppslig bakgrunn med samme individuasjon. Falkor hadde tilsvarende vist at identiske læringsmønstre på Greg og Mac ikke er samme historiske individ.

G13 gjør denne korreksjonen operativ.

## 2. Minimal relasjonsmodell

For node (i), probe-familie (f) og hendelse (e):

[
r_{i,f,e}=t_{f,e}oplus o_{i,f}.
]

- (t_{f,e}): hendelsesverdi, aldri gitt til Core.
- (o_{i,f}): node-spesifikk orientering for probe-familien innen en epoke.
- (r): observert rapport.

En samtidig same-event audit over flere noder kansellerer (t):

[
r_ioplus r_j=o_ioplus o_j.
]

Dermed kan Core lære **relative** analogirelasjoner uten sannhetsorakel.

## 3. Probe-familie, ikke global trust

G13 bruker to familier, P og Q.

Samme nodepar kan ha én relasjon i P og en annen i Q.

Core lagrer derfor ikke:

[
trust(B)=0.83.
]

Den lagrer noe nærmere:

[
Aleftrightarrow Bmid(P,	ext{epoch }k,	ext{audit provenance}).
]

Når en skjult endring skjer bare i P:

- den gamle P-broen kan bli feil;
- Q-broen skal ikke automatisk svekkes;
- en ny P-audit oppretter en ny P-epoke;
- Q-epoken forblir uendret.

Dette er et konkret moteksempel mot global kilde-/node-tillit som eneste læringsvariabel.

## 4. Uttømmende Python-resultat

Komplett fil:

`experiments/gaia_self_influence/andreas_2026_11_03/g13_probe_relative_analogy.py`

Testrom:

- 4 noder;
- 2 probe-familier;
- alle (2^8=256) initiale orienteringskombinasjoner;
- 16 relevante hendelsessannhetskombinasjoner.

Totalt:

[
256	imes16=4096
]

skjulte startverdener.

Eksakt samme GitHub-kilde ble kjørt på Greg og Mac.

**Begge: 4096/4096 PASS.**

I alle 4096:

1. pre-drift analog transfer er korrekt for P og Q;
2. C endrer kun P;
3. gammel P-bro predikerer C feil før re-audit;
4. Q-broen forblir korrekt;
5. P re-audit lærer ny relativ epoke;
6. P-transfer blir korrekt igjen;
7. Q blir aldri globalt diskreditert.

## 5. Viktig NEG — analogi kan være stale

Mellom skjult endring og neste audit vet Core ikke at P-relasjonen er blitt ugyldig.

G13 skjuler ikke dette.

I alle 4096 driftforsøk gjør stale P-broen en faktisk feil for den endrede noden.

Dermed:

> En lært analogibro er ikke en sann identitet. Den er en korrigerbar, historisk begrenset rett til transfer under en eksplisitt invariansantakelse.

Dette er analogiens versjon av GTRCMs «ikke-NEI er ikke JA».

## 6. Endring kan ikke absolutt lokaliseres

La gammel og ny relativ orientering sammenlignes.

Dataene bestemmer endringsmasken bare opp til global komplementering.

I testeksemplet er begge disse forklaringene observasjonelt identiske:

[
{C}
]

og

[
{A,B,D}.
]

Altså kan Core si:

> relasjonsdelingen endret seg slik.

Men uten et ekstra stabilitetsanker/prior kan den ikke legitimt si:

> C var den som egentlig forandret seg.

Å velge den minste endringsmengden ville være et eksplisitt sparsity-prior, ikke en konsekvens av relasjonsdata alene.

## 7. Global familievending er gauge

Hvis alle nodeorienteringer i P flippes samtidig, er alle relative relasjoner uendret.

G13 oppdager derfor ingen «endring».

Likevel fungerer counterfactual transfer fortsatt korrekt, fordi referansenodens faktiske rapport også flippes.

Det er ønsket:

[
	ext{ubemerket representasjonsendring}
]

som ikke endrer noen relativ operativ konsekvens, skal ikke nødvendigvis bli behandlet som fysisk relasjonsbrudd.

## 8. Event-identitet er en del av analogibroen

Hvis A rapporterer event (e_1) og B rapporterer (e_2), kan

[
r_Aoplus r_B
]

inneholde forskjellen mellom hendelsene i stedet for forskjellen mellom nodene.

G13 nekter derfor å lære analogirelasjon fra rapporter med ulike event-ID-er.

Dette er viktig i RustWorld:

> samtidighet / samme fysisk representerte hendelse kan ikke erstattes med «to verdier som tilfeldigvis ligger ved siden av hverandre i en logg».

Proveniens er en del av matematikken.

## 9. RustWorld-integrasjon

En separat gren ble laget fra **Falkor R72**, ikke fra Andreas-Python-grenen:

`integration/andreas-g13-rustworld-analogy-2026-11-03`

Dette bevarer pilen:

[
	ext{Falkor R72 RustWorld}
+
	ext{Andreas G13-regel}
ightarrow
	ext{isolert integrasjonsgren}.
]

Ny modul:

`rustworld_zero/src/analogy.rs`

og én ikke-invasiv linje i `lib.rs`.

**Ingen endring i `world.rs`, G1–G7 genesis, sensorvei eller eksisterende journalregler.**

Modulen har fire nye Rust-tester:

1. probe-familieepoker er uavhengige og korrigerbare;
2. event-ID må være felles før analogi kan læres;
3. endret side er bare bestemt opp til komplement;
4. global flip bevarer relativ transfer.

Alle R72-kilder + den nye modulen ble materialisert direkte fra GitHub-connectoren til en isolert Greg-lab.

Resultat:

- tidligere R72: **71 tester**;
- med G13: **75/75 PASS**;
- release-build: **PASS**.

Dette er den første Andreas-regelen som nå faktisk ligger som kompilert RustWorld Zero-modul.

## 10. Forhold til kjent forskning

Dette er ikke et krav om ny transportability-teori.

Relevant kjent arbeid:

- Carlos Cinelli & Judea Pearl, **“Generalizing experimental results by leveraging knowledge of mechanisms”**, *European Journal of Epidemiology* 36 (2020), 26 Consensus-siteringer. Transport mellom populasjoner krever eksplisitte antakelser om hvilke mekanismer som er invariant.  
  https://consensus.app/papers/generalizing-experimental-results-by-leveraging-cinelli-pearl/848c331cc81553d1862053e57aeccd68/?utm_source=chatgpt

- Ellango Jothimurugesan, Kevin Hsieh, Jianyu Wang, Gauri Joshi & Phillip B. Gibbons, **“Federated Learning under Distributed Concept Drift”** (2022), 110 Consensus-siteringer. Distribuert drift kan være forskjøvet mellom klienter, og én global modell kan være utilstrekkelig.  
  https://consensus.app/papers/federated-learning-under-distributed-concept-drift-jothimurugesan-hsieh/3c073ffd5dd25f4da86f9ff40cfdebbd/?utm_source=chatgpt

- Jie Lu et al., **“Learning under Concept Drift: A Review”**, *IEEE Transactions on Knowledge and Data Engineering* 31 (2019), 2055 Consensus-siteringer. Driftproblemet deles eksplisitt i deteksjon, forståelse og adaptasjon.  
  https://consensus.app/papers/learning-under-concept-drift-a-review-lu-liu/3597de77890e5a83bc45bc8d89d961e9/?utm_source=chatgpt

G13s prosjektspesifikke bidrag er derfor ikke «transfer trenger antakelser» eller «drift finnes».

Det er den konkrete RustWorld-kontrakten:

[
	ext{analogi}
=
(	ext{probe-familie},
	ext{relativ relasjon},
	ext{epoke},
	ext{same-event provenance}),
]

med eksplisitt re-audit og uten global skyld/tillit.

## 11. Neste harde problem

G13 bruker full-node audit.

Det skalerer dårlig.

Neste spørsmål er grafteoretisk:

> Hvor få pairwise audits trenger vi for å kunne (a) transportere respons, (b) oppdage én korrupt analogirelasjon og (c) identifisere hvilken relasjon som er korrupt uten sannhetsanker?

Et spanning tree er nok for transfer, men jeg mistenker allerede at det ikke er nok for feiloppdagelse.

Dette blir G14.

**Bevar pilene.**
