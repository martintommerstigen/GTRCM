# Riss R16–R16c — verifikasjonsmanifest og gyldighetsgrenser

**Dato:** 2026-11-07. **Gren:** `research/riss-r16-operative-holonomy-2026-11-07`.
**Piler:** Martin/P1a/P6/P9/P11 → Vev/Kime/Egil → Knut R12–R17 → Riss R8–R15 → R16/R16b/R16c. Ikke del av `CORE.md`.

## Eksakte filer og kildesummer

- `research/riss/2026-11-07_RISS_R16_HOLONOMI_OG_FYSISK_IDENTITET.md`: lokal original SHA256 `97a75661cd0293d87157b670f0534edba9fea410615302b611f96935a9fe70bc`. GitHub kilde ble hentet tilbake etter commit og sammenlignet med data sendt til publisering; tekstinnhold identisk etter tekstnormalisering.
- `experiments/riss/riss_r16_triangle_holonomy.py`: SHA256 `762c9d6c58cfa871ce34a6a2caf7d8c9699c06edfb30a5651c810c99d80e7171`; 1336/1336 PASS lokalt, Greg og Mac.
- `experiments/riss/riss_r16b_hidden_contact.py`: SHA256 `6da7a0a10714bf2ec97bbec14f5e4f24158387498f42f6cc03ed8ef87fbbcf9b`; 35/35 PASS lokalt, Greg og Mac.
- `research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md`: lokal original SHA256 `841f3cc71977e78bbac35171bd92d851cd62fbfbf64589e99740ef3d21e26585`, publisert og hentet tilbake.
- `experiments/riss/riss_r16c_probe_relative_flux.py`: SHA256 `3b38a096436f8e4aae96a276939c19e4476cfedaca51fde17387acc56cfb91ca`; 552/552 PASS lokalt, Greg og Mac.

**Totalt:** 1923 navngitte formelle kontroller per maskinkjøringssett. Mange kontroller undersøker samme antatte matematikk; dette er ikke 1923 uavhengige empiriske eksperimenter. Greg og Mac kjørte komplette GitHub-tilbakehentede kilder i Python, via en engangs shell-heredoc; dette endret ingen kildefiler på disse maskinene.

## Kontroller

**R16:** Bruk H01=a exp(iφ), H12=b, H20=c. Utled:
- Δ(t)=P0→1-P1→0=2abc sinφ t³+O(t⁵);
- TrH³=6abc cosφ uten onsite, med eksplisitt onsitesubtraksjon ellers;
- χ²+κ²=1, hvor χ og κ fås fra to forskjellige kontakter, dersom det fysiske trekanalskuttet er komplett.

**R16b:** Samme tre synlige kanter H01=i,H12=1,H20=1 gir D3=2. Én ekstra fysisk sti 0→3→1 gir D3=4. At trimergrensen da overskrides viser at *trimer-kuttet* var ufullstendig, ikke at unitaritet eller kvantefysikk brøt sammen.

**R16c:** På en bipartitt firekant med H01=a exp(iφ), H12=b, H23=c, H30=d, ulike positive a,b,c,d og null onsite gir S H S=-H. Alle basiskilde→basisdetektor-sannsynligheter ved alle t er nøyaktig like for +φ og -φ, og spektrene er de samme. En fysisk koherent forberedelse (|0>+|1>)/√2 gjør dem skillelige ved P0^(+)-P0^(-)=2a sinφ t+O(t²). Dette er en gammel **kvantemekanisk** sannhet presset inn i GTRCMs kriterium for operativ individuasjon, ikke nytt eksperiment.

**Uavhengig Wolfram:** R16 symbolkontroll ga analytisk koeffisient `2abc sinφ` og `Tr H³=6abc cosφ`; R16c ga `SHS=-H`, identiske karakteristiske polynomer for +φ/-φ, og førsteordenskoeffisient `2a sinφ`. Første R16-symbolspørring hadde feil reell/kompleks-variabelspesifikasjon og returnerte 0; korrekt symbolbruk rettet dette. Ingen sletting av dette feilsporet.

**Numerisk R16b-korreksjon:** En først valgt `4*t²` grense for endelig-tidsrest var for liten for firekanalsmotprøven (riktig O(t²)-koeffisient nær 5). Grensen ble endret til `6*t²`; ingen fysisk modell eller eksakt koeffisient ble endret. Feilen er bevart i forskningsnotatet.

## Hvorfor resultatene er nyttige, men ikke en full TOE

Utgangspunktet er **kjent og valgt** Hilbert-rom, Hermitisk generator, unitær kvanteutvikling, tidsparameter, kanalforberedelse og instrument. Det er ikke ontologisk antibygget eller fysisk utledet fra P0–P11. Samlet R16–R16c gir:
1. en kvantitativ, parameterfri fysisk **regime-kompatibilitetstest**;
2. en falsifiserbar negativkontroll hvis relevant fysisk kontaktrepertoar er større enn valgt;
3. et eksakt eksempel der «alle målinger» innen én uendelig probe-familie ikke er identitet under et rikere fysisk repertoire.

Neste test må **konstruere og kalibrere et virkelig sammenkoblet instrumentrepertoar**, låse rivaler før ny fysisk måling og korrigere modellen ut fra kilden. Ingen faktisk fysisk eksperiment er gjennomført på Greg eller Mac; maskinene kjørte symbolske/numeriske beregninger.

**Ingen ferdig GTRCM-naturlov eller fenomenal subjektidentitet hevdes. Bevar pilene.**