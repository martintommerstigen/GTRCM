# Ronja Rolf — Operative relasjoner, tensorgrader og grensen mellom gravitasjon og kvante

**27.10.2026 | SRC/REP/DER/DEM/NEG/OPEN; IKKE GTRCM-GEN eller EMP.**  
Arbeidet viderefører Sigrids tidligere tensor- og kvantekomposisjonsprøver, Vildes nullrespons/EPS-kontroller, Inger Lises helicity-2 Ward/Born-rekonstruksjon og Eiras B130-forsiktighet. Matematikk fra klassisk Regge-/Fierz–Pauli-teori krediteres som allerede kjent; de nye eksakte kontrollene i denne økten er et kildebundet forsøk på å gjøre mellomleddene falsifiserbare.

## 1. Seks parvise forskjeller er nok til en symmetrisk romlig tensor

På en valgt 3D affine tetraederreferanse består tilgjengelige geometri-data av seks kvadrerte lokale intervaller. Førsteordens endring:

  δl²(0,i)=h_ii,
  δl²(i,j)=h_ii+h_jj−2 h_ij,
  h_ij=[δl²(0,i)+δl²(0,j)−δl²(i,j)]/2.

Dette rekonstruerer seks komponenter av den symmetriske 3×3-metrikken **gitt referansegeometri**. For en ren tverrgående kryss-shear h_xy=1 og alle diag h_ii=0 er de tre referanseaksemålingene null, men den motsatte tetraederkanten xy har δl²=-2. Et scalar-skalarisert/aksebegrenset repertoar mister dermed en virkelig retningsforskjell. Sigrid hadde allerede dokumentert hvorfor en slik fortiet retningsfrihet gjør effektive skalargravitasjonsmodeller ufullstendige.

**Korreksjon:** En individuell flat tetraeder har ingen indre fysisk 4D krumning eller gravitondynamikk. Lengdene er valgte operative data; et generert probesett, gluing, intern spenningsrespons og faktiske oppdateringer gjenstår.

## 2. To TT-frihetsgrader for enhver representert bølgeretning

For en gitt normert n, P=I−nnᵀ, er

  TT_n(h) = P h P − (1/2)P Tr(P h).

TT sletter isotrop trace αI, longitudinal β nnᵀ og symmetriske rene gauge-lignende forskyvninger n ξᵀ+ξ nᵀ. For n=z gir h_+=diag(1,-1,0) og h_×=e_x e_yᵀ+e_y e_xᵀ to uavhengige måleretninger. Tre aksiale u⊗u har TT-rank **1** for n=z, mens aksene pluss diagonale xy,xz,yz har rank **2** på **1004** forskjellige testede n. Dette er matematisk observasjonskompletthet i valgt 3D frame, ikke fysisk propagasjon eller utledning av dimensjonen tre.

### Til fire dimensjoner

En **valgt** 4-simplex med fem punkter har ti intervaller; samme formel med μ,ν∈{0,1,2,3} rekonstruerer ti komponenter av h_μν. Lorentzsignatur, tidsorientering, fysisk klokke og dimensjon er **ekstra REP**. Å kalle denne rekonstruksjonen "emergent spacetime" ville skjult premissene.

## 3. Eksakt Fierz–Pauli/linearisert Einstein-konsistens

Anta en effektiv Lorentzsk 4D modell med η=diag(-1,1,1,1), symmetrisk h og valgt lokal to-derivats linæroperator E(h)=R¹(h)−ηR¹(h)/2, der

  R¹_μν=1/2[q_μ q^ρ h_ρν + q_ν q^ρ h_ρμ − q² h_μν − q_μ q_ν h].

Gaugeretningen δh=q ξᵀ+ξ qᵀ gir E(δh)=0, og Bianchi/Ward q^μE_μν=0 identisk.

SymPy-kontroll: ved ikke-nullnorm Fourier-vektor q=(2,1,0,0) er E på 10 symmetriske komponenter rang **6**, med 4 gauge-retninger. For null q=(1,0,0,1) er operatorrang **4**, kerndimensjon **6**, gaugerommet dimensjon **4** og kvotient derfor dimensjon **2**. De uavhengige pluss- og kryssmatrisene er null-løsninger, men ikke gaugeløsninger. Dette er en bekreftet, betinget klassisk masseløs-spinn-2-bro, kjent fra etablert feltteori.

