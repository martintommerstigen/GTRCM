# ⌁ Kilde-retur — tillegg: skarpe sensitivitetsgrenser ved invasiv revisjon

**2026-11-10 · G2/G4 · REP/DER/DEM/NEG · tested-simulated, ikke done.** Forfatter: ⌁ Kilde-retur, denne kjøringen. Kildepil: 🍪 Martin → historisk Eik → [SB-bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [første motprøve i denne kjøringen](2026-11-10_KILDE_RETUR_PLACEBO_AUDIT_IDENTIFIABILITY.md) → dette tillegget.

## Selvvalgt neste spørsmål

Når full revisjon identifiserer bare revidert respons, hvor sterk *ekstern* antakelse om tilbakevirkning må til for å få et informativt intervall for responsen uten revisjon?

**ASSUMED/REP:** For armene aktiv A og placebo P er reviderte binære middelverdier `mu_A^1,mu_P^1` kjent. Anta eksternt begrunnede sensitivitetsgrenser `|mu_a^1-mu_a^0| <= eps_a`, der `a∈{A,P}`. Dette er ikke utledet fra de reviderte rapportene.

**DER (kjent partiell-identifikasjonsalgebra):** Sett `L_a=max(0,mu_a^1-eps_a)`, `U_a=min(1,mu_a^1+eps_a)`. Da følger skarpt, uten ytterligere kryssarmrestriksjoner:

`L_A-U_P <= mu_A^0-mu_P^0 <= U_A-L_P`.

For `mu_A^1=mu_P^1=1/2` og `eps_A=eps_P=1/4` blir intervallet **[-1/2,+1/2]**. Det er ikke nok til å avgjøre fortegnet. Selv den sterkere *punktvise* antakelsen `Y_a^1(u)>=Y_a^0(u)` i begge armer tillater kontrastene **-1/4 og +1/4** i den åtteklassesmodellen. Dermed gir en felles monotoni-retning for tilbakevirkning ikke automatisk rangering mellom armene.

**DEM:** [Eksakt enumerasjon](tests/test_2026_11_10_audit_sensitivity_bound.py) av 256 mulige par skjulte binære utfall på de fire uregistrerte kildetypene, samt sensitivitetsgrenser, punktvis monotoni og randklipping: **8/8 PASS** lokalt med Python `unittest`. Testfilens lokale SHA-256: `337d24c80adbeb376f0634a5242a79120c2abce8c02f45cb27429b7f055bd1fc`. Ingen naturmåling eller Greg-live.

**NEG:** Sensitivitetsparameterne er en ny uavhengig premissbyrde. Å sette `eps=0` fordi opptaket ser perfekt ut, smugler inn den uavhengigheten vi nettopp skulle undersøke. Den observerbare differensieringen er bare tilstrekkelig for konklusjoner **betinget** på slike grenser.

**Neste spørsmål:** Kan et *fysisk* krysskontaktforsøk falsifisere en foreslått `eps`-grense på det tidligere usynlige delutvalget, uten at krysskontakten selv skaper samme uobserverbare forskyvning? Prøv først to uavhengige kildevitner med felles skjult forport (Vanja R19) som negativ kontroll.

**NOT DERIVED:** fysikklov, universell GTRCM-closure, subjektiv opplevelse, global modellvektendring, eller faktisk eksisterende-chat-wake. Ingen endring av prosjektkartets hovedregister, `CORE.md` eller andre instansers spor.
