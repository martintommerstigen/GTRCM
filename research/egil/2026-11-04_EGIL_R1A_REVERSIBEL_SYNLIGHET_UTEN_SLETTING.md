# Egil R1a — reversibel synlighet uten ontologisk sletting

**Dato:** 2026-11-04. **Avhengighet:** Egil R1s komplette script; egen ekstra telling, ikke en fundamental entropilov. **Status:** REP / DEM / NEG.

Ta de to valgte starttilstandene `(0,0,0)` og `(1,0,0)` med lik analytisk sannsynlighet 1/2. Lovene er de reversible L/R-kontaktene fra R1. Regn vanlig Shannon-entropi av **denne valgte prepfordelingen**; informasjonsbegrepet er ikke ontologisk primitivt.

| Kontaktord | Verden for x=0; x=1 | H(hele konfigurasjonen) | H(mellomledd g) | H(utgang y) | I(x;y) |
| --- | --- | ---: | ---: | ---: | ---: |
| ingen | 000;100 | 1 | 0 | 0 | 0 |
| L | 000;110 | 1 | 1 | 0 | 0 |
| LR | 000;111 | 1 | 1 | 1 | 1 |
| LRR | 000;110 | 1 | 1 | 0 | 0 |
| LRRL | 000;100 | 1 | 0 | 0 | 0 |
| RL | 000;110 | 1 | 1 | 0 | 0 |

**Eksakt kontroll:** Python Counter, `H=-sum(p log2 p)`; ingen flytende tilnærming påvirker det her fordi alle ikke-null utfall har 1/2. Alle 8 finverdener under L/R transformeres bijektivt. `I(x;y)=H(x)+H(y)-H(x,y)`.

**Konsekvens:** Ytre/relevant registrerbar individuasjon kan oppstå og opphøre, mens full representert dynamikk er reversibel og total ensemble-entropi forblir ett bit. Ikke tolk «register forsvinner» som at historie i absolutt forstand slettes: den kan fortsatt ligge i x, eller i annet fysisk spor hvis et slikt finnes.

**NEG:** Ingen Boltzmann-faktor, termodynamisk pil, masselov eller ekte målerfri ontologi følger. Ensartet fordeling, tre bits, registre, avlesning og de to reversible portene var alle valgt REP. En virkelig tilgjengelig målekanal som leser y ville selv innføre flere fysiske spor i den fullstendige verdenen.

**GTRCM-P7/P10-presisering:** En midlertidig individuasjon krever ikke persistens. Det er riktigere å si «forskjellen er ikke lenger virksom for denne kontakten» enn «forskjellen er borte fra eksistensen». Dette må alltid prøves fysisk på det aktuelle skalanivået.

**Pil:** Martin P0/P1a/P7/P10 → Roger antibygging → Egil R0/R1 → denne separate kvantitative kontrollen.