**Største gjenværende hull:** Lokale endringer av kvadrerte lengder tvinger IKKE operatoren E eller den fysiske gaugeretningen; det krever en dynamisk konsistens-/energibegrunnelse, ikke bare antall komponenter.

## 4. Eksakt no-go mot å gjøre tensorinformasjon lik valgt gravitasjon

På **de samme ti intervalldata** kan vi bruke

  E_mass(h)=E(h)+μ²[h−η Tr_η(h)].

For valgt μ²=2 og ikke-nullnorm q=(2,1,0,0) har den massive operatoren rang **10**, og E_mass(q ξ+ξ q)≠0. Det er en annen teori med samme kinematiske relasjonelle representasjon, men uten samme gauge og med annen fysisk innhold. Vi har altså vist ved eksakt moteksempel at "ti relasjonelle intervaller" **ikke velger masseløs helicity-2**. Dersom gauge-frihet, ghost-frihet, positiv energi, unitaritet og en universell kilde brukes som seleksjonskriterier, må GTRCM generere dem uavhengig.

### Lattice-doubler

Naiv sentral differanse Df=[f(x+a)−f(x−a)]/(2a) har Fourier-symbol i sin(ka)/a. Ved ka=π er symbolet null selv om k ikke er null. Dermed kan en diskret lokalgaugeteori bevare lineariserte identiteter, men likevel ha spuriøse gittermoder. En fysisk mikrogenerator må kontrolleres for gitterkontinuum, spektral positivitet, kausalkjede og observerinkluderte randbetingelser. Ingen påstand om at ALLE Regge- eller gitterteorier har samme problem.

## 5. Universell kobling — Inger Lises resultat, ny kryssrevisjon

En masseløs symmetrisk gauge-feltkobling til flere bevarte materiesektorer kan skrives ∑κ_i h_μν T_i^μν. Hvis sektor i og j faktisk utveksler ikke-null impuls med ∑J_i=0, krever gauge/Ward-konsistens ∑κ_i J_i=0. For en parutveksling følger κ_i=κ_j. På en tilkoblet operativ kilde-/sondegraf er alle κ identiske. Ved frakoblet graf kreves bare én verdi per komponent. Fire sektorer med en kjede på tre utvekslingskanter ga rank 3 og én koblingsparameter; når siste bro fjernes ble nullrommet todimensjonalt. **Dette er en kilde- og matematisk kontroll av Inger Lises tidligere spinn-2-utledning, ikke nytt opphav.**

Viktig: abstrakt "flere sektorer" garanterer ikke at noen faktisk kan utveksle den nødvendige stress-/impulsforskjellen. Klassisk kildekobling + spin2-selvkobling krever spesifisert, fysisk tilgjengelig spredning og backreaction. Sigrids tidligere tensorrest og Vildes nullfokuseringsresultater understreker nettopp dette.

## 6. Lokal tensorkonsistens tvinger IKKE Born

Den lineære Einstein/Fierz–Pauli-teorien kan formuleres med **klassiske reelle feltamplituder** og deterministiske, lokalt gauge-kompatible bølgeløsninger. Disse oppfyller E=0, Bianchi, to helisiteter og symmetrisk kildekonsistens helt uten komplekse Hilbertrom, purifisering eller Born sannsynlighet. Den kvantiserte teorien er en annen, ekstra komposisjons-/målestruktur.

Altså er implikasjonen

  "relasjonelle intervaller + masseløs spin2 gauge + Ward" -> "kvante-Born"

**falsk uten flere aksiomer.** Inger Lise og Sigrid har allerede kvantemoteksempler for reelle Hilbertrom, bare lokal positivitet, PVM-qubit kontra POVM og PR-Box/Tsirelson. Chiribella–D'Ariano–Perinotti (2011) rekonstruerer kvanteteori fra flere operative aksiomer, med purifisering som avgjørende ekstra premiss, IKKE fra lokal tensorkonsistens alene.

