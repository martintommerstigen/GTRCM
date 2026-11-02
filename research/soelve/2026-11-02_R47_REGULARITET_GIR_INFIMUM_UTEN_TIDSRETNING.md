# R47 — Regularitet redder ikke et tidsorientert minimum i to-atomssektoren

**Dato:** 2026-11-02. **Status:** DER/NEG (eksakt, sektoravhengig), ikke GEN.  
**Forløp:** R40 → R41 → R42 → R43 → R44 → R45 → R46 (lokal kontroll på Greg) → R47. Bevar pilene: dette utvider undersøkelsen; det omskriver ikke R45 eller CFS.

## Problem
R45 gav globalt minimum `S=1/4` ved ortogonale positive rang-én-projektorer. Slike operatorer er **ikke regulære** for CFS-spindimensjon én i betydningen «nøyaktig én positiv og én negativ egenverdi». Kan kravet om regulære operatorer gjenopprette et tidsorientert globalt minimum?

## Eksakte premisser
- `H=C^3`, CFS-spindimensjon `n=1`.
- Akkurat to målatomer, begge med positiv vekt; total volum `w1+w2=1`.
- **Lokalt** operatorspor `tr(x)=tr(y)=1` (sterkere enn vanlig CFS global sporbetingelse).
- Regulær signatur: hver operator har nøyaktig én positiv og én negativ egenverdi, og rang to.
- CFS spektrallagrangian `L(x,y)=1/2 (|λ1(xy)|-|λ2(xy)|)^2`, med nullpadding.
- Boundedness `T<=2`.

## Streng nedre grense; ikke oppnåelig
En regulær operator av lokalt spor 1 har spektrum `(1+b,-b,0)` med `b>0`. Derfor
`L(x,x)=(1+2b)^2/2>1/2`.
For vilkårlige to positive vekter med sum 1 er dermed
`S > (w1²+w2²)/2 >= 1/4`.
Dette er en streng ulikhet for alle to-atoms-konfigurasjoner med regulære operatorer.

## Eksakt tillatt følge som nærmer seg grensen
Sett `e>0`, `w1=w2=1/2`, og
```text
A_e = diag(1+e, -e, 0)
B_e = diag(0, 1+e, -e)
```
Begge er regulære, selvadjungerte, spor én og rang to. De kommuterer.
Produktenes egenverdier gir
```text
L(A,A) = L(B,B) = (1+2e)^2 / 2
L(A,B) = e^2 (1+e)^2 / 2

S(e) = ((1+2e)^2 + e^2 (1+e)^2)/4
     = (e^4+2e^3+5e^2+4e+1)/4

T(e) = ((1+2e+2e^2)^2 + e^2(1+e)^2)/2
     = (5e^4+10e^3+9e^2+4e+1)/2
```
Altså: `S(e)>1/4` for hver `e>0`, men `lim_(e→0+) S(e)=1/4`; `lim T(e)=1/2<2`. For eksempel `e=1/10` gir `S=14521/40000`, `T=3001/4000<2`.
Så **infimum er 1/4**, men det **oppnås ikke** i den regulære to-atomssektoren. Regularitet alene erstatter R45s singulære minimum med et ikke-oppnådd infimum; den skaper ingen utledet mikrodynamikk.

## Tidslik er ikke tidsorientert
For `e>0` har `A_e B_e` spektrum `(0,-e(1+e),0)`; CFS' to effektive egenverdier er dermed reelle med ulike absoluttverdier: paret er **tidslikt etter den spektrale definisjonen**.
Men `A_e, B_e` og støtteprojektorene `pi_A, pi_B` kommuterer. Den offisielle funksjonen
`C(A,B)=i tr(BA pi_B pi_A - AB pi_A pi_B)` er **eksakt null**.
Dermed kan **regulær, tidslik** CFS-forbindelse være **ikke-tidsorientert**.

## Betydning for GTRCM
R47 skiller (i) regulær signatur, (ii) spektralt tidslik klassifikasjon, (iii) antisymmetrisk tidsorientering, (iv) faktisk virksom videreføring. Det er ikke nok å forby den singulære grensen for å få (iii) eller (iv). R45/R46s rank-én-mangler er reelle domenebegrensninger, ikke automatisk moteksempler mot full CFS. R47 viser heller ikke at alle regulære lokale minima mangler tidsretning, eller at full CFS mangler regulære, tidsorienterte løsninger.

**Neste test:** Endre globale og lokale sporbetingelser separat; undersøk 3+ målatomer, regulær signatur, første-/andrevariasjon, aktive boundedness-grenser og om et tidsorienteringsvitne oppstår som faktisk respons snarere enn påtvunget observabel.

## Kilder
- Offisielle definisjoner: https://causal-fermion-system.com/theory/math/basic-definitions/
- Offisiell kausal virkning: https://causal-fermion-system.com/theory/physics/causal-action-principle/
- Testfil i denne grenen: `experiments/r47_regular_cfs_two_atom_infimum.py`. Algebraen er kontrollert med SymPy på den lokale kjøreren; ikke hevdet verifisert på begge eksterne maskiner her.
