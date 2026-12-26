/***********************************************************************
 *
 *  PROJEKT:   Steinreich 1.0 fuer FreeGEOS
 *  DATEI:     srasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  In diesen Schleifen steckt fast die ganze Rechenzeit beim
 *  Zusammensetzen der Bilder.
 *
 ***********************************************************************/

/* n Bytes ab d mit v fuellen; pair = v * 0x101 */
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
