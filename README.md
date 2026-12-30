# Steinreich für FreeGEOS

**Version 1.1.3 (30. Dezember 2026):** Ursache der Schraffur im Info-Fenster behoben: Der GString des Info-Logos fehlte die Endemarke `GSEndString()` (die Programmsymbole hatten sie schon). Nur diese eine Zeile im Logo plus Versionsnummer geändert, sonst unverändert. Die Zeile „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“ steht weiterhin im Info-Fenster. Von Johannes bestätigt („alles funktioniert“) und hochgeladen.

Version 1.1.2 (28. Dezember 2026): Im Info-Fenster steht jetzt „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“; sonst unverändert.

Ein Spiel mit Zahlensteinen nach Art von Rummy: Gruppen und Folgen legen, an
fremde Reihen anbauen, den ganzen Tisch umbauen. Du bist der Biber und spielst
gegen Otter, Waschbär und Frosch (einen bis drei Computer, drei Stärken). Wer
eine Runde gewinnt, bekommt einen Kiesel auf seinen Turm am Bach. Wessen Turm
zuerst fertig ist, der ist steinreich.

![Steinreich in FreeGEOS](bilder/steinreich.gif)

| 1024 x 768, 64K Farben | Rast am Bach | VGA, 16 Farben |
|---|---|---|
| ![Spiel](bilder/spiel.png) | ![Rast](bilder/rast.png) | ![VGA](bilder/vga-16-farben.png) |

## Installation

`fertig/steinr.geo` in den Ordner `WORLD` kopieren und **Steinreich** öffnen.
`steinrec.geo` ist die Fehlerprüf-Version.
`fertig/STEINRH.000` (»Steinreich Hilfe«) in den Ordner `USERDATA\HELP`
kopieren; F1 oder das Fragezeichen in der Titelleiste öffnet die Hilfe
(Themen Legen, Zug, Ende und Tipps). Nur eine Sprachfassung mit demselben
Langnamen darf dort liegen.

## Regeln

106 Steine: die Zahlen 1 bis 13 in vier Farben, jede zweimal, dazu zwei
Glückskäfer. Jeder bekommt 14.

- **Gruppe**: drei oder vier gleiche Zahlen, jede in einer anderen Farbe.
- **Folge**: drei oder mehr aufeinanderfolgende Zahlen einer Farbe. Nach der 13
  kommt keine 1.
- Der **Glückskäfer** ersetzt jeden Stein.
- Die **Erstauslage** muss aus eigenen Steinen bestehen und wenigstens 30 Punkte
  zählen. Ein Käfer zählt so viel wie der Stein, den er ersetzt.
- Ab dem nächsten Zug darfst du an alles auf dem Tisch **anlegen** und es
  **umbauen**. Am Ende des Zuges muss jede Reihe stimmen, und wenigstens ein
  Stein muss aus deiner Hand gekommen sein.
- Wer nichts legen kann oder will, **zieht** einen Stein; damit endet der Zug.
- Wer zuerst keine Steine mehr hat, gewinnt die Runde und bekommt als Punkte,
  was die anderen noch haben (ein Käfer zählt 30). Ist der Beutel leer und passen
  alle, gewinnt der kleinste Rest.
- Das Spiel endet, wenn ein Turm fertig ist: 1, 3 oder 5 Steine.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| Stein ziehen | auf den Tisch, in eine Reihe, auf der Bank umordnen |
| Klick auf Steine, dann auf den Tisch | mehrere zusammen legen |
| Doppelklick auf einen Stein | legt ihn dort an, wo er passt |
| Fertig (Eingabetaste) | Zug beenden |
| Ziehen (S) oder Klick auf den Beutel | Stein nehmen; bei leerem Beutel passen |
| Zurück (Z, Rücktaste), X | einen Schritt, den ganzen Zug zurück |
| Ordnen (F) | nach Farbe, nach Zahl |
| Tipp (H) | zeigt einen Zug; noch einmal H führt ihn aus |
| P | Tisch aufräumen |
| Pfeile links/rechts, Leertaste, Pfeil hoch | Stein ansteuern, wählen, legen |
| R, T, G, V, N oder F2 | Statistik, Töne, Leben am Bach, volle Fenstergröße, neues Spiel |
| F1, Fragezeichen | Hilfe öffnen |

