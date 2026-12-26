/* Laesst die Computergegner aus Steinreich/srregel.goh auf dem PC
 * gegeneinander spielen und zaehlt nach, ob dabei alles stimmt.
 *      gcc -O2 -w -o pruefe tools/pruefe_regel.c && ./pruefe 100
 * Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char byte; typedef unsigned short word; typedef short sword;
typedef unsigned int dword; typedef word Boolean;
#define TRUE 1
#define FALSE 0
#include "../Steinreich/srregel.goh"

static void fail(const char *s) { printf("FEHLER: %s\n", s); exit(1); }
static void show(void) { int i; for (i = 0; i < CELLS; i++) { byte c = sGame.board[i];
    if (c == NO_CARD) printf("  . "); else if (IS_BUG(c)) printf(" ** "); else printf("%2d%c ", NUM(c), "brgs"[COL(c)]);
    if (i % COLS == COLS - 1) puts(""); } }
/* jeder Stein genau einmal da, alle Reihen gueltig */
static void check(void) {
    byte seen[NUM_CARDS] = {0}; int i, k, n = 0;
#define S(c) do { if (seen[c]++) fail("Stein doppelt"); n++; } while (0)
    for (i = 0; i < sGame.pileN; i++) S(sGame.pile[i]);
    for (k = 0; k < sGame.num; k++) for (i = 0; i < sGame.handN[k]; i++) S(sGame.hand[k][i]);
    for (i = 0; i < CELLS; i++) if (sGame.board[i] != NO_CARD) S(sGame.board[i]);
    if (n != NUM_CARDS) fail("Zahl der Steine");
    ScanBoard(); if (!BoardOk()) { show(); fail("Reihe ungueltig"); }
}
static long rounds, turns, empty, plays[5], maxNodes, noroom, sumT;
static int round1(int np, const int *lv) {
    int p, i, t, guard; DealCards(); check(); rounds++;
    for (t = 0; ; t++) { int did = 0, r; p = sGame.cur; turns++;
        if (t > 2000) fail("Runde endet nicht");
        for (;;) {                                  /* ein Zug, Teil fuer Teil */
            word pts = BestHand(p, lv[p] != LV_EASY && sGame.handN[p] > 6);
            if (pts) { if (!sGame.out[p] && pts < FIRST_PTS) fail("Erstauslage zu klein");
                if (!ApplyPlan(p)) { noroom++; break; } sGame.out[p] = 1; did = 1; check(); continue; }
            if (!sGame.out[p]) break;
            if (!sGame.handN[p]) break;
            SearchReset(); for (guard = 0; (r = SearchTable(p, lv[p])) == S_MORE; guard++) if (guard > 5000) fail("Suche endet nicht");
            sumT += guard + 1; if (guard > maxNodes) maxNodes = guard;
            if (r == S_NONE) break;
            plays[scStage]++; if (!ApplyPlan(p)) { noroom++; break; } did = 1; check();
        }
        if (!sGame.handN[p]) break;
        if (did) sGame.passes = 0;
        else if (sGame.pileN && sGame.handN[p] < MAX_HAND) { sGame.hand[p][sGame.handN[p]++] = sGame.pile[--sGame.pileN]; sGame.passes = 0; }
        else if (++sGame.passes >= np) { empty++; break; }
        sGame.cur = (p + 1) % np;
    }
    ScoreRound(); return sGame.winner;
}
static void values(void) {                          /* einzelne Reihen nachrechnen */
#define T(n, c) (byte) (((n) - 1) * 8 + (c) * 2)
    byte a[] = {T(5,0),T(6,0),T(7,0)}, b[] = {T(5,0),T(5,1),T(5,3)}, c[] = {T(12,2),T(13,2),104}, d[] = {104,T(12,2),T(13,2)};
    byte e[] = {T(5,0),T(5,0)+1,T(5,1)}, f[] = {T(9,1),104,T(7,1)}, g[] = {T(3,0),105,T(3,2),104}, h[] = {T(1,0),T(13,0),T(12,0)};
    if (MeldValue(a,3) != 18 || MeldValue(b,3) != 15 || MeldValue(c,3) || MeldValue(d,3) != 36 || MeldValue(e,3) || MeldValue(g,4) != 12 || MeldValue(h,3)) fail("MeldValue");
    Normalize(c,3); if (c[0] != 104) fail("Ordnen 1"); Normalize(f,3); if (MeldValue(f,3) != 24 || f[1] != 104) fail("Ordnen 2");
}
int main(int argc, char **argv) {
    int games = argc > 1 ? atoi(argv[1]) : 100, np, l, g, i; values();
    for (np = 2; np <= 4; np++) for (l = 0; l < 3; l++) { int lv[4] = {l,l,l,l};
        rounds = turns = empty = maxNodes = noroom = sumT = 0; memset(plays, 0, sizeof plays);
        for (g = 0; g < games; g++) { memset(&sGame, 0, sizeof sGame); sGame.num = np; sSeed = g * 7919 + 1; sGame.cur = Rnd(np); round1(np, lv); }
        printf("%d Spieler, Staerke %d: %.1f Zuege je Runde, %ld-mal Beutel leer, kein Platz %ld, Suche hoechstens %ld Schritte; Stufen %ld %ld %ld %ld %ld\n",
               np, l, (double) turns / rounds, empty, noroom, maxNodes, plays[0], plays[1], plays[2], plays[3], plays[4]); }
    for (l = 1; l < 3; l++) { int win = 0; for (g = 0; g < games; g++) { int lv[4]; lv[g&1] = l; lv[!(g&1)] = l - 1;
            memset(&sGame, 0, sizeof sGame); sGame.num = 2; sSeed = g * 31337 + 5; sGame.cur = Rnd(2); win += round1(2, lv) == (g&1); }
        printf("Staerke %d schlaegt %d in %d von %d\n", l, l - 1, win, games); }
    show(); puts("Alles in Ordnung."); return 0;
}
