# open-weights-watch

Ein datiertes Protokoll mit Quellen zu Änderungen bei **Lizenzen, Zugang und Gesetzen** für offene KI-Modelle (Open Weights). Für alle, die wissen wollen, was wirklich passiert, und nicht nur, was ein viraler Post behauptet.

*English: [README.md](README.md)*

- Jeder Eintrag hat einen **Status** (vorgeschlagen, beschlossen, in Kraft, beobachtet, unbestätigt), eine **Sicherheit** (bestätigt, berichtet, unbestätigt), ein Datum, das Datum der **letzten Prüfung** und seine **Quellen**.
- Gerüchte stehen als Gerüchte drin. Wo Quellen sich widersprechen, steht das unter „Disputed / open".
- Eine Datendatei ([`data/entries.json`](data/entries.json)), ein Skript, nur Standardbibliothek, Python 3.8+.
- Aktuelle Einträge: [ENTRIES.md](ENTRIES.md) (auf Englisch). Statische Seite: `docs/index.html`.

**Das ist keine Rechtsberatung.** Ein Gesetzentwurf ist kein Gesetz, und Presseberichte sind keine Primärquellen.

## Benutzen

```bash
python watch.py validate          # Datendatei prüfen
python watch.py build             # docs/index.html und ENTRIES.md neu erzeugen
python watch.py links             # prüfen, ob alle Quellen-URLs noch antworten (Netzwerk nötig)
python watch.py stale --days 30   # Einträge, die länger nicht geprüft wurden
python -m unittest discover -s tests
```

## Regeln für einen Eintrag

1. **Quellen angeben.** Mindestens eine `https://`-Quelle, getypt als `primary`, `press`, `blog` oder `social`.
2. **`enacted`/`in-force` und `confidence: confirmed` brauchen eine Primärquelle.** Der Validator prüft das.
3. **Sagen, was man nicht weiß.** Bei widersprüchlichen Quellen `confidence: unverified` und das Feld `disputed` nutzen.
4. **Alles datieren.** `date` ist das Ereignis, `checked` die letzte Prüfung.
5. Nach Änderungen `python watch.py build` ausführen und die erzeugten Dateien mit committen (sonst schlägt ein Test fehl).

## Grenzen

- Abdeckung ist nur, was jemand geprüft und eingetragen hat. Ein fehlender Eintrag sagt nichts.
- Der Link-Check zeigt nur, dass eine Seite antwortet, nicht, dass sie recht hat.
- Handarbeit. Pull Requests mit Quellen sind willkommen.

MIT-Lizenz.