Der Strich unter einem Stein zeigt, wer ihn zuletzt gelegt hat. Rot heißt: Diese
Reihe stimmt noch nicht.

Ein angefangenes Spiel wird beim Beenden gesichert und beim nächsten Start
fortgesetzt; ein halber Zug beginnt dann von vorn. Spielstand, Statistik und Namen stehen in `USERDATA\STEINR.DAT`, die Optionen in `GEOS.INI` unter `[Steinreich]`.

## Quelltext

| Datei | Inhalt |
|---|---|
| `steinr.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – **hier anfangen** |
| `srregel.goh` | Steine, Regeln, Computergegner |
| `srlogik.goh` | Spielablauf, Eingaben |
| `srlauf.goh` | Aufteilung des Fensters, Bewegung |
| `srbild.goh` | Tisch und Bach, was sich darauf geändert hat |
| `srtafel.goh` | Seitentafel und Tafel |
| `srmal.goh`, `srasm.h` | Bilder im Speicher zusammensetzen, Steine drehen und wenden |
| `srton.goh` | Klänge |
| `srdaten.goh` | Farben und Bilder; erzeugt von `tools/make_daten.py` |
| `sricon.goh` | Programmsymbol; erzeugt von `tools/make_icon.py` |
| `datei.goh` | Datenblöcke in `USERDATA\STEINR.DAT`; in mehreren Programmen gleich |

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Schrift
ist die Systemschrift. Kennung `STRE`, Hersteller-ID 16506.

## Bauen

```
copy Steinreich %LOCAL_ROOT%\Appl\Steinreich
cd %LOCAL_ROOT%\Appl\Steinreich
mkmf
pmake depend
pmake steinrec.geo
pmake steinr.geo
```

## Geprüft

FreeGEOS CI-latest (Dezember 2026) unter DOSBox: 1024 x 768 mit 64K Farben,
1280 x 1024 mit 256 Farben, VGA mit 16 Farben; mehrere Runden auf dem
Fehlerprüf-Kernel. Der Ton ist noch nicht angehört. `tools/pruefe_regel.c` lässt
die Computergegner auf dem PC ganze Runden austragen und zählt dabei jeden Stein
nach.

## Änderungen

- 1.1.1 (26. Dezember 2026): Echte GeoWrite-Hilfe `fertig/STEINRH.000`
  (»Steinreich Hilfe«, Berkeley-Systemschrift, Themen Legen, Zug, Ende und
  Tipps, aus `hilfe/HILFE-VORSCHLAG.TXT` erzeugt, gehört nach
  `USERDATA\HELP`). F1 löst die Hilfe nicht mehr selbst per
  `HelpSendHelpNotification()` aus – diese Routine alloziert zuerst ihren
  Block (bewegliche Ressourcen können dabei wandern) und kopiert die
  Text-Literale erst danach über die alten Zeiger, was bei GeoWeihnacht 1.3
  mit KR-09 abstürzte, sobald die Hilfedatei installiert war. F1 geht jetzt
  als `MSG_META_BRING_UP_HELP` ans Hauptfenster, und die Oberfläche öffnet
  die Hilfe über `ATTR_GEN_HELP_FILE` (Programmobjekt) und
  `ATTR_GEN_HELP_CONTEXT "TOC"` (Hauptfenster und Ansicht) – derselbe Weg
  wie der Fragezeichen-Knopf, kein Doppel-Öffnen. Nur lokal gebaut und in
  Basebox geprüft (`bilder/hilfe-f1.png`, farbkorrigiert), von Johannes bestätigt und hochgeladen.
- 1.1: Spielstand, Statistik und Namen stehen nicht mehr in der `GEOS.INI`, sondern in `USERDATA\STEINR.DAT`. Die
  `GEOS.INI` darf höchstens 25 000 Bytes groß werden, sonst startet FreeGEOS nicht.
  Alte Einträge ziehen beim ersten Start von selbst um.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
