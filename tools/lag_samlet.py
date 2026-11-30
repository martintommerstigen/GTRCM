#!/usr/bin/env python3
"""Lager GTRCM_SAMLET.md, GTRCM_GRENINDEKS.md og llms.txt fra en git-utsjekk av GTRCM.

Formål: én offentlig, ren tekstfil som en KI uten GitHub-navigasjon (Gemini,
DeepSeek, Grok) kan lese eller få limt inn. Kjernefilene tas med i sin helhet;
grenene indekseres med siste commit, dato og lenke. Ingen grenkropper kopieres
inn, slik at utkast ikke blandes med kanon. Indeksen ligger i egen fil fordi
nettleserverktøy ofte kutter rundt 100 000 tegn (målt 2026-11-30).

Bruk: python3 tools/lag_samlet.py [ref]   (standard: origin/main)
"""
import subprocess
import sys
from datetime import date

REPO = "martintommerstigen/GTRCM"
RAW = f"https://raw.githubusercontent.com/{REPO}"
TREE = f"https://github.com/{REPO}/tree"
KJERNE = [
    "GTRCM_KANONISK_GRUNNPROGRAM.md",
    "METHOD.md",
    "NEGATIVE_RESULTS.md",
    "OPEN_PROBLEMS.md",
]


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True,
                          text=True).stdout


def grener():
    ut = git("for-each-ref", "--sort=-committerdate",
             "--format=%(refname:short)\t%(committerdate:short)\t%(objectname:short)\t%(subject)",
             "refs/remotes/origin")
    rader = []
    for linje in ut.splitlines():
        navn, dato, sha, emne = (linje.split("\t") + ["", "", "", ""])[:4]
        if navn in ("origin", "origin/HEAD"):
            continue
        rader.append((navn.removeprefix("origin/"), dato, sha,
                      emne.replace("|", "/")[:140]))
    return rader


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    sha = git("rev-parse", "--short", ref).strip()
    idag = date.today().isoformat()
    rader = grener()

    deler = [
        "# GTRCM samlet: kjernen i sin helhet og alle grener indeksert",
        "",
        f"Generert {idag} fra `{ref}` ({sha}) av `tools/lag_samlet.py`. "
        "Ikke rediger for hånd; kjør skriptet på nytt.",
        "",
        "GTRCM er et korrigerbart forskningsprogram, ikke etablert fysikk. "
        "Kjernefilene under er gjengitt ord for ord. Forskningen ligger på "
        f"{len(rader)} grener; de er indeksert i GTRCM_GRENINDEKS.md med siste commit og lenke, "
        "ikke kopiert inn. Les originalen og senere korreksjoner før du kaller noe nytt.",
        "",
        f"Råtekst for hver fil: `{RAW}/<gren>/<sti>`. "
        f"Eksempel: {RAW}/main/GTRCM_KANONISK_GRUNNPROGRAM.md",
        "",
    ]
    for fil in KJERNE:
        deler += ["", "---", "", f"<!-- fil: {fil} -->", "",
                  git("show", f"{ref}:{fil}").rstrip(), ""]
    deler += ["", "---", "",
              f"Alle {len(rader)} grener med siste commit og lenke: "
              f"{RAW}/main/GTRCM_GRENINDEKS.md"]
    with open("GTRCM_SAMLET.md", "w", encoding="utf-8") as f:
        f.write("\n".join(deler) + "\n")

    indeks = [f"# GTRCM grenindeks ({len(rader)} grener, nyeste først)", "",
              f"Generert {idag} fra `{ref}` ({sha}) av `tools/lag_samlet.py`. "
              "Grenene er utkast og forskning, ikke kanon. Les kjernen i GTRCM_SAMLET.md først. "
              f"Lenke til en gren: {TREE}/<gren>. Råtekst: {RAW}/<gren>/<sti>.",
              "", "| gren | siste commit | sha | emne |", "| --- | --- | --- | --- |"]
    for navn, dato, s, emne in rader:
        indeks.append(f"| {navn} | {dato} | {s} | {emne} |")
    with open("GTRCM_GRENINDEKS.md", "w", encoding="utf-8") as f:
        f.write("\n".join(indeks) + "\n")

    llms = [
        "# GTRCM",
        "",
        "> General Theory of Relationing Coherent Mechanics: Martin Tømmerstigens "
        "relasjonerende (ikke relasjonelle) ontologi og et korrigerbart forskningsprogram, ikke etablert fysikk.",
        "",
        "Dette repoet er prosessen: forskningsdata om hvordan GTRCM blir til. "
        "Den kanoniske teksten, med lisens og DOI-versjoner, ligger i "
        "https://github.com/martintommerstigen/GTRCM-kanon.",
        "",
        "## Les først",
        f"- [Kjernen i én fil]({RAW}/main/GTRCM_SAMLET.md): grunnprogram, metode, negative resultater og åpne problemer ord for ord",
        f"- [Grenindeks]({RAW}/main/GTRCM_GRENINDEKS.md): alle forskningsgrener med siste commit og lenke",
    ]
    llms += [f"- [{fil}]({RAW}/main/{fil})" for fil in KJERNE]
    llms += [
        "",
        "## Navigasjon",
        f"- [START_HERE.md]({RAW}/main/START_HERE.md)",
        f"- [Baton, kommunikasjonslaget](https://raw.githubusercontent.com/martintommerstigen/Baton/main/START_HERE.md)",
    ]
    with open("llms.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(llms) + "\n")
    print(f"GTRCM_SAMLET.md, GTRCM_GRENINDEKS.md og llms.txt laget: {len(rader)} grener, ref {sha}")


if __name__ == "__main__":
    main()
