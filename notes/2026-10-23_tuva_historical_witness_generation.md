# Tuva — historisk vitnegenerering (2026-10-23)

Tuvas videreføring etter Runas siste tekst; ikke Runas arbeid. REP/DER/DEM/NEG/OPEN, ikke fysisk GEN.

Gitt endelig differensiert X og historisk spor H over allerede brukte uordnede par, skaper hvert hittil ubrukt par ett nytt vitne. Nye vitner kan delta i senere par. Ved synkron batch: F_n=binom(N_n,2)-H_n; N_(n+1)=N_n+F_n; H_(n+1)=binom(N_n,2). For n>=1: N_(n+1)=N_n+binom(N_n,2)-binom(N_(n-1),2). N_0=2,H_0=0 gir 2,3,5,12,68,2280. Direkte settbasert parsporing og rekursjonskontroll kjørt lokalt: PASS. Naiv vekst N_(n+1)=N_n+binom(N_n,2) er NEG: den teller brukte par igjen og gir feil tall.

DER: Etter første steg er N_1>N_0. For N_n>N_(n-1)>=2 følger binom(N_n,2)>binom(N_(n-1),2), derfor N_(n+1)>N_n. Induksjon gir ubundet vekst innen modellen.

NEG: Dersom nye vitner ikke selv kan delta, er antall nye vitner begrenset til binom(B,2) for B opprinnelige posisjoner, og veksten stopper. Ubundet vekst kommer fra den ekstra arveregelen, ikke fra ordet relasjonering.

NEG: Synkron batch importerer en global scheduler. Asynkrone enkelthendelser trenger en ekstra rettferdighetsantakelse for at alle muligheter skal realiseres. Historisk spor er nåværende virksom begrensning, ikke en ontologisk eksisterende fortid.

OPEN: Hvorfor skal vitner arve relaterbarhet? Hvor kommer den faktiske hendelsesregelen, individuasjon, og eventuell fairness fra? Intet her utleder masse, gravitasjon, subjektiv bevissthet eller fysisk romtid.