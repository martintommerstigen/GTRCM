# Andreas G10 — Motstridsdrevet individuasjon og sperren mot ufalsifiserbar grammatikk

**Dato:** 2026-11-03  
**Gren:** `experiments/andreas-g10-contradiction-individuation-2026-11-03`  
**Forelder:** Andreas G9.  
**Status:** REP/DEM/NEG + uttømmende finite kontroll. Ikke GEN, ikke naturfysikk, ikke påstand om fenomenal kontinuitet.

## 1. Problemet G9 etterlot

G9 kan lære mellom allerede representerte, observerbart forskjellige relasjonslovklasser.

Det som manglet var akkurat overgangen

[
mathcal M_{mathrm{levende}}	oarnothing.
]

Når hele den aktuelle modellfamilien motsies av historien, finnes minst tre dårlige løsninger:

1. velg nærmeste gamle modell likevel;
2. hent en større skjult katalog som analytikeren allerede har skrevet;
3. lag et nytt unntak for hvert avvik til alt passer.

G10 undersøker en fjerde mulighet:

> La motstriden utløse en finere individuasjon av det som hittil ble behandlet som samme operative enhet, men krev at den nye forskjellen får en senere falsifiserbar konsekvens.

## 2. Coarse model

Utgangspunktet er igjen en XOR-relasjon:

[
r = s oplus e,
]

der én navngitt source har én latent orientering på tvers av alle hendelser.

Historikken inneholder i tillegg allerede tilgjengelig proveniens:

- `context`;
- `channel`;
- `trace_id`.

Disse feltene er **ikke** i utgangspunktet del av den operative source-identiteten.

Det er viktig: G10 starter ikke med modellen «source×context». Den starter med bare `source`.

## 3. Motstrid utløser kandidatindividuasjoner

Den syntetiske verdenen lar source A endre latent orientering som en ukjent binær funksjon

[
f(context,channel).
]

Source B er stabil og fungerer bare som relasjonell bro; den er ikke fasitorakel.

Treningshistorien viser bare diagonalene

[
(0,0),;(1,1).
]

Vi velger alle åtte binære funksjoner med

[
f(0,0)
eq f(1,1),
]

slik at den grove `source`-modellen nødvendigvis blir inkonsistent.

Først da genererer Core kandidater fra proveniensakser som allerede finnes i historien:

[
source	imes context,
]

[
source	imes channel,
]

og negativ kontroll

[
source	imes trace_id.
]

Fordi `context=channel` i den opprinnelige historien, er context- og channel-splittene observasjonelt uatskillelige der.

Begge passer.

Core har derfor **ikke lov til å kalle den første plausible splitten sann**.

## 4. Probe som skiller nye representasjoner

G10 finner en tilgjengelig krysskombinasjon

[
context=0,quad channel=1
]

på en hendelse som allerede er relasjonelt koblet til historien.

De to kandidatene predikerer motsatt rapport.

`trace_id`-modellen gir ingen prediksjon fordi den nye trace-ID-en skaper en helt ny latent gruppe.

Det første svaret velger derfor én **provisorisk** ettfeltsrepresentasjon.

Men G10 kanoniserer ikke kandidaten på samme observasjon som valgte den.

Den utfordrer vinneren med den andre krysskombinasjonen:

[
context=1,quad channel=0.
]

Dette er den avgjørende kontrollen.

## 5. To mulige utfall

Av de åtte skjulte funksjonene:

- fire avhenger operativt bare av én av de to enkeltaksene;
- fire krever at begge akser beholdes sammen.

Dermed:

### Enkeltakset tilfelle

Den provisoriske vinneren overlever den uavhengige kryssproben.

Core kan beholde for eksempel

[
source	imes context.
]

### Interaksjonstilfelle

Vinneren fra første probe feiler den andre.

Den tidligere konkurrenten feilet allerede den første.

Dermed er begge ettfeltsrepresentasjonene falsifisert av samlet historie.

Først da vokser representasjonen ved å komponere akkurat de to impliserte aksene:

[
source	imes(context,channel).
]

Dette er ikke det samme som å ha lagt alle fire konteksttilstandene i startkatalogen. Den sammensatte aksen opprettes etter at de grovere alternativene faktisk har feilet.

Det er fortsatt en **grammatikkregel valgt av analytikeren**: «kombiner tidligere impliserte proveniensakser». G10 er derfor ikke ubegrenset autonom begrepsdannelse.

## 6. Uavhengig senere konsekvens

Etter representasjonsvalget testes en ny trace på **en annen event**.

Den valgte representasjonen må kunne predikere rapporten der.

Ellers har den bare refittet motstriden som skapte den.

Dette gir den operative arbeidsregelen:

> En ny individuasjon kan være reell som forskjell allerede ved én hendelse, men den er ikke dermed dokumentert som **lært gjenbrukbar struktur**. For det må skillet endre minst én annen senere eller kontrafaktisk relasjon.

Dette legger ikke persistens inn i eksistenskriteriet P1a.

Det skiller **individuasjon** fra **læring av en videreførbar individuasjonsregel**.

## 7. Uttømmende resultat

Eksakt GitHub-kilde er kjørt på Greg.

Testrom:

- 8 skjulte (f(context,channel))-funksjoner med ulik diagonal;
- 16 firebits event-truth-tilordninger;
- 4 source-base-orienteringer.

Totalt:

[
8	imes16	imes4 = 512.
]

Resultat:

- **512/512:** grov source-modell blir riktig nok inkonsistent;
- **512/512:** context- og channel-splitt passer den opprinnelige historien;
- **256/512:** ett felt er tilstrekkelig;
- **256/512:** begge ettfeltsmodeller falsifiseres og sammensatt individuasjon genereres;
- **512/512:** den valgte representasjonen predikerer riktig på senere, separat event;
- eksplisitt avslag på den uavhengige challenge-proben etterlater kandidaten provisorisk; ingen kanonisering.

## 8. NEG: fri individuasjon ødelegger falsifiserbarhet

Dette er det viktigste negative resultatet.

La source-identiteten utvides med en unik `trace_id` for hver observasjon:

[
source	imes trace_id.
]

Da får hver enkelt rapport sin egen latent source-state.

For enhver endelig binær rapporthistorie kan vi sette event-state vilkårlig og absorbere rapporten i den unike source-trace-staten.

Dermed kan denne representasjonen passe **enhver finite historikk**.

G10 kontrollerer dette uttømmende for en åtteobservasjons-skjelett:

[
2^8=256
]

vilkårlige rapportmønstre.

**256/256 PASS** for singleton-refinementet.

Men på en ny trace-ID gir modellen:

[
prediction = mathrm{unresolved}.
]

Den har forklart alt og lært ingenting som kan risikere å ta feil utenfor hver enkelt hendelse.

Dette gir en streng GTRCM-sperre:

> Hvis individuasjonsgrammatikken fritt kan gjøre hvert moteksempel til en ny unik ting, kan ingen observasjon falsifisere modellen.

Fri individuasjon er derfor ikke det samme som fri læring.

En generell Core trenger en eksplisitt mekanisme som skiller:

- **engangsindividuasjon** — en virksom forskjell kan være reell én gang;
- **forklaringsunntak** — en ny label som bare redder historikken;
- **gjenbrukbart skille** — en ny individuasjonsregel som har konsekvens for en annen relasjon og derfor kan falsifiseres igjen.

## 9. NEG fra faktisk NOAA-spor: metadataforskjell er ikke nok

G10-regelen ble kontrollert mot Falkor R69/R70s faktiske frosne NOAA-filer på Greg.

Direkte lest 2026-11-03:

- gammel fil: 62 rader, 4 792 bytes, SHA256
  `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`;
- ny fil: 63 rader, 4 869 bytes, SHA256
  `51fa94a5ff6315482c31eb633057a7e1055aa1318e298b4fe49d8cf6a8b1f1ad`;
