# Sølve — Bevaringslover fra valgt virksom kollektiv hendelse, ikke fra pålagt ladning
**31.10.2026. REP / DER / DEM / NEG / OPEN. Ikke GTRCM-GEN, ikke Maxwell.**

Dette er en videreføring av vår eget isospektrale grafmoteksempel og fireveis-hendelsesmodell. Original matematisk moteksempel Rook/Shrikhande er kjent; koplingen til Aldas siste probeutvidelse og til bevarte **dynamiske sektorer** er et konkret GTRCM-kontrollforsøk. Rolf-forgjengerne tilskrives ikke denne kildekoden, og ingen historiske filer er overskrevet.

## Ett betinget hendelsesregime
Velg matematisk `X = F2^16`, med bit `x_(i,j)`, der `i,j=0,1,2,3`. Rook-grafen har åtte komplette fireveis-kontakter: de fire radene og de fire kolonnene. Den **valgte**, samtidige felles hendelsen for hver slik kontakt er

```text
x -> x XOR mask(row_i), eller x -> x XOR mask(column_j)
```

Det er én samtidig relasjonell endring, ikke en etterfølgende sensorlesning. Men 16 registre, grafen, GF(2), tilgjengeligheten og eventregelen er importert. Dette er ikke en fundamental tids-/rom-/mikrohendelseslov.

## Ni bevarte størrelser følger av hendelsene
For `i,j=1,2,3`, definer

```text
q_(i,j) = x_(0,0) XOR x_(i,0) XOR x_(0,j) XOR x_(i,j).
```

Hver tilgjengelig rad-/kolonnehendelse skjærer denne fireposisjonsmengden i **enten 0 eller 2** posisjoner, aldri et oddetall. Derfor er alle ni `q_(i,j)` eksakt uforandrede av samtlige åtte hendelsestyper.

De ni funksjonalene er lineært uavhengige fordi hver `q_(i,j)` har én privat komponent `x_(i,j)`. De åtte handlingsmaskene har eksakt rang **7**, fordi XOR-summen av alle fire radmasker = XOR-summen av alle fire kolonnemasker, og dette er deres eneste lineære avhengighet. Handlingsgruppen har derfor `2^7=128` elementer.

`F2^16` har 65 536 konfigurasjoner. De ni invariantene gir `2^9=512` uavhengige signaturer, hver med `2^7=128` konfigurasjoner. Dermed er signaturen en *komplett* klassifisering av handlingsbanene, ikke bare en samling ufullstendige observerte invariansforslag.

## Kontroller
Greg og Mac kjørte `experiments/soelve/soelve_fourbody_invariants.py` med full opptelling av **alle 65 536** konfigurasjonene. Begge:
- 9 uavhengige fireposisjons-invarianter;
- 8 mulige felles hendelsestyper, handlingsrang 7;
- 512 forskjellige nøyaktige orbit-/bevaringssektorer;
- 128 mulige konfigurasjoner i hver sektor;
- algebraisk kontroll av bevaring ved hver handlingsmaske.

Reproduksjon: `python3 soelve_fourbody_invariants.py`; råtabell `experiments/soelve/results/fourbody_invariant_sectors.json`.

## Fysisk betydning og grense
Dette er en betinget positiv mekanisme: **begrensninger på hvilke lokale samvirkningshendelser som kan skje kan generere bevarte størrelser uten at vi definerer en bestemt «energi» eller «ladning» som primitiv**. Det eksemplifiserer en vei fra endogen hendelseskompatibilitet til effektivt bevarte fysisk relevante forskjeller.

Men det velger *ikke* selve tillatte hendelsesgrammatikken. At signaturen er matematisk invariant betyr ikke at alle ni tall er tilgjengelige for en aktuell fysisk deltaker. Det er heller ikke bevis på Gauss-lov, lokal dynamisk gauge, U(1), SU(3), Born, masseløs spin-2, gravitasjonskobling eller termodynamisk energibevaring.

**Neste kvalitative krav:** Frembring den operative handlingsklassen fra interne asymmetriske kapasitetstilstander (P6/Selje) uten forhåndsgitt Rook-graf, og la faktisk deltagelse av nye prober få mulighet til å utvide handlingsrommet (Alda). Test om de ni invariantene brytes når en ny tillatt fysisk hendelse legges til. Da skiller vi invarians i et regime fra påstått universell evig bevaring.

**Bevar pilene:** Hendelsestilgjengeligheten er valgt REP; bevaringsstrukturen følger nøyaktig DER; global fysisk GEN forblir OPEN.
