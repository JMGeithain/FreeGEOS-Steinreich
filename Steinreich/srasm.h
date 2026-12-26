/***********************************************************************
 *
 *  PROJEKT:   Steinreich 1.1 fuer FreeGEOS
 *  DATEI:     srasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  In diesen Schleifen steckt fast die ganze Rechenzeit beim
 *  Zusammensetzen der Bilder.
 *
 ***********************************************************************/

/* n Bytes ab d mit v fuellen; pair = v * 0x101 */
/* Register: es:di Ziel, ax Farbe doppelt, cx Zahl der Punkte.
 * Erst wortweise fuellen (shr cx,1; rep stosw), der Restbit-
 * Ueberschuss aus dem Schieben entscheidet ueber das letzte
 * Byte (adc cx,cx; rep stosb). */
extern void FillPair(byte *d, word pair, word n);
#pragma aux FillPair =          \
    "shr cx,1"                  \
    "rep stosw"                 \
    "adc cx,cx"                 \
    "rep stosb"                 \
    parm [es di] [ax] [cx]      \
    modify exact [cx di];

/* Tischtuch: n Punkte ab d aus der 256 Bytes langen Zeile tex, ab Spalte x;
 * am Ende der Zeile geht es vorn weiter. base = erste Farbe der Reihe.
 * n muss groesser als 0 sein. */
/* Register: es:di Ziel, dx:si Texturzeile, bx Spalte in der Zeile
 * (bl laeuft von selbst um, weil die Zeile 256 Bytes lang ist),
 * ah Grundfarbe, cx Punkte. ds wird gerettet und auf die Textur
 * gesetzt, weil lodsb-artige Zugriffe ds benutzen. */
extern void WoodRun(byte *d, const byte *tex, word x, byte base, word n);
#pragma aux WoodRun =           \
    "push ds"                   \
    "mov ds,dx"                 \
    "xor bh,bh"                 \
    "again: mov al,[bx+si]"     \
    "add al,ah"                 \
    "stosb"                     \
    "inc bl"                    \
    "dec cx"                    \
    "jnz again"                 \
    "pop ds"                    \
    parm [es di] [dx si] [bx] [ah] [cx] \
    modify exact [al bx cx di];

/* n Punkte ab d durch die Tabelle tab (256 Bytes) ersetzen, n > 0 */
extern void MapRun(byte *d, const byte *tab, word n);
#pragma aux MapRun =            \
    "push ds"                   \
    "mov ds,dx"                 \
    "again: mov al,es:[di]"     \
    "xlatb"                     \
    "stosb"                     \
    "dec cx"                    \
    "jnz again"                 \
    "pop ds"                    \
    parm [es di] [dx bx] [cx]   \
    modify exact [al cx di];

/* n Punkte eines Bildes nach d: 0 laesst den Untergrund stehen, 1 .. 7
 * dunkelt ihn ab oder hellt ihn auf (tab = SHADE(0)), sonst Farbe. n > 0 */
/* Der schwierigste Fall: Werte 1..7 dunkeln den Untergrund ab.
 * Dafuer muss kurz auf die Abdunkelungstabelle (in einem
 * anderen Segment) zugegriffen werden, ohne Bildzeiger (ds:si)
 * und Ziel zu verlieren - daher das Sichern von bx und ds in
 * der Schleife. 0 laesst den Punkt stehen (skip). */
extern void SpriteRun(byte *d, const byte *s, word n, const byte *tab);
#pragma aux SpriteRun =         \
    "push ds"                   \
    "mov ds,dx"                 \
    "mov dx,bx"                 \
    "mov bx,ax"                 \
    "again: lodsb"              \
    "cmp al,8"                  \
    "jae store"                 \
    "or al,al"                  \
    "jz skip"                   \
    "dec al"                    \
    "mov ah,al"                 \
    "mov al,es:[di]"            \
    "push bx"                   \
    "push ds"                   \
    "mov ds,dx"                 \
    "add bx,ax"                 \
    "mov al,[bx]"               \
    "pop ds"                    \
    "pop bx"                    \
    "store: stosb"              \
    "dec cx"                    \
    "jnz again"                 \
    "jmp done"                  \
    "skip: inc di"              \
    "dec cx"                    \
    "jnz again"                 \
    "done: pop ds"              \
    parm [es di] [dx si] [cx] [bx ax] \
    modify exact [ax bx cx dx si di];

/* n Vierergruppen ab d mit vier Tabellen umrechnen, die ab tab
 * hintereinander liegen: fuer das Raster aus 4 x 4 Punkten */
/* Vier Punkte, vier Tabellen: bh zaehlt die Zeile im 4x4-Raster
 * hoch und wird am Ende um 3 zurueckgesetzt, damit die naechste
 * Vierergruppe wieder mit der ersten Tabelle beginnt. Die
 * Tabellen liegen hintereinander, xlatb nimmt ds:bx als Basis. */
extern void MixRun(byte *d, const byte *tab, word n);
#pragma aux MixRun =            \
    "push ds"                   \
    "mov ds,dx"                 \
    "again: mov al,es:[di]"     \
    "xlatb"                     \
    "stosb"                     \
    "inc bh"                    \
    "mov al,es:[di]"            \
    "xlatb"                     \
    "stosb"                     \
    "inc bh"                    \
    "mov al,es:[di]"            \
    "xlatb"                     \
    "stosb"                     \
    "inc bh"                    \
    "mov al,es:[di]"            \
    "xlatb"                     \
    "stosb"                     \
    "sub bh,3"                  \
    "dec cx"                    \
    "jnz again"                 \
    "pop ds"                    \
    parm [es di] [dx bx] [cx]   \
    modify exact [al cx di];
