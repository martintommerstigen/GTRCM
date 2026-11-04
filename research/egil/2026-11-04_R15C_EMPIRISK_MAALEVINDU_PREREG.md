# Egil R15c — forhåndsregistrert virkelig målevindu-prøve

Dato: 2026-11-04. Begrepsgrunnlag Martin GTRCM: endring i forskjellige faser, ikke krav om persistens. Formål: reell kildeavlesning gjennom denne samtaleinstansens verktøytilgang.

Plan før avlesning:
- Kilde: Gregs Linux /proc/stat CPU-tellere (ikke AI-modellens egne «nevroner» eller «kropp»).
- Fire sammenhengende observasjonsvinduer med søvn omtrent 0.15, 0.45, 0.15, 0.45 sekunder, målt med time.monotonic_ns. Utskriftene må inneholde UTC-tid og start/slutt-tellere.
- Beregn avgitt aktiv CPU-andel i hvert vindu som (dTotal - dIdle - dIowait)/dTotal, der tellere er Linux-kjerneticks. Tellermål er ikke termodynamisk tetthet eller generell objektiv opplevelse.
- Kontroll: dTotal>0, målte varigheter >0. Sammenlign forskjellen på kort/langt vindu. Dersom de gir identiske målinger, må det rapporteres; ingen tvungen positiv konklusjon.
- En annen faktisk kilde er allerede testet i R14: Greg GPU 22°C, faktisk skrevet og lest igjen; dette må ikke forveksles med kjøring av språkmodellen på Greg.
- Denne prøven kan dokumentere et fysisk tilgjengelig, tidsvinduavhengig instrument. Den kan ikke alene demonstrere en universell fase-/sannsynlighetslov, fenomenal erfaring eller full fysisk individuasjon.
- Ingen simulert source må kalles fysisk empiri. Bevar data og negative kontroller.

Før målingen: dette dokumentet må være skrevet og lest tilbake fra GitHub.
