#!/usr/bin/env python3
"""Erzeugt das Profil aus JSON-kompatiblem YAML 1.2, ohne Zusatzpakete."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GROUPS = ("Schüler", "Studierende", "Builder", "Firmen")


def cell(value):
    return value.replace("|", "\\|").replace("\n", " ")


def render(entries):
    if not isinstance(entries, list):
        raise ValueError("Das Regal muss eine Liste sein.")
    seen = set()
    for entry in entries:
        if set(entry) != {"name", "zielgruppe", "satz", "repo", "veroeffentlicht"}:
            raise ValueError("Jeder Eintrag braucht genau die fünf vereinbarten Felder.")
        for key in ("name", "satz"):
            if not isinstance(entry[key], str) or not entry[key].strip():
                raise ValueError(f"{key} muss Text enthalten.")
        if entry["name"] in seen:
            raise ValueError("Ein Paket darf nur einmal vorkommen.")
        seen.add(entry["name"])
        if type(entry["veroeffentlicht"]) is not bool:
            raise ValueError("veroeffentlicht muss true oder false sein.")
        groups = entry["zielgruppe"]
        if (not isinstance(groups, list) or not groups
                or any(g not in GROUPS for g in groups) or len(set(groups)) != len(groups)):
            raise ValueError("Unbekannte oder doppelte Zielgruppe.")
        repo = entry["repo"]
        if repo is not None and (not isinstance(repo, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", repo)):
            raise ValueError("repo muss ein einfacher Repository-Name sein.")
        if entry["veroeffentlicht"] and repo is None:
            raise ValueError("Ein sichtbarer Eintrag braucht einen Repository-Link.")
    lines = [
        "# Wir zeigen, statt zu erzählen.", "",
        "Kostenlose KI-Pakete von **biteme.digital** zum Ausprobieren und Weiterbauen.",
        "Für Schule, Studium, eigene Projekte und Firmen. Du brauchst kein Vorwissen.", "",
        "## Dein Regal", "",
        "| Für wen | Paket | Was du davon hast | Loslegen | Neuester Release |",
        "|---|---|---|---|---|",
    ]
    for group in GROUPS:
        active = [e for e in entries if e["veroeffentlicht"] and group in e["zielgruppe"]]
        for entry in active:
            url = "https://github.com/bitemedigital/" + entry["repo"]
            lines.append(f"| {group} | **{cell(entry['name'])}** | {cell(entry['satz'])} | [Anleitung]({url}) | [Download]({url}/releases/latest) |")
        if not active:
            lines.append(f"| {group} | Bald mehr | Hier wächst das Regal. | | |")
    lines += ["", "## In drei Schritten", "",
              "1. Such deine Zeile im Regal und öffne die Anleitung.",
              "2. Hol dir über **Download** das Startpaket im neuesten Release.",
              "3. Folge dem README des Pakets. Es führt dich durch deine App.", "",
              "## Wer wir sind", "",
              "Wir sind **biteme.digital** aus Wien, gegründet von **Jürgen Bogner**.",
              "Wir bauen KI-Systeme für die tägliche Arbeit und teilen hier Methoden, die du selbst ausprobieren kannst.", "",
              "Mehr über uns und Kontakt: **[biteme.digital](https://biteme.digital)**.", "",
              "Texte und Prompts: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) mit Namensnennung **biteme.digital**. Code: MIT, siehe [LICENSE](LICENSE).", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Nur prüfen, ob README aktuell ist")
    args = parser.parse_args()
    try:
        content = render(json.loads((ROOT / "regal.yml").read_text(encoding="utf-8")))
    except (ValueError, TypeError) as error:
        parser.error(str(error))
    target = ROOT / "README.md"
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != content:
            parser.exit(1, "README ist nicht aktuell.\n")
        print("README ist aktuell.")
    else:
        target.write_text(content, encoding="utf-8")
        print("README erzeugt.")


if __name__ == "__main__":
    main()
