##############################################################################
#
#  PROJEKT:   Steinreich 1.1.3 fuer FreeGEOS
#  DATEI:     steinr.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     steinr.app
longname "Steinreich"

# Kennung STRE mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "STRE"
tokenid    16506

type   appl, process, single
class  SRProcessClass
appobj SRApp

heapspace 9000
stack     4000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Das Spielfeld laeuft im UI-Thread; der Prozess-Thread spielt die Klaenge.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
# Bilder und Farben, erzeugt von tools/make_daten.py. Die Zeilen zwischen
# den Marken schreibt das Werkzeug selbst.
# >>> Bilder
resource DataArt      lmem read-only shared
resource DataMix      lmem read-only shared
resource Spr200       lmem read-only shared
resource Spr201       lmem read-only shared
resource Spr202       lmem read-only shared
resource Spr203       lmem read-only shared
resource Spr300       lmem read-only shared
resource Spr301       lmem read-only shared
resource Spr302       lmem read-only shared
resource Spr303       lmem read-only shared
resource Spr304       lmem read-only shared
resource Spr305       lmem read-only shared
resource Spr306       lmem read-only shared
resource Spr400       lmem read-only shared
resource Spr401       lmem read-only shared
resource Spr402       lmem read-only shared
resource Spr403       lmem read-only shared
resource Spr404       lmem read-only shared
resource Spr405       lmem read-only shared
resource Spr406       lmem read-only shared
resource Spr407       lmem read-only shared
resource Spr408       lmem read-only shared
resource Spr409       lmem read-only shared
resource Spr410       lmem read-only shared
resource Spr411       lmem read-only shared
resource Spr412       lmem read-only shared
resource Spr413       lmem read-only shared
resource Spr414       lmem read-only shared
resource Spr415       lmem read-only shared
resource Bach20       lmem read-only shared
resource Bach21       lmem read-only shared
resource Bach30       lmem read-only shared
resource Bach31       lmem read-only shared
resource Bach32       lmem read-only shared
resource Bach33       lmem read-only shared
resource Bach34       lmem read-only shared
resource Bach40       lmem read-only shared
resource Bach41       lmem read-only shared
resource Bach42       lmem read-only shared
resource Bach43       lmem read-only shared
resource Bach44       lmem read-only shared
resource Bach45       lmem read-only shared
resource Bach46       lmem read-only shared
resource Bach47       lmem read-only shared
# <<< Bilder
resource RuleCode     code read-only shared
resource PaintCode    code read-only shared
resource DrawCode     code read-only shared
resource SideCode     code read-only shared
resource MoveCode     code read-only shared
resource LogicCode    code read-only shared
resource HumanCode    code read-only shared
resource DatCode      code read-only shared

export SRContentClass
export SRFieldClass
