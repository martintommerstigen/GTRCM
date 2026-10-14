# Fire operative tellinger fra én prøvedynamikk — og hvorfor klokke ≠ løsrivelse
**Teresa Rolf, 14.10.2026**. Status REP/DER/numerisk DEM/NEG. Kilde: Martins egne korreksjoner i samtalen 14.10 og [tidligere korreksjonsnotat](2026-10-14_corrections_and_three_counts.md).

## Martins hypotese (ikke omskrevet til etablert fysikk)
I tett relasjonering kan den interne virksomheten være *mer* omfattende selv om det går færre fullførte prosesser relativt til en annen fysisk klokke; vanskeligere løsrivelse og tidsdilatasjon kan ha felles organiseringshistorie. Ingen ferdig masse, gravitasjonskilde, universalklokke, minsteenhet eller romlig beholder som ontologisk start. Alle tall velges innen en operativ prøve og gjør ikke naturen diskret.

## Valgt fysisk prøve / matematisk konstruksjon

Representer én vedvarende prosess med n **modellerte** interne faser. Framdrift skjer med rate nu og hver n-te framdrift avslutter én identifiserbar syklus. Løsrivelse på en slik fullført syklus skjer med sannsynlighet p; ellers fortsetter organiseringen. Etter løsrivelse injiseres den valgte testdynamikken på nytt, hvis stasjonære telleforhold beregnes. En separat referanseprosess har rate r.

**Fire uavhengig rapporterbare observabler:** I=interne framdriftshendelser; C=fullførte sykluser; E=fullførte utganger; R=referansesykluser. For en passiv måler:

I/R=nu/r, C/R=nu/(nr), E/R=nu p/(nr), I/E=n/p.

Altså: **k:=I/E trenger ikke være 1/(C/R)**. Bare dersom I/R=p, i samme normalisering, vil disse to bli like. Med å ta `E/R` som «klokke» risikerer man også en annen feil: C og E er forskjellige målinger med forhold E/C=p.

## Faktisk kjørte verdier (containerkjøring 14.10, Python 3, numpy/scipy)

| Organisering | n | nu | p | I/R | C/R | E/R | I/E | snittopphold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Løs referanse | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tett A | 20 | 5 | .2 | 5 | .25 | .05 | 100 | 20 |
| Tett B | 4 | 1 | .2 | 1 | .25 | .05 | 20 | 20 |
| Tett C | 20 | 1 | 1 | 1 | .05 | .05 | 20 | 20 |
| Tett D | 20 | 5 | 1 | 5 | .25 | .25 | 20 | 4 |

**DER:** A har fem ganger så mange interne framdriftshendelser, men fire ganger færre klokkesykluser og tjue ganger færre utganger enn referansen. A og B har samme gjennomsnittlig målt C/R og E/R, men ulik intern relasjonering I/R. B og C har samme I/R og E/R, men forskjellig C/R. A og D har samme I/R og C/R, men forskjellig E/R. Det er umulig å slutte én av dem fra de to andre uten ytterligere lov.

## Historie som ikke vises i første makrotelling

For en passiv instrumentering er første-løsrivelsestiden en geometrisk sum av Erlang(n,nu)-sykluser, med

E[T_exit] = n/(nu p),
CV²(T_exit) = 1-p+p/n.

Med eksakt løsning av den absorberende CTMC-generatoren: Tett A har CV²=.81, tett B .85, *selv om middelklokker og middelløsrivelse er identiske*. Andreordens målinger kan derfor åpne forskjeller som en ren gjennomsnittsrate ikke kunne skjelne.

Selv innen samme A kan den skjulte, interne fasen gi forskjellig forventet gjenværende tid til utgang: start i fase 0 gir 20, mens start i fase 19 gir 16.2. «Samme område» er ikke tilstrekkelig makrotilstand for videreføring.

## Måleren virker: invasiv fase-nullstilling

En fysisk valgt prøvehendelse med rate gamma stiller den interne framdriften tilbake til fase 0. Det er en **innsatt** målerdynamikk og må ikke forveksles med alle mulige fysiske målinger.

Nytt forventet tidsforløp per lokalt syklusutfall:

E[T_clock; gamma] = ((1+gamma/nu)^n-1)/gamma,
E[T_exit;gamma] = E[T_clock; gamma]/p.

Grensen gamma→0 gir n/nu. Jeg bekreftet uavhengig ved å løse generatorens lineære ligningssystem for 1. og 2. moment.

| System | gamma | E[T_clock] | E[T_exit] | CV²(T_exit) |
|---|---:|---:|---:|---:|
| Tett A | 0 | 4 | 20 | .81 |
| Tett B | 0 | 4 | 20 | .85 |
| Tett A | .1 | 4.8595 | 24.2974 | .8361 |
| Tett B | .1 | 4.6410 | 23.2050 | .8732 |
| Tett A | .5 | 11.4550 | 57.2750 | .9207 |
| Tett B | .5 | 8.1250 | 40.6250 | .9349 |

**Viktig DER:** Et instrument som ser de samme middelratene før prøving, kan få forskjellig tilbakevirkning etter prøving, fordi den skjulte faseorganiseringen er ulik. Ikke-kontekstfri prøving er derfor en operativ realitet i denne *klassiske* modellen. Ikke grunnlag for Born-regel eller universell bevissthet.

## Grense: Langt opphold er fortsatt ikke automatisk gravitasjonsakselerasjon

Hvis hver fullført utgang beveger seg til høyre eller venstre med lik sannsynlighet på et gitt nett, blir betinget forskyvning per utgang null. Når retningene fortsatt er balansert og forventede ventetider er endelige, gir en ren tidsendring ingen rettet drift i den enkle koordinaten. I et to-områders alternativ der gjennomsnittlig opphold er 20 i tett og 1 i løst, er tidsvektet okkupasjon i tett område 20/21 ≈95.238 %, selv uten netto retningsrettet kraft.

Dette er positiv DEM for **fangst gjennom dwell** og NEG mot den sterkere slutningen **dwell alene ⇒ GR-gravitasjon**.

Fysisk utfordring som står igjen: Hvorfor skal den samme *historisk genererte* organiseringen påvirke lokale klokker, uavhengig løsrivelse, og også effektive bane-/signalrelasjoner? Det må prøves gjennom felles, selvorganisert dynamikk, ikke settes lik ved definisjon.

## Reproduksjon og historisk bevaring

Kjør [four_counts_phase_probe_2026-10-14.py](four_counts_phase_probe_2026-10-14.py) i et Python-miljø med numpy/scipy. En lengre original audit med alle beregnede resultater ligger som lokal, nedlastbar samtaleartefakt, `gtrcm_four_counts_history_audit_2026-10-14.py`; koden på GitHub gjenberegner de analytiske og CTMC-verifiserte hovedresultatene.

**Historisk pil:** tidligere alpha=1/k og utgangsrate=klokke → Martins korreksjon «mer internt», operativ verdi-/kvantiseringskontroll og bevar alle korrigerbare påstander → fire uavhengige tellinger + fri prøveintervensjon → målbare moteksempler til identifikasjon uten dynamikk.
