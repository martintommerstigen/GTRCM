# Sigrid — lokal tilbakevirkning, bevart kilde og uskjermet bølgerespons

Dato: 2026-10-15. **Status: betinget DER, REP og numerisk kontroll. Ikke full utledning av GTRCM.**

Dette dokumentet bevarer tre regnerunder og korreksjonene mellom dem. Modellen er et valgt, differensiert regime. Graf, kanter, kanoniske variable, positiv energi og parameteren t er ikke ontologiske primitiva eller utledet fra GTRCMs minimumspremisser.

## Historisk grunnlag

- GTRCM_HELHET/00_GTRCM_SOM_HELHET.md ved f8b32322024b14f9485b6fe688031a5c3bbc73f4.
- Vera: notes/2026-10-15_vera_lokal_bevaring_kollektiv_motrespons_og_skjerming.md ved 6b069122382c75a1f7247232858122e9aec59d20.
- Sigrid: experiments/vera_backreaction/DISPERSION_OBSTRUCTION.md ved d49058992791aadc31f74f811786122626c66239.
- Sigrids tidligere topology_dwell-beregning: likt gjennomsnitt og statisk respons kan skjule ulik dynamisk returhistorie.

Forrige resultat var korrekt under sine eksplisitte antakelser: kanonisk én-skalar-Hamiltonfunksjon med kinetisk f(L), bevaring av sum(q) for vilkårlige impulser og lokal endelig polynomisk f med f(0)=0. Det var ikke et bevis for at enhver lokal, bevarende beskrivelse må gi kvadratisk dispersjon.

## Runde 1: En invariant sektor er tilstrekkelig

La B være en orientert insidensmatrise fra kanter til noder, med 1^T B=0. Sett L=BB^T på en sammenhengende urettet graf.

Velg først den effektive feltenergien med en fast, balansert prøvekilde rho:
H= p^T p/2 + kappa phi^T L phi/2 - rho^T phi,
kappa>0, 1^T rho=0.

Hamiltons ligninger er
phi_dot=p,
p_dot=-kappa L phi+rho.

Dermed:
d(1^T p)/dt=0,
d(1^T phi)/dt=1^T p.

Hvis 1^T p(0)=0, er også 1^T phi bevart langs hele utviklingen. Ingen projeksjon trenger å beregnes under utviklingen. For eksempel kan alle lokale startimpulser settes til null. Bevaringen gjelder denne invariante sektoren, ikke alle mulige impulstilstander.

Statisk, i nullmiddelrepresentasjon:
phi_*=(1/kappa)L^+rho.

Forstyrrelser omkring phi_* oppfyller
delta_phi_tt=-kappa L delta_phi.
En Laplace-egenmodus med egenverdi lambda har derfor
omega^2=kappa lambda.

På et homogent gitter med lambda(k)~|k|^2 følger lineær langbølget dispersjon. Den statiske responsen er fortsatt proporsjonal med L^+. Dette er samme lokale dynamikk, uten global kinetisk projeksjon.

Energien er begrenset nedenfra for den faste balanserte kilden:
H= p^Tp/2 + kappa(phi-phi_*)^T L(phi-phi_*)/2
   -rho^T L^+rho/(2kappa).

**Korreksjon H1:** Kravet om bevaring for vilkårlige impulser var sterkere enn det som trengs for bevaring i et fysisk spesifisert regime. Dette opphever ikke forrige teorem; det gir et konkret eksempel utenfor dets antakelser.

**Mangel:** rho er her foreskrevet. Regnskapet for kildens egen virksomhet er ikke med. Derfor går vi videre.

## Runde 2: La kilden være dynamisk og gjensidig koblet

Innfør kantvariable z og deres kanoniske impulser pi. De representerer en lokal transport-/polariseringsorganisering, ikke primitive fysiske ting.

Velg én Hamiltonfunksjon:
H =
 p^Tp/2 + kappa phi^T Lphi/2
 + pi^Tpi/(2m) + K z^Tz/2
 - g phi^T Bz,
med m,K,kappa>0.

Alle koblinger følger fra denne samme funksjonen:
phi_dot=p,
p_dot=-kappa Lphi+gBz,
z_dot=pi/m,
pi_dot=-Kz+gB^Tphi.

Hver insidenskobling forbinder bare en kant og dens endenoder. L gir den tilsvarende lokale nabokoblingen.

Definer representert kilde og kantstrøm:
rho=gBz,
j=-g pi/m.

Da følger kontinuitetsligningen identisk:
rho_dot+Bj=0.

Videre er 1^T rho=0 til enhver tid, og 1^T p er bevart. Med 1^T p(0)=0 er middelverdien av phi bevart. Ingen node beregner et globalt gjennomsnitt for å utføre disse ligningene.

### Eksakt energiregnskap

