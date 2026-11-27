# Das Regal pflegen

Das Profil gehört in das Repository **bitemedigital/bitemedigital**. GitHub zeigt dessen README auf dem Konto an. Ein Repository namens bitemedigital-profil würde diese Funktion nicht erfüllen.

`regal.yml` ist die einzige Inhaltsquelle. Sie verwendet die JSON-Schreibweise von YAML 1.2, damit der Bau ohne Zusatzpakete auskommt. Anführungszeichen und Kommas beibehalten. `stand` ist das Prüfdatum im Format JJJJ-MM-TT. `pakete` enthält die Einträge mit `name`, `zielgruppe`, `satz`, `repo`, `veroeffentlicht` und `download`. `download` ist der genaue Dateiname im Release, etwa eine ZIP-Datei, oder `null`, solange er noch nicht feststeht. Ein sichtbares Paket braucht Repository und Download-Datei.

`zielgruppe` ist eine Liste, `veroeffentlicht` ein Wahrheitswert. Nur `true` erscheint im README. Pro Zielgruppe stehen dort höchstens zwei Links: bei einem Paket Anleitung und Download, bei mehreren Paketen die ersten zwei Anleitungen in der Reihenfolge der Konfiguration. Dann folgt weiter unten „Alle Pakete“ mit sämtlichen freigegebenen Anleitungen und direkten Downloads. Der interne Gruppenwert `Builder` erscheint als „Selberbauende“. Für Firmen bleibt bis zum Demo-Raum der Kontakt über die Website. Alle `false`-Einträge bleiben in der öffentlich lesbaren Quelldatei als Vorschau sichtbar; die Entscheidung darüber liegt vor Veröffentlichung beim Kontoinhaber.

Gib deiner KI im lokalen Arbeitsordner diesen Auftrag:

> Lies regal.yml. Trage beim freigegebenen Paket den genauen Download-Dateinamen ein und setze veroeffentlicht auf true, sobald Repository und Download-Release tatsächlich existieren. Aktualisiere stand nach einer Quellenprüfung. Führe bau_readme.py mit Python aus und prüfe danach mit --check. Ändere die erzeugte README nie von Hand. Veröffentliche nichts ohne mein GO.

Die Download-Links verwenden `https://github.com/bitemedigital/<repo>/releases/latest/download/<datei>`. So führen sie direkt zur gezählten Release-Datei. Bleibt der Dateiname gleich, braucht ein neuer Release keine Linkänderung.

Profilpfad und Quellen stehen in `QUELLEN.md`. `--check` vergleicht den erzeugten Text, prüft lokale Dateilinks und sendet für jedes eindeutige Webziel der README eine HEAD-Anfrage mit Weiterleitungen und zehn Sekunden Zeitlimit je Ziel. Ohne Netz oder bei blockierten Anfragen steht „nicht geprüft“, niemals „erreichbar“. Rückgabewert: 0 bei aktuellem Text und erreichbaren Links, 1 bei veraltetem Text oder defektem Link, 2 bei unvollständiger Linkprüfung. Ein erfolgreicher Abruf beweist weder den Inhalt der verlinkten Version noch die Freigabe des Pakets. Die Nutzerprüfung erfolgt bei dessen Abnahme.

Die Veröffentlichungsreihenfolge ist: zuerst [ki-start](https://github.com/bitemedigital/ki-start) v1.1 mit Hauptzweig und Release, dann [lern-coach](https://github.com/bitemedigital/lern-coach), danach [ki-team](https://github.com/bitemedigital/ki-team) und [agenten-werkstatt](https://github.com/bitemedigital/agenten-werkstatt), zuletzt das Profil-Regal. Bis zur jeweiligen Freigabe bleiben die Schalter unverändert. Nach Veröffentlichung jeden sichtbaren Link ohne Anmeldung öffnen. Einträge hier sind geplante Ziele, keine Behauptung, dass diese Repos bereits veröffentlicht sind.

Für neue QR-Dateien führt deine KI `bau_qr.py` mit Python und dem Paket `segno` aus. Die verwendete Version steht in `requirements-qr.txt`. Beide Dateien zeigen auf https://github.com/bitemedigital. Schwarz auf Weiß, Fehlerkorrektur H, vier Module Ruhezone. Beim Drucken die weiße Fläche erhalten und mit einem echten Handy testen.
