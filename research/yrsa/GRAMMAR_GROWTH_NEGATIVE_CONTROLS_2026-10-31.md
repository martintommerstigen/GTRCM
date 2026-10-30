# Yrsa — grammmatikkutvidelse med negativ kontroll (2026-10-31)

Kjørt Python-forsøk: `grammar_lab.py`, 100 deterministiske splitt per miljø (8 trening, 4 validering, 4 holdout), 16 binære tilfeller. Kandidatgrammatikk vokser fra 4 sensoratomer til 135 distinkte sannhetstabeller ved sammensetning med AND og XOR i inntil to runder. CORE kan avslå lokalt. Skåring er enkel flertallsregel på (z,probe), med z=x XOR y.

| Konsekvensmekanisme | Baseline /400 | Atomprober /400 | Vokst grammatikk /400 |
|---|---:|---:|---:|
| z XOR u | 141 | 382 | 382 |
| z XOR (u AND v) | 271 | 246 | 301 |
| z XOR u XOR v | 142 | 110 | 374 |
| z | 400 | 400 | 400 |

**NEG:** Flere kandidater kan skade generalisering: atomprober scorer *dårligere* enn baseline i to miljøer. Grammatikken er skrevet av analytikeren, ikke oppfunnet av en autonom node. Det er ikke evidens for ubegrenset oppdagelse. Selv en valideringsgevinst garanterer ikke holdout-gevinst.

**Ikke-identifiserbarhet:** Verden f(c)=z XOR u og g(c)=z XOR u XOR v er identiske på alle tilgjengelige tilfeller der v=0, men forskjellige når v=1. Ingen algoritme med bare disse observasjonene kan avgjøre hvilken verden som gjelder. Den må få tilgang til et skille som kan endre v, eller ærlig oppgi underbestemmelse.

**Arkitektur:** SKIN kan foreslå prøver, CORE kan avslå. En god observatorierapport må oppgi antall kandidater, holdout-effekt, negative resultater og hvor skillemulighetene ikke er tilgjengelige.

Koden er også laget som komplett lokal fil i denne økten. Ikke påstått GPU-kjøring eller virkelig RustWorld-integrasjon.