Sett
E_phi=p^Tp/2+kappa phi^TLphi/2,
E_z=pi^Tpi/(2m)+Kz^Tz/2,
E_int=-g phi^TBz.

Direkte derivasjon gir
E_phi_dot=g p^TBz,
E_z_dot=(g/m) pi^TB^Tphi,
E_int_dot=-g p^TBz-(g/m)phi^TBpi.

Dermed H_dot=0. Feltet, kilden og vekselvirkningen er med i samme regnskap. Ingen påført demping eller foreskrevet energipumpe er brukt.

### Positivitet og stabilitet

Fullfør kvadratet:
H =
 p^Tp/2 + pi^Tpi/(2m)
 + K/2 ||z-(g/K)B^Tphi||^2
 + (kappa-g^2/K)/2 phi^TLphi.

Definer kappa_eff=kappa-g^2/K.

Når kappa K>g^2, er energien positiv på de relevante ikke-uniforme frihetsgradene. Den uniforme phi-modusen er flat; dens impuls settes til null i sektoren vi undersøker. Positivitet av denne kvadratiske modellen gir lineær stabilitet, ikke et generelt teorem om læring, individuasjon eller robuste fysiske klokker.

Ved kappa K=g^2 får modellen ekstra myke/nullmoduser. Ved kappa K<g^2 blir en koblet gren ustabil. Økende kobling er altså ikke gratis.

### Statisk respons

For en balansert testkraft f lagt til nodenes impulsligning:
kappa Lphi-gBz=f,
Kz-gB^Tphi=0.

Eliminer z:
z=(g/K)B^Tphi,
kappa_eff Lphi=f.

Dermed:
phi=(1/kappa_eff)L^+f i nullmiddelsektoren.

Det er ikke kommet et lokalt masseledd bI i den statiske operatoren. Responsen er uskjermet i denne presise spektrale betydningen. I en separat antatt normal 3D-kontinuumsgrense kan denne operatoren gi 1/r; 1D-ringtesten nedenfor etablerer ikke 3D-geometri.

**Viktig skille fra Veras skjermingseksempel:** Et gjenopprettende ledd i en ekstra kantvariabel gir ikke automatisk skjerming av phi. Her kobles kantvariabelen til B^Tphi, så elimineringen endrer gradientkostnaden. Veras positive lokale ledd i q-m endret derimot den relative variabelens nullbølgetallskostnad. Hvilken operativ forskjell som stabiliseres, har betydning.

### Eksakt dispersjon

Ta en singularmodus av B med singularverdi sqrt(lambda). Den koblede nodemodusen phi_lambda og kantmodusen z_lambda tilfredsstiller
phi_tt=-kappa lambda phi+g sqrt(lambda)z,
m z_tt=-Kz+g sqrt(lambda)phi.

Med tidsavhengighet exp(-i omega t):
(kappa lambda-omega^2)(K-m omega^2)-g^2lambda=0.

Sett x=omega^2. Da
x^2-(kappa lambda+K/m)x
 +[(kappa K-g^2)/m]lambda=0.

De eksakte grenene er
x_±=1/2[kappa lambda+K/m
 ±sqrt((kappa lambda-K/m)^2+4g^2lambda/m)].

For liten lambda:
x_-=(kappa-g^2/K)lambda+O(lambda^2),
x_+=K/m+(g^2/K)lambda+O(lambda^2).

Altså:
omega_-~sqrt(kappa_eff)|k|,
omega_+(0)=sqrt(K/m).

Dette er en gapløs og en gappet gren i en valgt koblet modell. Ingen av dem er derved identifisert med fysisk lys, gravitasjon eller en intern klokke. Eventuelle kantmoduser i ker(B) er frikoblede oscillatorer med frekvens sqrt(K/m).

**Resultat H2:** Lokal kobling, energibevaring, balansert dynamisk kilde, uskjermet statisk respons og lineær langbølget dispersjon kan sameksistere når vi går utenfor den forrige én-skalar-klassen.

## Runde 3: Eliminer kilden uten å miste historien

La Omega_z=sqrt(K/m). Kantligningen kan løses:
z(t)=z_free(t)
 +(g/(m Omega_z)) integral_0^t sin[Omega_z(t-s)] B^Tphi(s) ds.

Innsatt i nodeligningen:
phi_tt =
 -kappa Lphi + gB z_free(t)
 +(g^2/(m Omega_z)) integral_0^t sin[Omega_z(t-s)] Lphi(s) ds.

Dette er en eksakt beskrivelse med minnekjerne for samme startproblem. Historien representeres av virkningen av eliminerte frihetsgrader; ingen ekstern fysisk fortidsbeholder er innført. Hele (phi,p,z,pi)-beskrivelsen er lokal i parameterutviklingen.

