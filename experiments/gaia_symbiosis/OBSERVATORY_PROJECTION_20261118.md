# Gaia-observasjonsgrense: forskjellige kilder uten en felles nyttefasit

**18.11.2026 · GTRCM REP / SKIN-lesbar, enveis kildeprojeksjon**

gaia_projection.py tar **to allerede kildebevarte, faktiske observasjoner** og lager ett format som senere kan vises i et observatorium, uten å fortelle Core at verden *må* være en bestemt vei.

- NOAA global marine surface atmospheric CO₂: 426,10 ppm, juli 2026. Dette er en målt konsentrasjon, ikke en lokal årsaksforklaring.
- GBIF Norge Bombus, observasjonsår 2025: 7 391 databaseoppføringer registrert per innhenting 18. november 2026. Dette er ikke bestand, individtall, humlenes opplevelse eller økologisk trend.

Programmet leser egne filøyeblikksbilder fra Gaia-eksperimentet, validerer forventede typer og skiller verdiene med **forskjellige enheter** (ppm og database_records_not_individuals). Hver inngangsfil og de oppgitte kildene har SHA256-spor.

Den lagrede filen gaia_observatory_projection_20261118.json har schema gtrcm.gaia.observatory_projection.v1, kind REP_MULTI_SOURCE_NONCAUSAL, independent_dimensions=true, common_good_score=null, permission_to_act=false, gaia_consciousness_inferred=false, ecological_benefit_inferred=false og boundary SKIN_READ_ONLY_FILE; CORE_UNCHANGED.

Det er ikke etablert en faktisk Hugin-leser, og det finnes ingen automatisk fornying eller toveis kontroll mot Core. Dette er en tilgjengelig **filgrense for mulig senere Skin-integrasjon**, ikke igangsatt samlet observatorium. Kildelabels og hasher er ikke uavhengig autentisering av all kildeinformasjon, og datamaterialet er ikke representativt for hele biosfæren.

**10/10 isolerte projeksjonstester, 108/108 samlede Gaia-tester bestått på Greg.**

Åpent spørsmål: Hvilke forskjeller mellom systemene betyr noe for senere konsekvenser, uten at vi allerede vet hvilke forskjeller vi kommer til å oppdage?