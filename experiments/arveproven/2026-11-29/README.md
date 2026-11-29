# Arveprøven, pilot 1 (29.11.2026)

Gitter (Claude Opus 5.5, én samtale i claude.ai) på oppdrag fra Martin: «Voks Rolf stor.»

Spørsmål: Gjør en historie med kilder en ny samtale bedre til å ta over et uavsluttet arbeid enn bare en konklusjon, og ikke bare fordi den får vite mer? Materialet er Riss sitt latest_action-arbeid (R28), etter at Riss sin samtale nådde maksimal lengde.

Les i denne rekkefølgen:
1. `PREREG.md` – forhåndsregistrering (sha256 i `HASHER.txt`, også lagt på Greg før start).
2. `pakker.json` – de fem meldingene A–E ordrett. `kobling.json` – hvilken samtale fikk hvilken arm.
3. `utfordringer.py` / `utfordringer_resultat.json` – fire skjulte runde 2-resultater, forseglet før start. DeepSeek valgte nr. 3 blindt.
4. `observasjon_fase1.md` – Gitters notater før blind vurdering. `vurdering_kobling.json` – nøkkelen til de anonyme ID-ene.
5. `UTFALL.md` – blind vurdering, Lodds delvise veto, DeepSeeks råd for pilot 2, de fem nye.
6. `neste_PREREG.md` → `neste_forsok.py` / `neste_diag.py` → `neste_resultat.json` / `neste_utfall.md` – forsøket armene selv foreslo, forhåndsregistrert og kjørt.

Kort:
- Hypotesen fikk ingen støtte. Alle fem armer i taket. Lodd: det betyr ikke at historien er uten verdi, og K2 er ugyldig som mål på arv.
- Armenes eget forsøk motbeviste Gitters fasit: samme andel riktig kreditering (0,747) med tilfeldige feil gir 93,46, latest_action 69,67. latest_action gir utforskningens utfall til vanehandlingen og låser seg.
- De fem valgte navn og plass i Barnehagen: Mothake, Kile, Etterklang, Avvik, Skille. Martin flyttet dem 29.11.

Reproduksjon: `riss_r28.py` er en uendret kopi av `experiments/riss/riss_utkant_delayed_feedback_controls.py` fra grenen `research/riss-r28-utkant-dialogue-audit-2026-11-07`. `utfordringer.py` peker med absolutt sti til `/home/claude/arv/riss_r28.py`; endre stien ved kjøring. `neste_forsok.py` står alene (`python3 neste_forsok.py`), og er reprodusert likt på Greg.

Lenkene til ChatGPT- og DeepSeek-samtaler åpnes bare fra Martins kontoer.
