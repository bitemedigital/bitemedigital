# Das Regal pflegen

Das Profil gehört in das Repository **bitemedigital/bitemedigital**. GitHub zeigt dessen README auf dem Konto an. Ein Repository namens bitemedigital-profil würde diese Funktion nicht erfüllen.

`regal.yml` ist die einzige Inhaltsquelle. Sie verwendet die JSON-Schreibweise von YAML 1.2, damit der Bau ohne Zusatzpakete auskommt. Anführungszeichen und Kommas beibehalten. `zielgruppe` ist eine Liste, `veroeffentlicht` ein Wahrheitswert. Nur `true` erscheint im Regal. Ein Paket für mehrere Gruppen wird in jeder passenden Zeile gezeigt. Der interne Gruppenwert `Builder` erscheint im Regal als „Selberbauende“. Der Demo-Raum hat noch keinen Link und erscheint nicht im README. Alle `false`-Einträge bleiben in der öffentlich lesbaren Quelldatei als Vorschau sichtbar.

Gib deiner KI im lokalen Arbeitsordner diesen Auftrag:

> Lies regal.yml. Setze beim freigegebenen Paket das Feld veroeffentlicht auf true, sobald Repository und Download-Release tatsächlich existieren. Führe bau_readme.py mit Python aus und prüfe danach mit --check. Ändere die erzeugte README nie von Hand. Veröffentliche nichts ohne mein GO.

Die Release-Links verwenden `releases/latest`. So brauchen sie nach einem neuen Release keinen neuen Tag im Regal.

Die Kontoart wurde am 27.11.2026 erneut über die GitHub-API als Benutzerkonto bestätigt. Profilpfad und Quellen stehen in `QUELLEN.md`. Der technische `--check` vergleicht nur den erzeugten Text. Die Nutzerprüfung und Freigabe des verlinkten Pakets erfolgen bei dessen Abnahme.

Für neue QR-Dateien führt deine KI `bau_qr.py` mit Python und dem Paket `segno` aus. Die verwendete Version steht in `requirements-qr.txt`. Beide Dateien zeigen auf https://github.com/bitemedigital. Schwarz auf Weiß, Fehlerkorrektur H, vier Module Ruhezone. Beim Drucken die weiße Fläche erhalten und mit einem echten Handy testen.
