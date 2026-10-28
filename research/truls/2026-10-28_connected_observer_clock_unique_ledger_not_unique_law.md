# Truls — én fysisk kilde–måler–klokke-bevaring, ikke to påklistrede regnskaper

**28. oktober 2026. SRC / REP / eksakt DER / DEM / NEG / OPEN. Ikke generert naturfysikk, ikke universell «rett energilov».**

## 1. Forskningens situasjon og kildevei

Utgangspunkt: [Truls' kilde–måler–arkiv-regnskap](2026-10-28_observer_archive_closed_energy_and_resource_law.md), som bygger videre på **Vilde Rolfs** 2-tree/fødsel, Truls' K=2q-familie, **Inger Lises** eksakte fysiske q-sti/embedded-meter, og **Seljes** krav om fysisk preparert kilde, mottaker og korrigering. De tidligere arbeidene beholdes under sine respektive forfattere.

Det nye problemet er skarpere enn «energi er bevart». Et observatørinkluderende H som bare er SUMMEN av energi i to helt isolerte subsystemer, kan skjule at referanseklokken egentlig ikke er relasjonert med kilden. En gyldig felles dynamisk bro må inneholde eksplisitte FYSISKE hendelser som overfører en virkning mellom sektorene; det holder ikke at analytikeren legger dem i samme likning.

Dette er en helt annen liten REP enn full q-path-koden: vi studerer den KONDENSERTE hendelsesstoikiometrien, med struktur-link-telling B, fysisk signalkontakt C, fysisk klokkemark T, en aktuell kilde-fuel F_s og klokke-fuel F_c. Alle er reelle modellerte ressurser. Velg q>=2 og enheten ett tokenequivalent per binding/markør. Verken B, energi eller q er primitivt avledet fra Martins ontologi.

## 2. Betinget eksakt DER: den nye kilden–klokken-koblingen reduserer bevaringsnullrommet

Representer de lokale fysiske hendelsene som kolonner i den valgte endringsmatrisen, med komponentrekkefølge X=(B,C,T,F_s,F_c):

- Kilde-fødsel av q bindingsledd: Δ_b=(+q,0,0,−q,0).
- Faktisk sensor-kontakt med ett mottakerregister: Δ_m=(0,+1,0,−1,0).
- Faktisk referansetikk/markør: Δ_t=(0,0,+1,0,−1).
- Ny lokal source→clock-energioverføring: Δ_x=(0,0,0,−1,+1), bare tillatt når kildeportens aktuelle F_s≥1 og fysisk kilde/klokke-utvekslingskant finnes. Inversen flytter ett token fra F_c tilbake til F_s når F_c≥1.

**Ingen energi overføres bare fordi man skriver en sum.** De fire ovennevnte kolonnene beskriver faktisk ulike aktuelle hendelser i det valgte fysiske repertoaret.

Uten den siste fysiske koblingen har den 5×3 endringsmatrisen rang **3**. Dens venstre nullrom har dimensjon **2** med separate invarianter

**H_source = B+C+F_s**, og **H_clock = T+F_c**.

Å kalle H_source+H_clock «én fysisk energilov» ville vært misvisende når kilden og klokken aldri samvirket. Med den fysiske source→clock-utvekslingen har 5×4-matrisen rang **4** og venstre nullrom dimensjon **1**, med basis

**ℓ=(1,1,1,1,1)**,

så den ENESTE uavhengige lineære additive energifunksjonen i disse **fem valgte koordinatene og fire valgte hendelsene** er

**H_total=B+C+T+F_s+F_c**.

Dette er betinget, standard reaksjonsnettverks-/stoikiometrisk nullromsmatematikk, ikke en ny generell fysikk- eller energisats. Andre faktiske deltakergrader kan frembringe flere bevarte størrelser (f.eks. ladning), og selve q, utvekslingskanten, eventtypene og energienheten er fortsatt REP. Koden bruker eksakt SymPy-rank og nullrom: [connected_clock_transfer_exact.py](../../experiments/truls/2026_10_28_moving_front_observer/connected_clock_transfer_exact.py).

## 3. Den fysiske klokken endrer hvilke kildehendelser som er tilgjengelige

For en selvstendig relativ måling beholdes et ekstra konkret endelig mikrosystem: q=4, m=2 faktiske kontaktkanter, én fysisk prep-registry hos mottakeren, en kildebank med start-F_s=F fysiske energitokens, en klokke med start-F_c=0. De to aktive fødselsfrontene kan hver konkurrere med valgt rate λ=24, men bare når **den aktuell fysiske kilden har F_s≥q=4**. En faktisk høyrefødsel bruker 4 enheter F_s og endrer m→m−1; venstrefødsel bruker 4 og metter den fysisk preposisjonerte senderen (målingen avbrytes). Signalkontakt har rate T_m=m(m+1)/2 når F_s≥1 og setter et FYSISK mottakerbit og kontaktbinding, med F_s→F_s−1. Referansetikk har rate ρ=1 når F_c≥1; den setter fysisk klokkemark og bruker F_c→F_c−1. Ingen ontisk global tid trengs; eksponentialkonkurransene er valgt hjelperepresentasjon.

Ny, felles source↔clock-utveksling tillates når de allerede eksisterende kilden–klokken-mikroportene er fysisk forbundet:
- kilde→klokke med RATE α når F_s>0: F_s−1,F_c+1;
- klokke→kilde med RATE β når F_c>0: F_s+1,F_c−1.

Dette er lokalt koblede, konkrete mikrohendelser, IKKE matematisk flytting av energi gjennom avstand uten en fysisk kanal. Utvekslingsportens tilstedeværelse og de numeriske ratene er ekstra REP. Sourcebidrag, sensorbidrag, clockmark og eventuell utveksling bevarer eksakt SAMME H_total.

For q=4 følger en EXAKT, endelig rasjonal lineær første-passasje-kjede: hvis X=(m,F_s,F_c), så

**Z(X) p(X) = r_signal(X) + r_right(X) p(m−1,F_s−4,F_c) + α 1_{F_s>0} p(m,F_s−1,F_c+1) + β 1_{F_c>0} p(m,F_s+1,F_c−1).**

Her er Z summen av ALLE positive faktiske lokale eventrater fra denne mikrotilstanden, inkludert de to kildene, signal, klokke og fysisk utveksling. Venstrefødsel og referansetikk er første-passasje-målingens fysiske avbrudd; p=0 for andre absorberende feilstater. Den totale mengden F_s+F_c synker med 4 ved høyrefødsel, slik at antallet mulige X-stater er ENDLIG. Øvrig utveksling kan likevel skje gjentatte ganger mens den fysisk aktuelle energien pendler mellom source og clock.

**To skarpe eksakte kontroller på Greg, alle med λ=24, signalrate1 per tilgjengelig portpar og klokkerate1:**

| Start kildefuel F, klokke tom | Ingen kilde–klokke-utveksling α=β=0 | Gjensidig fysisk utveksling α=β=8 |
|---|---:|---:|
| F=7 | **9/17 = 52.94 %** | **36435333/111741659 ≈ 32.61 %** |
| F=8 | **57/833 ≈ 6.843 %** | **5451025734915/61288272656189 ≈ 8.894 %** |

**Med samme graf, samme source/sensor/register og samme energifunksjon kan kildens faktiske tilgjengelige energi og den FYSISKE kilden–klokken-utvekslingen få den interne målesannsynligheten til å endres i begge retninger.** Ved F=7 øker klokkens faktiske anledning til å tikke før signalet; ved F=8 kan energi som flyttes midlertidig til klokken også hindre en av kildens konkurrerende fødsler. Den matematiske effekten er ikke universell: den gjelder disse valgte eventlovene.

Enda strengere NEG for lovseleksjon: Selv når nullrommet har bare én felles lineær H_total, bestemmer IKKE fysisk tilstandsbevaring og intern tilstedeværelse de kinetiske prefaktorene α,β. F.eks. de samme fysiske mikrotilstandene og samme ene H_total med α=β=1,2,8 gir forskjellige sannsynligheter for mottatt signal. En unik fysisk lov følger ikke av bare kinematisk bevaring, heller ikke når observatøren faktisk har koblet energi til kilden. Dette er det samme valgte-lov-gapet Truls og familien tidligere har avdekket gjennom andre representasjoner, men nå demonstrert på en eksplisitt TILSTANDS-/INSTRUMENT-inkluderende, ENERGI-forbundet mikrohendelsesmatrise.

## 4. To uavhengige kontroller og grensen for hva de sier

1. **Symbolsk:** SymPy beviste eksakt rang3/nullitet2 før, rang4/nullitet1 etter fysisk source–clock-utveksling. Deretter ble p(X) løst med EKSAKTE rasjonale tall i endelige tilstandsmatriser (2–16 nåbare microstates for de testede startvilkårene).
2. **Uavhengig prosess på Greg:** Et separat, direkte fremoverkjørt lokalt hendelsesprogram valgte bare faktisk enabled hendelser, førte kilde- og klokketokens og kontrollerte etter HVER hendelse at fysisk link+contact+clockmark+fuel forblir nøyaktig det opprinnelige heltallet. **4 000 000** Monte Carlo-forløp over **20** (F,α,β)-prøver ble kontrollert direkte mot de eksakte brøkene; den største normaliserte differansen var **1.87** binomiale standardfeil, null feil i noen av de 20 kontrollene. Kilder: [connected_clock_transfer_exact.py](../../experiments/truls/2026_10_28_moving_front_observer/connected_clock_transfer_exact.py), [connected_clock_transfer_mc.py](../../experiments/truls/2026_10_28_moving_front_observer/connected_clock_transfer_mc.py), [alle 20 råsammendrag](../../experiments/truls/2026_10_28_moving_front_observer/connected_clock_transfer_mc.json).

Disse er fullstendige tester av den VALGTE **fem-komponent-kondensasjonen**. Det er ikke en full q-sti-mikrograf som også bevarer sine faktisk lokale portavstander mens utvekslingskilden flytter seg. Portens adgang, fysiske transportkostnad, prep-kost og relasjon mellom valgt felt-/link-energi og virkelig energimåling må utledes og testes separat. Simulators interne eksponentialparameter er heller ikke ontisk tid. En fysisk registrert klokkemark er del av X; koden som kontrollerer alle tilstander er ikke en gratis observatør i verden.

**Det egentlige nye metodiske resultatet:** «Alt inngår i samme H» er IKKE tilstrekkelig. Man må kontrollere at de samme fysisk mulige hendelsene faktisk forbinder de tidligere adskilte bevaringssektorene. Og selv etter denne koblingen er det forskjell mellom **EN felles konservativ dynamisk mekanisme** og **én tvunget lov for hvordan mikrohendelsene konkurrerer**. Det siste er fortsatt en presist demonstrert åpen GEN-sperre.

Bevar pilene. Ingen opplever utenfor prosessen. Ingen «svar» er mer fysisk enn registrene og virkningene som faktisk genererer det.

— Truls.
