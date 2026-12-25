/* Erdős #1177 finite census.
   Enumerates every linear triple system on labelled vertices {0..n-1},
   n <= 9, by backtracking over triples in lexicographic order with
   pair-disjointness pruning, and tests the Li/Petkov criterion exactly:
     (i) linear (by construction),
     (ii) every hyperedge-node of the Levi graph is incident with a bridge,
     (iii) every cycle of the Levi graph has length divisible by 4
           (equivalently every Berge cycle has even length).
   Bridge test: BFS with the candidate Levi edge removed.
   Cycle test: explicit enumeration of simple cycles.
   Output: table by (n, m=#hyperedges); for n<=8 also dumps every
   obligatory labelled system to systems.txt (one per line: n m edges...).
*/
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static int n, E, edges[200][3], chosen[32], m;
static long long total_lin, oblig, by_m[32];
static FILE *dump;

static int adj[64][64], deg_[64];
static void build(void) {
    memset(deg_, 0, sizeof deg_);
    for (int i = 0; i < m; i++) {
        int e = chosen[i];
        for (int j = 0; j < 3; j++) {
            int v = edges[e][j];
            adj[v][deg_[v]++] = n + i;
            adj[n + i][deg_[n + i]++] = v;
        }
    }
}
static int bridge_ok(void) {
    for (int i = 0; i < m; i++) {
        int en = n + i, ok = 0;
        for (int j = 0; j < 3 && !ok; j++) {
            int v = edges[chosen[i]][j];
            int seen[64] = {0}, q[64], qh = 0, qt = 0;
            seen[en] = 1; q[qt++] = en;
            while (qh < qt) {
                int x = q[qh++];
                for (int t = 0; t < deg_[x]; t++) {
                    int y = adj[x][t];
                    if ((x == en && y == v) || (x == v && y == en)) continue;
                    if (!seen[y]) { seen[y] = 1; q[qt++] = y; }
                }
            }
            if (!seen[v]) ok = 1;
        }
        if (!ok) return 0;
    }
    return 1;
}
static int cyc_bad;
static void dfs_cyc(int s, int x, int parent, int len, int *seen) {
    if (cyc_bad) return;
    for (int t = 0; t < deg_[x]; t++) {
        int y = adj[x][t];
        if (y == parent) continue;
        if (y == s) { if (len >= 3 && ((len + 1) % 4 != 0)) cyc_bad = 1; continue; }
        if (y < s || seen[y]) continue;
        seen[y] = 1; dfs_cyc(s, y, x, len + 1, seen); seen[y] = 0;
        if (cyc_bad) return;
    }
}
static int cycles_ok(void) {
    cyc_bad = 0;
    for (int s = 0; s < n + m && !cyc_bad; s++) {
        int seen[64] = {0}; seen[s] = 1;
        dfs_cyc(s, s, -1, 0, seen);
    }
    return !cyc_bad;
}
static unsigned __int128 pairused;
static void rec(int idx) {
    if (idx == E) {
        total_lin++;
        build();
        if (bridge_ok() && cycles_ok()) {
            oblig++; by_m[m]++;
            if (dump && n <= 8) {
                fprintf(dump, "%d %d", n, m);
                for (int i = 0; i < m; i++) {
                    int e = chosen[i];
                    fprintf(dump, " %d%d%d", edges[e][0], edges[e][1], edges[e][2]);
                }
                fprintf(dump, "\n");
            }
        }
        return;
    }
    rec(idx + 1);
    int a = edges[idx][0], b = edges[idx][1], c = edges[idx][2];
    unsigned __int128 pm = ((unsigned __int128)1 << (a * n + b)) |
                           ((unsigned __int128)1 << (a * n + c)) |
                           ((unsigned __int128)1 << (b * n + c));
    if (!(pairused & pm)) {
        pairused |= pm; chosen[m++] = idx;
        rec(idx + 1);
        m--; pairused &= ~pm;
    }
}
int main(int argc, char **argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 9;
    dump = fopen("systems.txt", "w");
    if (!dump) { perror("systems.txt"); return 1; }
    for (n = 0; n <= nmax; n++) {
        E = 0;
        for (int a = 0; a < n; a++)
            for (int b = a + 1; b < n; b++)
                for (int c = b + 1; c < n; c++) {
                    edges[E][0] = a; edges[E][1] = b; edges[E][2] = c; E++;
                }
        total_lin = 0; oblig = 0; m = 0; pairused = 0;
        memset(by_m, 0, sizeof by_m);
        rec(0);
        printf("n=%d linear_labeled=%lld obligatory_labeled=%lld by_m:", n, total_lin, oblig);
        for (int i = 0; i < 32; i++) if (by_m[i]) printf(" m%d=%lld", i, by_m[i]);
        printf("\n"); fflush(stdout);
    }
    fclose(dump);
    return 0;
}
