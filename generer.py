#!/usr/bin/env python3
"""Reconstruit repo.json, le dépôt Dalamud commun, à partir de la dernière Release de chaque plugin.

Pour chaque ligne de plugins.txt, télécharge latest.zip, lit le manifeste qu'il contient et y
ajoute les liens de téléchargement. Si un plugin est injoignable, son ancienne entrée est gardée.
"""
import io
import json
import os
import sys
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path

ICI = Path(__file__).parent
SORTIE = ICI / "repo.json"


def ouvrir(url):
    requete = urllib.request.Request(url, headers={"User-Agent": "depot-dalamud"})
    jeton = os.environ.get("GITHUB_TOKEN")
    if jeton and url.startswith("https://api.github.com/"):
        requete.add_header("Authorization", f"Bearer {jeton}")
    return urllib.request.urlopen(requete, timeout=60)


def entree(depot):
    with ouvrir(f"https://api.github.com/repos/{depot}/releases/latest") as r:
        release = json.load(r)
    lien = f"https://github.com/{depot}/releases/latest/download/latest.zip"
    with ouvrir(lien) as r:
        archive = zipfile.ZipFile(io.BytesIO(r.read()))
    manifeste = None
    for nom in archive.namelist():
        if "/" in nom or not nom.endswith(".json"):
            continue
        contenu = json.loads(archive.read(nom))
        if isinstance(contenu, dict) and "InternalName" in contenu and "AssemblyVersion" in contenu:
            manifeste = contenu
            break
    if manifeste is None:
        raise ValueError("pas de manifeste de plugin dans latest.zip")
    publie = datetime.fromisoformat(release["published_at"].replace("Z", "+00:00"))
    manifeste.setdefault("RepoUrl", f"https://github.com/{depot}")
    manifeste.update(
        IsHide=False,
        IsTestingExclusive=False,
        DownloadCount=0,
        LastUpdate=int(publie.timestamp()),
        DownloadLinkInstall=lien,
        DownloadLinkTesting=lien,
        DownloadLinkUpdate=lien,
    )
    return manifeste


def main():
    anciens = {}
    if SORTIE.exists():
        anciens = {p.get("RepoUrl", "").lower(): p for p in json.loads(SORTIE.read_text(encoding="utf-8"))}
    depots = [l.strip() for l in (ICI / "plugins.txt").read_text(encoding="utf-8").splitlines()]
    depots = [d for d in depots if d and not d.startswith("#")]
    plugins, echecs = [], 0
    for depot in depots:
        try:
            p = entree(depot)
            print(f"{depot} : {p['Name']} {p['AssemblyVersion']}")
        except Exception as e:  # un plugin en panne ne doit pas faire disparaître les autres
            echecs += 1
            p = anciens.get(f"https://github.com/{depot}".lower())
            print(f"{depot} : ÉCHEC ({e})" + (", ancienne entrée gardée" if p else ", absent du dépôt"), file=sys.stderr)
            if p is None:
                continue
        plugins.append(p)
    SORTIE.write_text(json.dumps(plugins, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