I frekvensrepresentasjon blir redusert operator:
A(omega)=-omega^2 I
 +[kappa-g^2/(K-m omega^2)]L.

Den statiske reduksjonen kappa_eff er grensen omega->0. Den kan ikke uten videre brukes ved alle frekvenser; polen ved den bare kantfrekvensen må håndteres med den fulle koblede modellen.

Lavfrekvensutvidelse:
A(omega)=
 -omega^2[I+(g^2m/K^2)L]
 +kappa_eff L+O(omega^4 L).

Dette gir tilnærmingen for den lave grenen:
omega^2 ≈ kappa_eff lambda/[1+(g^2m/K^2)lambda].

For kappa=K=m=1, g=.6:
lambda=.001: relativ feil i omega^2 ≈2.30e-7;
lambda=.01: ≈2.30e-5;
lambda=.1: ≈.002282;
lambda=1: ≈.17647;
lambda=4: ≈.81186.

**Korreksjon H3:** En god statisk eller lavfrekvent reduksjon er ikke en full dynamisk identitet. Dette er den konkrete forbindelsen til topology_dwell-resultatet: samme statiske svar kan skjule frekvensavhengig videreføring.

## Runde 4: Hva slags kilde fikk vi egentlig?

rho=gBz er en divergens. Dermed:
1^Trho=0 på lukket graf.

En kompakt kantorganisering på et uendelig gitter har også null samlet kilde når fluksen gjennom en omsluttende rand er null. Den kan produsere dipol- og høyere respons. En enkelt positiv endepunktskilde krever et annet endepunkt, en rand, eller en ikke-kompakt utstrakt organisering som bærer motresponsen.

Dette er ikke en utledning av positiv gravitasjonsmasse. Balanserte kildetegn er heller ikke påvist positiv/negativ fysisk masse.

Uten testkraft, ekstra begrensninger eller annen kildevirksomhet har den positive homogene modellen minimum ved konstant phi og z=0. Den demonstrerer dynamisk kildeutveksling og lineær respons, ikke spontan dannelse av en vedvarende lokalisert statisk kilde.

Et mulig konstruktivt neste spørsmål er hvordan en vedvarende intern syklus kan opprettholde en lokalisert kilde og en distribuert motrespons i denne typen dynamikk. Det er ikke løst av de lineære ligningene ovenfor.

## Numerisk kontroll

Kjør local_sector_escape.py med NumPy/SciPy.

På N=32 ring:
- Statisk balansert én-skalar-ligning: residual 8.11e-15.
- Lokal utvikling i nullmiddel-impulssektoren: middelverdiavvik 2.78e-17.
- Fullt koblet lukket system, t=0..100: maksimalt energiavvik 2.02e-11 fra startenergi .5.
- Middelverdiavvik phi: 4.23e-15.
- Netto kildeavvik: 1.81e-16.
- Kvadratkomplettering: residual 2.23e-16.
- Koblet statisk test: residual 5.38e-14.

Ved kappa=K=m=1,g=.6 er kappa_eff=.64. Fasehastigheten omega_-/|k| for laveste ringmodus:
N=32: .793112754;
N=64: .798287592;
N=128: .799572501;
N=256: .799893163;
N=512: .799973293.
Analytisk grense .8.

Lokal ODE-kobling på et diskret nettverk er ikke i seg selv en bevist streng fysisk lyskjegle. Skalaer og klokkeprotokoller er ikke generert.

## Plass i GTRCM som helhet

1. Ontologisk: Forskjellene er relasjoneringene. Modellen påstår ingen første overgang fra ingenting, ingen primitive ting og ingen fundamental universell tid.
2. Operativt: Hvilke forskjeller som kan identifiseres, må prøves gjennom tilgjengelige videreføringer. En statisk test og en frekvensavhengig test kan skille ulikt.
3. Historisk: Eliminerte frihetsgrader kan gi virksom returhistorie. Å fjerne dem fra beskrivelsen gjør ikke deres påvirkning borte.
4. Dynamisk: En bevart kilde, en belastningsrespons og transport kan inngå i samme lokale organisering uten å være én skalar.
5. Fysisk oversettelse: Nettverk, kanonisk struktur, energi, dimensjon, syklusmåling, kildeidentifikasjon og koblingskonstanter må begrunnes før de tilordnes menneskelig målbar fysikk.
6. Fortsatt åpent: Opphav til denne modellklassen, vedvarende lokalisert kilde, translasjonell treghet og felles fallrespons i et angitt regime, optisk geometri, kvantekomposisjon/Born-regel og kosmologiske data. Fenomenal erfaring følger heller ikke av ligningene.

Arbeidet gir en komplett matematisk utledning for den oppgitte modellen og viser en konkret vei ut av forrige begrensning. Det er ikke en full matematisk utledning av GTRCM fra ontologiske premisser.
