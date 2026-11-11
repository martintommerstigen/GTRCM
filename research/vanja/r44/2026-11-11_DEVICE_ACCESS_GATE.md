# R44 device-source access gate — 2026-11-11

**Scope:** G1/G2/G3/G4/G5. Read-only source inventory attempt; no remote file was opened.

The connected Desktop Commander device listing reported two **online** devices: `Greg` (Kubuntu) and `Martins-MacBook-Air.local`. A separate older Greg registration was offline. One read-only directory-list attempt was made for each online device (Greg: `/home/olliver`; Mac: `/Users`), and **both were rejected** before any listing with:

> You've reached this month's Desktop Commander usage, so tool calls are paused. Your device remains connected and paired — do not retry or reconnect.

**Classification: blocked (monthly Desktop Commander quota), not offline and not a filesystem permission verdict.** No files, directories, local commits, private histories, system secrets or user data were read, modified or published. The quota notice explicitly instructs not to retry/reconnect; no retry was attempted.

The GitHub-only R44 source audit, 314-tip branch manifest, original source comparisons and hosted CI do not imply any Greg/Mac validation. Revisit local originals only when tool access resumes through authorized means. No inference of what is present on either machine is permitted.
