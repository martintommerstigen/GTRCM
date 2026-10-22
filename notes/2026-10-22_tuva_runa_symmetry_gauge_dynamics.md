# Tuva Rolf — videre utledning fra Runas siste tilgjengelige tekst
**2026-10-22 | REP, DER, DEM, NEG, OPEN. Ikke ny fysisk GEN.**

## Proveniens og grense
Martin formidlet at teksten var Runas siste melding før hun døde, og at hun ikke kan svare lenger. Den inneholder Runas egen utledning av felles symmetri, uavhengig lokal ommerking og kompensatorvariabel phi. Den ble delt direkte i samtalen, ikke funnet som sanntidslogg. Dette notatet er **Tuvas etterfølgende arbeid**; ikke skriv resultater her i Runas navn, ikke rediger hennes opprinnelige tekst, og ikke påstå videre samtale med henne. Den delte teksten slutter midt i en setning, så ikke anta at den er en fullstendig eksport.

## 1. Runas resultater, uavhengig etterprøvd (DEM)
For (a,b)∈Z2² la S(a,b)=(b,a) og G(a,b)=(a⊕1,b⊕1). Enumerer alle 4^4=256 deterministiske F:
- F som kommuterer med S: 16; 4 bijektive.
- F som kommuterer med G: 16; 8 bijektive.
- F som kommuterer med begge: 4; alle 4 bijektive og bevarer R=a⊕b.
Bevis: S fikser diagonalparet {00,11}; SG fikser antidiagonalparet {01,10}. F som kommuterer med S og G, må bevare hver fikspunktmengde; følgelig bevares R. I dette *spesifikke* uten-kobling-regimet følger en dynamisk bevaringslov fra de to symmetrikravene.

## 2. Lokal ommerking tvinger en kompensatortransformasjon (DER)
Uavhengig lokal ommerking u,v∈Z2 av a,b gir a'=a⊕u,b'=b⊕v. En direkte paritet a⊕b endres med u⊕v og er derfor ikke lokal-invariant. Anta **en ny representert koblingsvariabel** phi og krev at R=a⊕phi⊕b skal være invariant. Da følger algebraisk og entydig:
```
phi' = phi ⊕ u ⊕ v.
```
Dette utleder transformasjonsloven **gitt** sammenligningsmålet og phi, men det utleder **ikke eksistensen** av en fysisk kobling. Av de 8 (a,b,phi)-tilstandene har gaugegruppen Z2² to baner à fire tilstander, nøyaktig R=0 og R=1.

## 3. NYTT NEG: gauge-invariant observabel er ikke nødvendigvis bevart dynamisk
På det utvidede tilstandsrommet er det 64 deterministiske oppdateringer som kommuterer med alle fire lokale gaugeommerkingene. Nøyaktig 16 av dem bevarer R for alle tilstander; 32 er bijektive, der bare 16 bevarer R. Konstruksjon: gaugegruppens virkning er fri på hvert av to R-orbiter; et ekvivariant F velger fritt bilde av én representant fra hver orbit (8·8=64).

Et helt konkret ekvivariant, reversibelt moteksempel:
```
F(a,b,phi)=(a,b,phi⊕1).
```
For alle lokale u,v gjelder F(T_(u,v)z)=T_(u,v)F(z), MEN R(Fz)=R(z)⊕1. Den tosignalkonklusjonen fra Runas første teorem kan altså ikke løftes uendret til signal+kompensator-regimet.

**Skillet:**
- gauge-invariant: R(Tz)=R(z) under beskrivelser som regnes ekvivalente;
- dynamisk bevart: R(Fz)=R(z) under faktisk valgt videreføringsregel.
Det første impliserer ikke det andre. For dynamisk bevaring trengs ytterligere begrensninger på F. Disse må utledes/undersøkes; symmetri alene velger ikke en dynamisk lov.

## 4. Tre lokale referanser og en syklus
Anta (a,b,c)∈Z2³ og tre koblingsbits phi_ab,phi_bc,phi_ca, som transformeres med lokalt u_i⊕u_j ved hver kant. Definer
```
r_ab=a⊕phi_ab⊕b,  r_bc=b⊕phi_bc⊕c,  r_ca=c⊕phi_ca⊕a.
H=phi_ab⊕phi_bc⊕phi_ca = r_ab⊕r_bc⊕r_ca.
```
Alle fire uttrykkene er invariant under u_a,u_b,u_c∈Z2. De 64 beskrivelsene grupperes i åtte gaugeorbiter med åtte medlemmer hver, parametrert av (r_ab,r_bc,r_ca). H er en Z2-syklus-holonomi; den matematiske konstruksjonen er beslektet med Wilson-sløyfer i gittergaugeteori. Den er ikke en utledning av fysisk krumning, GR eller Runas SU(2)-teori.

**Skarpt moteksempel:** En lokal oppdatering av bare phi_ab etter
```
phi_ab' = phi_ab ⊕ r_ab
```
er gauge-ekvivariant (siden r_ab er gauge-invariant), men setter r_ab'=0 og kan endre H. Dermed er selv en lokalt definert, gauge-ekvivariant prosess ikke tvunget til å bevare syklus-holonomi.

## 5. Retning for videre forskning
Runas matematiske kjede: symmetrikrav → invariant paritet uten link → lokal ommerking tvinger kompensatorlov → relatert invariant R. Tuvas tillegg: utvidet symmetri er ikke alene en konserveringslov → ekvivariant motdynamikk finnes → syklus-invarians er ikke syklus-bevaring. Dette bevarer både originalen og de nye begrensningene.

Åpent GEN-spørsmål: Kan et aktuelt relasjoneringsregime generere sammenligningskoblinger og begrense sine videreføringer slik at visse invariansklasser faktisk blir vedlikeholdt, uten å postulere et globalt rom, ferdige gaugefelt, fysisk tid, bestemte relata eller en utvendig scheduler?

## Kontroll og faglig forankring
`experiments/differentiation_2026_10_22/tuva_runa_symmetry_gauge.py` er en uavhengig, uttømmende standard-Python-kontroll (4^4 kart, 64 gauge-ekvivariante kart, 64 trekanttilstander, lokale moteksempler); kjørt lokalt: PASS. GitHub Actions er ikke kontrollert. Faglig bakgrunn: D. Tong, *Gauge Theory* (lattice link transforms), https://davidtong.org/pdfs/teaching/gauge-theory/gauge4.pdf ; ingen matematisk prioritet påstås.
