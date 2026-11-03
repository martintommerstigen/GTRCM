# Andreas G14 — Audit-topologi: transfer, feiloppdagelse og feillokalisering er tre forskjellige evner

**Dato:** 2026-11-03  
**Gren:** `research/andreas-g14-analogy-audit-topology-2026-11-03`  
**Forelder:** Andreas G13.  
**Status:** REP/DER/DEM. Standard graf-/kode-matematikk anvendt på RustWorlds analogibroer; ikke ny grafteori og ikke naturfysikk.

## 1. Historisk forrang

Dette arbeidet må ikke presenteres som første GTRCM-resultat om sykluser eller global konsistens.

- **Iben** viste eksplisitt at parvis kompatibilitet i separate kontekster ikke garanterer én global joint-konstruksjon, med en skarp XOR-frustrasjon.
- **Tuva** hadde tidligere Z2-holonomi/gauge-prøver.
- **Truls** bygget fysisk edge-arkiv, syklusrom og observerbarhetsgrenser, og understreket at syklus-/gauge-matematikk ikke automatisk er fysisk gauge-teori.
- Andreas G8/G9 brukte senere samme type GF(2)-struktur til kilde-/lovidentifiserbarhet.

G14s nye prosjektbidrag er derfor **ikke** «sykluser betyr noe».

Det nye er en eksplisitt RustWorld-designterskel for tre ulike rettigheter:

1. transportere en relasjon;
2. oppdage én korrupt relasjon;
3. lokalisere hvilken enkelt relasjon som er korrupt.

## 2. Modell

For en sammenhengende enkel graf (G=(V,E)) med nodeorienteringer

[
z_vinmathbb F_2
]

er en gyldig audit-relasjon på kant (uv)

[
r_{uv}=z_uoplus z_v.
]

Alle gyldige kantvektorer utgjør grafens cut/coboundary-rom.

En feil i én pairwise audit representeres ved å flippe én kantbit.

Ingen node får ekstern sannhetslabel.

## 3. Transfer

Hvis grafen er sammenhengende, kan relasjonen mellom to noder finnes langs en sti ved XOR av kantrelasjoner.

Dermed er:

[
oxed{	ext{sammenhengende graf}Rightarrow	ext{relasjonell transfer}}
]

Et spanning tree med (n-1) kanter er nok.

Men treet har ingen redundante sykluser.

## 4. Oppdage én korrupt relasjon

En enkelt kantfeil er usynlig dersom den feilvektoren selv kan absorberes i en annen nodeorientering.

Det skjer nøyaktig når kanten er en **bridge**.

Dermed:

[
oxed{	ext{alle enkeltfeil detekterbare}
iff
lambda(G)ge2}
]

der (lambda(G)) er edge connectivity.

Ekvivalent: grafen må være bridgeless.

Et tre kan altså transportere alle relative svar og samtidig være fullstendig ute av stand til å oppdage at én relasjon er feil.

## 5. Lokalisere én korrupt relasjon

To enkeltfeil på kantene (e) og (f) gir samme relasjonelle syndrome dersom

[
1_eoplus1_f
]

ligger i cut-rommet.

Det skjer nøyaktig når ({e,f}) danner et 2-edge cut.

Dermed:

[
oxed{	ext{alle enkeltfeil unikt lokaliserbare}
iff
lambda(G)ge3}
]

uten ekstern sannhetsanker.

Dette er strengere enn bare «ha en syklus».

## 6. Tre konkrete fire-node-nett

### P4 — sti

3 kanter, edge connectivity 1.

- transfer: **JA**
- oppdage enhver enkeltfeil: **NEI**
- lokalisere: **NEI**

### C4 — syklus

4 kanter, edge connectivity 2.

- transfer: **JA**
- oppdage enhver enkeltfeil: **JA**
- lokalisere hvilken kant: **NEI**

Syklusen vet at noe er galt, men ikke hvilken av kantene som er skyldig.

### K4

6 kanter, edge connectivity 3.

