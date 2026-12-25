/* Second implementation of the #1177 census (adversarial recount).
   Differences from census.c:
     * triples generated in reverse lexicographic order,
     * bridges by Tarjan lowlink,
     * cycle condition checked as: every Berge cycle has even length,
       enumerated directly as alternating vertex/hyperedge sequences.
   Prints the same table; run.sh diffs it against census.log.
*/
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static int n, E, edges[200][3], chosen[32], m;
static long long total_lin, oblig, by_m[32];

static int adj[64][64], deg_[64];
static void build(void) {
    memset(deg_, 0, sizeof deg_);
    for (int i = 0; i < m; i++)
        for (int j = 0; j < 3; j++) {
            int v = edges[chosen[i]][j];
            adj[v][deg_[v]++] = n + i;
            adj[n + i][deg_[n + i]++] = v;
        }
}
static int disc[64], low[64], timer_, is_bridge[64][64];
static void dfs_low(int u, int parent) {
    disc[u] = low[u] = ++timer_;
    for (int t = 0; t < deg_[u]; t++) {
        int w = adj[u][t];
        if (w == parent) continue;
        if (disc[w]) {
            if (disc[w] < low[u]) low[u] = disc[w];
        } else {
            dfs_low(w, u);
            if (low[w] < low[u]) low[u] = low[w];
            if (low[w] > disc[u]) is_bridge[u][w] = is_bridge[w][u] = 1;
        }
    }
}
static int bridge_ok(void) {
    memset(disc, 0, sizeof disc);
    memset(is_bridge, 0, sizeof is_bridge);
    timer_ = 0;
    for (int s = 0; s < n + m; s++) if (!disc[s]) dfs_low(s, -1);
    for (int i = 0; i < m; i++) {
        int ok = 0;
        for (int j = 0; j < 3; j++)
            if (is_bridge[n + i][edges[chosen[i]][j]]) ok = 1;
        if (!ok) return 0;
    }
    return 1;
}
/* Berge cycles: DFS over vertices, hyperedges used at most once.
   A cycle closing back to start after L hyperedges must have L even. */
static int berge_bad;
static void dfs_berge(int start, int cur, unsigned used, int len) {
    if (berge_bad) return;
    for (int i = 0; i < m; i++) {
        if (used & (1u << i)) continue;
        int *e = edges[chosen[i]];
        if (e[0] != cur && e[1] != cur && e[2] != cur) continue;
        for (int j = 0; j < 3; j++) {
            int w = e[j];
            if (w == cur) continue;
            if (w == start) {
                if (len + 1 >= 2 && ((len + 1) % 2 == 1)) berge_bad = 1;
            } else if (w > start) {
                dfs_berge(start, w, used | (1u << i), len + 1);
            }
            if (berge_bad) return;
        }
    }
}
static int berge_ok(void) {
    berge_bad = 0;
    for (int s = 0; s < n && !berge_bad; s++) dfs_berge(s, s, 0, 0);
    return !berge_bad;
}
static unsigned __int128 pairused;
static void rec(int idx) {
    if (idx == E) {
        total_lin++;
        build();
        if (bridge_ok() && berge_ok()) { oblig++; by_m[m]++; }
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
    for (n = 0; n <= nmax; n++) {
        E = 0;
        for (int a = n - 1; a >= 0; a--)
            for (int b = n - 1; b > a; b--)
                for (int c = n - 1; c > b; c--) {
                    edges[E][0] = a; edges[E][1] = b; edges[E][2] = c; E++;
                }
        total_lin = 0; oblig = 0; m = 0; pairused = 0;
        memset(by_m, 0, sizeof by_m);
        rec(0);
        printf("n=%d linear_labeled=%lld obligatory_labeled=%lld by_m:", n, total_lin, oblig);
        for (int i = 0; i < 32; i++) if (by_m[i]) printf(" m%d=%lld", i, by_m[i]);
        printf("\n"); fflush(stdout);
    }
    return 0;
}