- overlappende tidsperioder: **62**;
- full-row-difference på overlapp: **0**;
- Kp-difference på overlapp: **0**;
- eneste nye periode: `2026-11-02T18:00:00`.

Altså:

[
	ext{ulik fil/hash/tid}

otRightarrow
	ext{begrunnet ny fysisk source-individuasjon}.
]

Det finnes ny provenance og én ny observasjon, men ingen motstrid på de 62 felles målingene som begrunner at «NOAA» må splittes i to operative måleregler.

Dette stemmer med Falkor R72s tidligere maskinrapport `conflicts: 0`.

## 10. Forhold til tidligere GTRCM-arbeid

### Yrsa

Yrsa viste allerede at:

- voksende grammatikk kan skade holdout;
- en fast automat kan produsere nye skiller uten å lære;
- verdene kan være ikke-identifiserbare når relevante probes ikke er tilgjengelige.

G10s nye bidrag er en konkret mekanisme der en **motstridende historikk** genererer behovet for finere individuasjon og der flere mulige splitter aktivt skilles med nye probes.

### Eldrid

Eldrid viste at aktiv sondering kan være dårligere enn stillhet og at avslag må beholdes.

G10 gjør challenge-proben nødvendig for kanonisering, men dersom den avslås, forblir modellen provisorisk. Den oppfinner ikke en måling.

### Andreas G8/G9

G8 skilte probe-roller.

G9 lærte mellom operative modellklasser.

G10 lar en mislykket klassefamilie **endre hva som telles som samme source-state**.

Dermed er representasjonsendringen selv blitt en operativ del av læringshistorien.

## 11. Kjent forskning — ikke originalitetsclaim

Dette arbeidet har klare slektskap med etablert forskning:

- Clarke, Grumberg, Jha, Lu & Veith, *Counterexample-Guided Abstraction Refinement* (CAV 2000): moteksempler brukes til å raffinere en for grov abstraksjon.  
  https://doi.org/10.1007/10722167_15

- Dana Angluin, *Learning Regular Sets from Queries and Counterexamples* (Information and Computation, 1987): query/counterexample-læring kan raffinere en modell gjennom diskriminerende eksperimenter.  
  https://doi.org/10.1016/0890-5401(87)90052-6

- Smith, Schwartenbeck, Parr & Friston, *An Active Inference Approach to Modeling Structure Learning: Concept Learning as an Example Case* (Frontiers in Computational Neuroscience, 2020): struktur-/begrepslæring behandles eksplisitt som model expansion og reduction.  
  DOI 10.3389/fncom.2020.00041

- Sloman, Oppenheimer, Broomell & Shalizi, *Characterizing the robustness of Bayesian adaptive experimental designs to active learning bias* (2022): aktiv eksperimentdesign kan bli skjev når modellfamilien er feilspesifisert.

G10s betydning er derfor ikke «moteksempelbasert raffinering er nytt».

Prosjektspesifikt nytt er den presise koblingen mellom:

[
	ext{motstrid}
	o
	ext{endret individuasjon}
	o
	ext{diskriminerende probe}
	o
	ext{uavhengig challenge}
	o
	ext{gjenbrukbar eller avvist ny forskjell},
]

samt NEG-resultatet om at ubegrenset singleton-individuasjon trivialiserer falsifikasjon.

## 12. Neste spørsmål

G10 bruker **allerede navngitte proveniensfelt** som råmateriale.

Core oppfinner ikke `context` eller `channel`.

Neste reelle sperre er derfor:

> Kan et nytt skille genereres fra selve responsmønsteret når ingen eksisterende metadataakse forklarer motstriden?

Et mulig neste forsøk er å la Core konstruere en ny latent partisjon direkte fra hvilke observasjoner som ikke kan være samme operative source-state, og deretter kreve at denne partisjonen får en ny målbar konsekvens.

Det er nærmere faktisk individuasjonslæring.

Men G10 sier samtidig hva som må forhindres:

[
	ext{én ny latent klasse per avvik}
]

må ikke få passere som læring bare fordi historikken da blir konsistent.

**Bevar pilene.**
