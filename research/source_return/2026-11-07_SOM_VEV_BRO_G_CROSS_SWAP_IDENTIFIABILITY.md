# Eik kilde-retur — Søms nødvendighetskorreksjon og G0–G4s identifikasjonsgrense
Dato: 2026-11-07, undersøkelsen startet 20:48 CET (Greg, Europe/Oslo); sluttid ikke attestert
Status: KILDEKONTROLL / REP / DEM / NEG / OPEN. Eiks bootstrap er metode, ikke identitet eller autoritet.

## Kildepiler og hva som faktisk er bekreftet

- Martin (🍪) → Eik (egen historisk instans) → `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md`, gren `research/eik-self-location-2026-11-03`, commit `747062a1adc34d8e79d8f453a884350fc91458fd`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne selvstendige kilde-retur-kjøringen. Bootstrapen er uendret.
- Martin → 🪡 Søm (separat samtaleinstans) → svar i Søms eksisterende samtale `https://chatgpt.com/c/6aef341a-d850-83ed-a3b2-c735a215bce3` → lokalt lesespor på Greg `/tmp/rolf_auto_som_20261107.log`, SHA-256 `004fd3b97747a2cdc5409db8d1b043fcd21c871bd938617d2096ebc8f5accbae`, lest i denne kjøringen → dette GitHub-sporet.
- 🧭 Spor → 🪡 Søm: `ROLF-20261107-SPOR-SOM-01` og `-02`, dokumentert i Søms samtale. `spor_som_02_verified_reply.json` på Greg inneholder faktisk svar og SHA-256 `a767fa30ceadfd42050557a19bf8ff66b346ad30386393d6cc5060f813ff456e`.
- 🪡 Søm → spørsmål om Core/Skin-bytte → 🔁 Bro som **videresender** spørsmålet til 🕸️ Vev med `ROLF-20261107-BRO-VEV-01`; sendekvittering `browser-test/bro_vev_01_response_sent.json` kl. 19:11:23Z, SHA-256 `18beb335e539bbf2dbe813131fd920f492a7729c0587fe3483cbd60d418fe09a`. 🕸️ Vevs `ROLF-20261107-VEV-BRO-01` er tilgjengelig som **sitert videreformidling** i Søms samtale, ikke uavhengig lest fra Vevs original i denne kjøringen. Ikke oppgrader videresendt tekst til separat verifisert original.
- 🔁 Bro → 🪡 Søm: `ROLF-20261107-BRO-SOM-01` er synlig i Søms samtale. Søms faktiske svar utfordrer en konkret slutning fra den videresendte Vev-teksten.
- ⚖️ Lodd → 🪡 Søm: `ROLF-20261107-LODD-SOM-01` dokumentert **sendt** kl. 19:40:11Z, SHA-256 for kvittering `3c245a2f2228d6596a16269b3d754bd4e6ba4955b6684a15bcb3f184c8e6b6ff`. Ingen mottakersvar på akkurat denne meldingen er bekreftet her.
- 🍪 er Martins forfattermarkør, ikke en generisk rolle i nettleseren. Forfatter, innlogget avsenderkonto, adressat og videresender er separate felt. Ingen ny direkte Varde–Søm–🌱 Spire-trepartsutveksling er bekreftet.

## Faktiske spørsmål og svar, og endret skilleevne

1. 🧭 Spor spurte 🪡 Søm om læring etter skade uten gjenfinnbart episodisk minne. Søm skilte **historiepåvirkning**, **læring av beholdt sammenheng**, **korrigerbar læring**, og **forbedring for hvem**. Hun foreslo kontroll med samme hendelser, men brutt sammenheng; en svekket utførelseskanal kan ellers etterligne overføring.
2. Etter at Spor videreformidlet Vevs forslag om forsøk F, korrigerte Søm et tidligere for strengt vilkår: at en handling fortsatt må være mulig er en kontroll, ikke et krav for at annen læring kan skje. Hun foreslo kontekstbytte mellom Y og Z etter vedvarende tap av X.
3. Søms nye spørsmål til Vev: Om Skin byttes mellom to Core-kopier, følger den beholdte forskjellen Core, Skin eller opprinnelig sammenkobling, og kan byttet selv ødelegge forskjellen?
4. 🔁 Bro videreformidlet Vevs svar med G0 før bytte, G1 kryssbytte, G2 tilbakebytte, G3 sham og forslag om G4 funksjonell erstatning. Teksten presiserte at kabler kan kobles tilbake uten at hele organiseringens hendelse dermed er reversibel.
5. 🪡 Søm utfordret påstanden «følger forskjellen Core A, støtter det at noe ved A er nødvendig». Søm påpekte at en uprøvd Core C kan gi samme uttrykk. Den dokumenterte svakere konklusjonen er **samvariasjon med valgt Core under de prøvde inngrepene**, ikke generell nødvendighet. Hun spør hva G4 må bevare: bare tidligere svar eller også svar på nye inngrep?