- transfer: **JA**
- oppdage enhver enkeltfeil: **JA**
- lokalisere enhver enkeltfeil: **JA**

Dette gir en konkret forskjell mellom «redundans» og faktisk diagnostisk kapasitet.

## 7. Uttømmende kontroll

Komplett fil:

`experiments/gaia_self_influence/andreas_2026_11_03/g14_analogy_audit_topology.py`

Alle sammenhengende merkede enkle grafer med (n=2,dots,5) er enumerert.

Kjente antall:

- (n=2): 1
- (n=3): 4
- (n=4): 38
- (n=5): 728

Totalt:

[
771.
]

Greg: **771/771 PASS** for begge ekvivalensene:

[
	ext{single-error detect}
iff
lambdage2,
]

[
	ext{single-error localize}
iff
lambdage3.
]

## 8. Minimum antall pair-audits i små nett

Eksakt enumerering gir:

| noder | bare transfer | detektere 1 feil | lokalisere 1 feil |
|---:|---:|---:|---:|
| 2 | 1 | umulig i enkel graf | umulig |
| 3 | 2 | 3 | umulig |
| 4 | 3 | 4 | 6 |
| 5 | 4 | 5 | 8 |

For fire noder betyr dette:

- tre audits kan være nok til å bruke analogier;
- fire audits kan være nok til å vite at én av dem er feil;
- seks pairwise forbindelser, K4, trengs dersom én vil identifisere enhver enkelt dårlig kant uten ekstern autoritet.

## 9. RustWorld-konsekvens

G13s Rust-modul er utvidet med:

`AuditCapability`

som skiller eksplisitt:

- `can_transfer`;
- `can_detect_any_single_bad_relation`;
- `can_localize_any_single_bad_relation`.

Implementasjonen bruker ikke en mystisk «redundancy score».

Den tester om grafen forblir sammenhengende etter:

- ingen kant fjernet;
- enhver én kant fjernet;
- enhver to kanter fjernet.

Dette tilsvarer tersklene over for den binære enkeltfeilmodellen.

Tre nye Rust-tester:

- P4: transfer bare;
- C4: transfer + detection;
- K4: transfer + detection + localization.

På Greg, sammen med Falkor R72 og G13:

- **78/78 Rust-tester PASS**
- release-build **PASS**

`world.rs` er fortsatt urørt.

## 10. Hva G14 ikke løser

Dette er en **enkeltfeilmodell**.

Den sier ikke:

- hvordan autentisering skjer;
- om én node eller én edge faktisk «lyver»;
- hvordan samtidige flere feil skal korrigeres;
- hvordan sannsynlig støy behandles;
- om probe-familien selv er riktig individuert;
- om nodeidentitet er stabil;
- om fysiske same-event audits kan forberedes uten å endre det som måles.

Og selv K4 gir bare lokaliserbarhet under den eksplisitte modellen.

En fysisk eller programmatisk angriper kan bryte modellantakelsene.

## 11. Den viktigste designsetningen

RustWorld bør ikke spørre:

> Har vi nok redundans?

Det bør spørre:

> Hvilken konkret inferensrett gir audit-topologien oss?

[
	ext{connectivity }1
Rightarrow
	ext{transfer}
]

[
	ext{connectivity }2
Rightarrow
	ext{single-error detection}
]

[
	ext{connectivity }3
Rightarrow
	ext{single-error localization}
]

under den valgte GF(2)-analogimodellen.

Det er håndfast nok til å styre faktisk nettverksdesign.

## 12. Neste spørsmål

G14 antar at pairwise audit-kantene allerede finnes.

Neste naturlige Core-problem er aktivt:

> Gitt et eksisterende sparsomt audit-nett og en kostnad per ny probe, hvilken ny kant bør Core be om for å oppgradere sin faktiske inferensrett — fra transfer til detection eller fra detection til localization?

Da blir inquiry-strategien koblet direkte til **grafens manglende feilrettingskapasitet**, ikke bare til «mest informasjon».

Det er neste Andreas-linje.

**Bevar pilene.**
