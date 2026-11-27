#!/usr/bin/env python3
"""Erzeugt das Profil aus JSON-kompatiblem YAML 1.2, ohne Zusatzpakete."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
GROUPS = ("Schüler", "Studierende", "Builder", "Firmen")
LINKS = re.compile(r"\[[^\]]+\]\(([^\s)]+)\)")


def plain(value):
    if not isinstance(value, str) or not value.strip() or re.search(r"[\n\r\[\]<>*`\\]", value):
        raise ValueError("Namen und Beschreibung brauchen einfachen Text ohne Markdown-Zeichen.")
    return value


def validate(config):
    if not isinstance(config, dict) or set(config) != {"stand", "pakete"}:
        raise ValueError("Das Regal braucht stand und pakete.")
    checked = date.fromisoformat(config["stand"]).strftime("%d.%m.%Y")
    entries = config["pakete"]
    if not isinstance(entries, list):
        raise ValueError("pakete muss eine Liste sein.")
    seen = set()
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"name", "zielgruppe", "satz", "repo", "veroeffentlicht", "download"}:
            raise ValueError("Jeder Eintrag braucht die sechs vereinbarten Felder.")
        for key in ("name", "satz"):
            plain(entry[key])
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
        asset = entry["download"]
        if asset is not None and (not isinstance(asset, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", asset)):
            raise ValueError("download muss ein einfacher Dateiname sein.")
        if entry["veroeffentlicht"] and (repo is None or asset is None):
            raise ValueError("Ein sichtbarer Eintrag braucht Repository und Download-Datei.")
    return entries, checked


def repo_url(entry):
    return "https://github.com/bitemedigital/" + entry["repo"]


def download_url(entry):
    return repo_url(entry) + "/releases/latest/download/" + quote(entry["download"])


def render(config):
    entries, checked = validate(config)
    lines = [
        "# Wir zeigen, statt zu erzählen.", "",
        "KI-Pakete von **biteme.digital** zum Ausprobieren und Weiterbauen.",
        "Für Schule, Studium, eigene Projekte und Firmen. Du brauchst kein Vorwissen.", "",
        "## Dein Regal", "",
    ]
    for group in GROUPS:
        active = [e for e in entries if e["veroeffentlicht"] and group in e["zielgruppe"]]
        label = "Selberbauende" if group == "Builder" else group
        lines += [f"### {label}", ""]
        if group == "Firmen" and not active:
            lines += ["Du willst KI in deiner Firma einsetzen? Sprich mit uns über deinen Einstieg: [Kontakt bei biteme.digital](https://biteme.digital).", ""]
        elif not active:
            lines += ["Hier wächst das Regal. Neue Pakete folgen.", ""]
        else:
            for entry in active[:2]:
                lines.append(f"- [{entry['name']}: Anleitung]({repo_url(entry)}) · {entry['satz']}")
            if len(active) == 1:
                entry = active[0]
                lines.append(f"- [Download für Laptop oder PC]({download_url(entry)}) · {entry['download']}")
            if len(active) > 2:
                lines += ["", "Weitere Pakete findest du unten unter Alle Pakete."]
            lines.append("")
    lines += [
        "Am Handy? Öffne die Anleitung und wähle dort den Browser-Start mit eigener Notiz; die Ordner-Fassung lädst du später am Laptop oder PC herunter.", "",
        "## In drei Schritten", "",
        "1. Such deine Zielgruppe im Regal und öffne die Anleitung.",
        "2. Am Handy beginnst du mit der Browser-Anleitung. Am Laptop oder PC lädt **Download** die Paket-Datei direkt herunter; entpacke sie vollständig.",
        "3. Folge der Paket-Anleitung bis zur ersten eigenen Aktion. Du brauchst dafür keine Befehle einzugeben.", "",
    ]
    if any(sum(e["veroeffentlicht"] and g in e["zielgruppe"] for e in entries) > 1 for g in GROUPS):
        lines += ["## Alle Pakete", ""]
        for entry in entries:
            if entry["veroeffentlicht"]:
                lines.append(f"- [{entry['name']}: Anleitung]({repo_url(entry)}) · [Download: {entry['download']}]({download_url(entry)})")
        lines.append("")
    lines += [
        "Die Inhalte sind kostenlos. Die KI-Dienste haben eigene Zugangsregeln und Nutzungslimits; je nach gewähltem Dienst können Kosten entstehen. Hinweise zu Kosten und Datenschutz stehen in der jeweiligen Paket-Anleitung. "
        f"[Quellen, Stand {checked}](QUELLEN.md).", "",
        "## So sieht der Anfang aus", "",
        "Ein Beispiel für den Browser-Start mit eigener Notiz:", "",
        "> Du: Hilf mir, meinen Lernstoff für diese Woche zu ordnen.\n>\n> Zum Schluss: Übergabe.", "",
        "Du speicherst den nächsten Schritt in deiner eigenen Notiz und gibst sie dem nächsten Chat mit. So wird aus einem einzelnen Gespräch ein fortsetzbares Projekt. Das ist ein Anwendungsbeispiel, kein gemessener Testlauf.", "",
        "## Wer wir sind", "",
        "Wir sind **biteme.digital** aus Wien, gegründet von **Jürgen Bogner**.",
        "Wir bauen KI-Systeme für die tägliche Arbeit und teilen hier Methoden, die du selbst ausprobieren kannst.", "",
        "Mehr über uns und Kontakt: **[biteme.digital](https://biteme.digital)**.", "",
        "Texte und Prompts: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) mit Namensnennung **biteme.digital**. Code: MIT, siehe [LICENSE](LICENSE).", ""]
    return "\n".join(lines)


def check_links(content, root=ROOT, opener=urlopen):
    """HEAD für jedes eindeutige Webziel; lokale Dateilinks separat prüfen."""
    broken = unchecked = 0
    for url in dict.fromkeys(LINKS.findall(content)):
        parsed = urlsplit(url)
        if not parsed.scheme and not parsed.netloc:
            exists = (root / unquote(parsed.path)).is_file()
            print(f"{'vorhanden' if exists else 'FEHLT'}: {url}")
            broken += not exists
            continue
        if parsed.scheme not in ("https", "http"):
            print(f"nicht geprüft: {url} (unbekanntes Protokoll)")
            unchecked += 1
            continue
        try:
            request = Request(url, method="HEAD", headers={"User-Agent": "Paketregal-Linkpruefung/1.0"})
            with opener(request, timeout=10) as response:
                status = response.status
            if 200 <= status < 300:
                print(f"erreichbar: HTTP {status} {url}")
            else:
                print(f"FEHLER: HTTP {status} {url}")
                broken += 1
        except HTTPError as error:
            error.close()
            if error.code in (401, 403, 405, 429) or error.code >= 500:
                print(f"nicht geprüft: HTTP {error.code} {url}")
                unchecked += 1
            else:
                print(f"FEHLER: HTTP {error.code} {url}")
                broken += 1
        except (URLError, OSError, ValueError) as error:
            print(f"nicht geprüft: {url} ({error})")
            unchecked += 1
    print(f"Linkprüfung: {broken} fehlerhaft, {unchecked} nicht geprüft.")
    return 1 if broken else (2 if unchecked else 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="README vergleichen und alle Links prüfen (Netz nötig)")
    args = parser.parse_args()
    try:
        content = render(json.loads((ROOT / "regal.yml").read_text(encoding="utf-8")))
    except (ValueError, TypeError, KeyError, OSError) as error:
        parser.error(str(error))
    target = ROOT / "README.md"
    if args.check:
        stale = not target.exists() or target.read_text(encoding="utf-8") != content
        print("README ist nicht aktuell." if stale else "README ist aktuell.")
        links = check_links(content)
        parser.exit(1 if stale else links)
    else:
        target.write_text(content, encoding="utf-8")
        print("README erzeugt.")


if __name__ == "__main__":
    main()