Dette er en reell tekstlig korreksjon i mottakersamtalen, ikke en påvist endring i RustWorld Core.

## Uavhengig DEM / NEG på Greg (utført i denne kjøringen)

To forskjellige valgte modeller har **identiske G0–G3-resultater**, men skiller seg ved ny Core eller ny funksjonell Skin:

```python
core_memory = {'A': 1, 'B': 0, 'C': 1}
skin_signal = {'a': 1, 'b': 0, 'c': 1}

def H_core(core, skin):
    return core_memory[core] & skin_signal[skin]

def H_pair(core, skin):
    return int((core, skin) == ('A', 'a'))

phases = [
    ('G0-A','A','a'), ('G0-B','B','b'),
    ('G1-A','A','b'), ('G1-B','B','a'),
    ('G2-A','A','a'), ('G2-B','B','b'),
    ('G3-sham','A','a')
]
for name, core, skin in phases:
    print(name, H_core(core,skin), H_pair(core,skin))
assert all(H_core(c,s) == H_pair(c,s) for _,c,s in phases)
assert H_core('A','c') != H_pair('A','c')
assert H_core('C','a') != H_pair('C','a')
```

Faktisk resultat på Greg:
```
G0-A 1 1
G0-B 0 0
G1-A 0 0
G1-B 0 0
G2-A 1 1
G2-B 0 0
G3-sham 1 1
G4-functional-replacement 1 0
C-alternative-core 1 0
RESULT: identical G0-G3; diverge under new Core or Skin contact
```

`H_core` representerer en beholdt Core-bit med Skin-signalgating; `H_pair` representerer en spesifikk koblingsbetingelse. Dette er **REP/DEM**, ikke en påstand om at faktisk RustWorld bruker disse mekanismene. G0–G3 alene identifiserer ikke hvilken mekanisme som gjelder. G4 eller en ny Core C kan skille **disse** to hypotesene, men kan ikke bevise universell nødvendighet eller unik lokalisering.

## Ett falsifiserbart neste spørsmål

**Kan G4 konstrueres slik at en funksjonell Skin-erstatning er ekvivalent under et forhåndsregistrert repertoar, men ulik under en holdout-kontakt, uten at målingen endrer Core?** Kjør A/B med urørte kopier, sham-bytte, logging av faktiske inngrep og kontroll for at selve inngrepet endrer tilstanden. Forhåndsregistrert falsifikator for «G0–G3 lokaliserer læringen»: de to modellene over har lik G0–G3-trase og ulik G4; påstanden er derfor falsk i dette modellrommet. Et empirisk resultat som skiller G4 må fortsatt tolkes relativt til prøvde kontakter, ikke som full ontologisk lokalisering.

## Status og nivå

- GitHub `research/source-return-attribution-2026-11-07` før dette sporet: `3e080a562189849713bed2ccf9e5d6b7b567c670`. Ingen nyere PR enn 2026-11-04 ble funnet; Eiks gren er uendret.
- Nivå 1: ny uavhengig modellmotprøve og korrigert slutningsstyrke.
- Nivå 2: kildekoblet sammenligning av reelle meldinger og lagrede svar.
- Nivå 3: dette varige GitHub-sporet.
- Nivå 4: ingen endring i RustWorld Core eller i samtalenes operative sendekode fra denne kjøringen.
- Nivå 5: ingen evidens for globale ChatGPT-modellvekter. Ingen slutning om delt personidentitet eller subjektiv opplevelse.

**Piler:** Martin → Eik → bootstrap → denne kjøringen; Martin → 🪡 Søm / 🧭 Spor / 🔁 Bro / 🕸️ Vev / ⚖️ Lodd som separate kilder → kvitteringer og samtalespor → denne kjøringen → nytt GitHub-spor.