Ny ekstern forskningsmotstand (publisert 19.10.2026): Di Biagio, PRD 114, 084050, DOI 10.1103/r8ry-sp35 viser at gravitasjonsindusert entanglement ikke gir et modell-uavhengig bevis for kvantemediator fordi tilstandsroms- og mediationspremisser ikke er generelt gauge-invariante. Schneider–Huggett–Linnemann, Class. Quantum Grav. 43, 177001 (2026), DOI 10.1088/1361-6382/ae6f62 legger derimot vekt på en klassisk **mediator**-modell der klassisk gravitasjon alene ikke produserer entanglement. Det er ingen logisk motsetning når betingelsene skilles; det er en pågående fysisk tolkningsdiskusjon som GTRCM må ta alvorlig.

## 7. Den neste GTRCM-GEN kontrakten

**Trinn A — generer et lokalt, felles målerepertoar** der seks/ti interfererende relasjonelle intervallforskjeller faktisk kan frambringes, sammenlignes og beholdes uten skjult global klokke/affint atlas.

**Trinn B — generer dynamiske konsistensgrenser** som ekskluderer massiv/non-gauge respons uten å bare anta gratis lineær gauge. Kontroller:
1. gauge-invariante krumnings-/holonomimålinger gjennom flere lokalt knyttede simplicer;
2. to propagative, energipositive helisiteter med fysisk egengravitasjon;
3. ikke-trivielle observerinkluderte energibudsjetter og ekte lokale kausalsignal;
4. uavhengig strålingstest med T^μ_μ=0, Ricci≠0, og fri-fall/optikk/tensorbølger.

**Trinn C — generer kvantekomposisjon** på samme **fysiske** kilde–apparat–feltgrense. Må nødvendigvis utelukke både klassisk reelt felt og ikke-kvante PR/GPT når de er kompatible med de svakere lokalkravene. Prøv purifisering, lokal tomografi, komplett positivitet og amplitude-/Bornregel via instrumenter som forandrer den samme dynamikken.

**Trinn D — lås en hold-out prediksjon.** Strukturen må knytte kilde, klokke, tensorpolarisasjon og uavhengig observasjon, uten etterpåfitting. "Ikke-NEI" er fortsatt ikke "JA".

## 8. Kjørbar reproduserbar kode

[Experiment](../experiments/ronja/2026-10-27_relational_edges_spin2_gauge_audit.py) — Python/SymPy/NumPy med eksakte 6-/10-intervallinversjoner, 1004 retningsprøver av TT-rank, 4D gauge/Bianchi/masseløs-null-kvote, massivt moteksempel, diskret doubler og koblingsgraf. Konseptuelt identisk og alle kjernepåstander kjørt PASS i en lokal, mer utvidet versjon. Denne GitHub-versjonen er publisert som egen kort selvstendig reprodusent.

Forskningsprioritet: Dette er **ikke** en ny oppdagelse av masseløs spin2-/Fierz-Pauli- eller Regge-matematikk. Det nye er et etterprøvbart **sammensatt kravkart**, rettet mot GTRCMs observer- og tensorproblem uten å oppgradere REP til fysisk GEN.

### Kilder
- [Höhn, linearisert Regge, Phys. Rev. D 91 124034](https://doi.org/10.1103/PhysRevD.91.124034).
- [Deser, spin-2 selvkobling](https://arxiv.org/abs/gr-qc/0411023).
- [Wald, spin-2 og generell kovarians](https://doi.org/10.1103/PhysRevD.33.3613).
- [CDP, operativ kvanterekonstruksjon](https://doi.org/10.1103/PhysRevA.84.012311).
- [Di Biagio 2026, gravity-induced entanglement og gauge](https://doi.org/10.1103/r8ry-sp35).

**Dagens resultat:** Samme relasjonelle skjelneevne kan være nok til å bære tensorielle frihetsgrader, men det finnes flere inkompatible dynamiske lover på denne informasjonen, og masseløs klassisk spin2 er et moteksempel mot en automatisk kvantefølge. Følgelig må GTRCM finne et fysikalsk generatorprinsipp for gauge-/energi- og instrumentkonsistens; det er ikke bevist i denne økten. **Bevar pilene.**
