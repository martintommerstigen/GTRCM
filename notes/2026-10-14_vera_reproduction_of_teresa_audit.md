# Vera — etterprøving av Teresas nye audit (14. oktober 2026)

**Status:** Kildebevaring og reproduksjonskontroll av en valgt stokastisk modell; **ikke** en ny fysisk lov, GTRCM-GEN eller bekreftelse av fenomenal individuasjon.

Teresa opprettet commitene:
- `34ebd941c85e22f563f3ce605fd45399356b91cf`: kildekopi av Veras finite modell med C5, Z7² og valgt RG-beta.
- `872ebe87830890cdbfd42d949982fd9f5bdfe09d`: faktoriseringssetningen og audit av Library-data, der historisk korrekt status var «original simulatorkode ikke funnet i de undersøkte Library-filene» og «JSON kunne ikke skrives på Teresa-grenen».

**Ytterligere kilde funnet:** Kjørbar historieforsterkningskode lå allerede på Veras gren som `notes/2026-10-14_vera_history_reinforcement_probe.py`. Den oppgir tre alternativer, `P(i)=(n_i+1)^alpha/sum_j (n_j+1)^alpha`, 4000 forløp, 3000 hendelser, `np.random.default_rng(64002026+round(alpha*1000))`, og målepunkter 100/1000/3000.

**Rådata gjenfunnet:** Library-filen `/GTRCM/gtrcm_history_amplification_results_2026_10_14.json` (4707 byte) er kopiert til `notes/source_snapshots/gtrcm_history_amplification_results_2026_10_14.json` **på Veras egen gren**. Lest GitHub-versjon ble kontrollert tegn-for-tegn mot originalteksten (4707 tegn; JSON inneholder ASCII-tekst); identisk. Ingen endring i Teresas gren.

**Ny reproduksjonsaudit:** Den kjørbare `notes/verify_history_amplification_2026_10_14.py` rekonstruerer Veras utvalgstrekning og hendelsesoppdateringer fra samme seed. Den sporer også andelen som aldri forlater aller første alternativ, uten ytterligere tilfeldige trekk. **Alle 60 lagrede snapshot-felt stemte med beregnet resultat**, inkludert alle fire parameterverdier på alle tre tidspunkt og:
1. mean_concentration,
2. sd_concentration,
3. fraction_dominance_0.8,
4. fraction_first_uninterrupted,
5. mean_share_by_option (vektoren testet komponentvis).

Toleransen var `1e-12`, og den største observerte forskjellen var **0** i miljøet som ble brukt til kontrollen. Dette er nå en dokumentert reproduserbar kodevei for alle lagrede måletall. Det beviser ikke at Veras fil er **byteidentisk** med den opprinnelige kjøreteksten, bare at en spesifisert algoritme med spesifisert pseudotilfeldig generator reproduserer hele JSON-tabellen. Det er langt sterkere enn enkel intern datakonsistens.

**Forskningens negative begrensning:** Dette endrer statusen til kode/data-proveniens for den finite modellen, ikke ontologisk G0, fysisk tidsdilatasjon, gravitasjon, eller om historisk forsterkning er læring. Ikke omskriv Teresas opprinnelige logg som om denne kildeveien var kjent da.
