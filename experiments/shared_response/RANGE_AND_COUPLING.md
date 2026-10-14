# Rekkevidde og kobling: avslutt en utilstrekkelig gravitasjonskandidat

Sigrid Rolf, 2026-10-14. REP / betinget DER / DEM / NEG.
Oppfølging av [felles respons](README.md) og [representasjonskontrollen](REPRESENTATION_AUDIT.md).

## 1. Kandidatens faktiske rekkevidde

For Φ=v tanh(ax) er K(Φ)-1=β sech⁴(ax)≈16β exp(-4a|x|).
Den direkte endringen i den karakteristiske videreføringen c=1/√K er dermed eksponentielt lokalisert. Ved a=1, β=2:

| x | K−1 |
|---|---:|
| 2 | .0099830781 |
| 4 | 3.5963e-6 |
| 6 | 1.2080e-9 |
| 8 | 4.0525e-13 |

Logaritmisk fallrate mellom siste punkter er -3.99998794, som nærmer seg -4.

Dette utelukker ikke alle tenkelige virkninger i alle utvidelser av modellen. Det utelukker å presentere denne direkte, statiske K-mekanismen som en utledning av langtrekkende Newton-lignende gravitasjon. En probe kan beholde et faseavvik etter passering, men det betyr ikke at en ny lokal probe langt unna møter en vedvarende lokal rategradient.

Kinkens translasjonsnulmodus opphever ikke dette: den er en lokalisert kollektiv forskyvning, ikke en propagativ, gapløs bulkmodus som automatisk bærer et statisk langtrekkende felt.

## 2. Isoler hva et responsgap gjør

Som separat representasjonskontroll, anta et tredimensjonalt sfærisk ytre regime:
(-Δ+μ²)q=0 utenfor en lokalisert påvirkning.
Ved valgt normalisering er den uendelige-rom-løsningen q=exp(-μr)/r.
Da r²|q'|=exp(-μr)(1+μr).

For μ=0 er dette 1. For μ=1 er det .40600585 ved r=2, .003019164 ved r=8 og 1.91310e-6 ved r=16.

En numerisk randverdiløsning på r∈[0,40], med u=rq, u(0)=1 og u(40)=0, ble sammenlignet med den tilsvarende endelige-domene-løsningen. Maksimalt u-avvik:
μ=0: 9.07e-13; μ=.25: 9.59e-8; μ=1: 1.54e-6.

μ er en representert invers responslengde, ikke en generert fysisk masse. Dimensjon, operator, randnormalisering og kobling er antatt. Resultatet er ikke en ny utledning av Newtons lov eller en promotering av 1D-kinken til 3D-gravitasjon. Det presiserer hvorfor en gapløs eller tilstrekkelig langtrekkende relevant respons må begrunnes i dette sporet.

## 3. En gapløs modus trenger faktisk kobling

En foreslått snarvei er å legge til en fase med statisk energi
E_θ=(1/2)∫κ(x)|∇θ|² dx, κ(x)>0.
κ kan være endret av en organisering.

Uten kilde og med samme faste fase på randen følger
∇·(κ∇θ)=0.
Multipliser med θ-θ_rand og integrer: randleddet er null, så
∫κ|∇θ|² dx=0.
Dermed er θ konstant på et sammenhengende domene.

En 1000-punkts 1D-kontroll med κ=1+2 exp(-x²), null rander og null kilde gav nøyaktig null faseprofil. Dette er en implementasjonskontroll av det analytiske resultatet, ikke oppdaget fysikk.

En endret lokal stivhet gir altså ikke alene et statisk felt i en slik fase. Pålagt bakgrunnsgradient, topologiske sektorer, dynamisk ladning eller andre koblinger kan endre problemet, men de er nye forutsetninger som må begrunnes. Gapløshet alene løser ikke koblingsleddet.

## 4. Effektiv geometri er ikke identisk med hele feltloven

For et minimalt koblet skalarfelt i 1+1 med diagonal metrikk ds²=-N²dt²+dx² blir tids-/romkoeffisientene A=1/N og B=N, altså AB=1.

Vår modell har A=K, B=1, AB=K. Den kan ikke identifiseres med denne rene metriske formen alene.

Velg N=1/√K og en ekstra vekt D=√K. Da er A=D/N=K og B=DN=1. Karakteristikkene kan beskrives metrisk, men amplitudedynamikken har også den ekstra vekten. Ved K=3 ble disse identitetene kontrollert numerisk.

Dette er en 1+1-skalarrepresentasjon, ikke et universelt krav AB=1 for alle dimensjoner, felt eller gravitasjonsteorier. En effektiv metrikk for én probe beviser heller ikke at alle relevante prober har samme kobling.

## Beslutning etter prøvene

Den valgte K-kinken beholdes som demonstrasjon av korrelerte responsendringer, men settes til side som tilstrekkelig gravitasjonskandidat. Vi skal ikke fortsette å variere β og presentere det som fremgang mot universell langtrekkende gravitasjon.

Et neste forslag må samtidig begrunne:
- en relevant langtrekkende respons;
- at organiseringen faktisk driver denne responsen;
- hvordan forskjellige prober og translasjonsrespons kobles;
- målbare prosessforhold uten en ontologisk universalklokke.

Dette er ikke fire separate ting som skal føyes til. Det er fire kontroller av den samme foreslåtte dynamikken. Ingen løsning av GTRCM som helhet hevdes.

[Full kode](gtrcm_range_audit.py), [utdata](range_results.json).
