import math
from collections import deque
INF = float('inf')

def floyd_warshall(a):
    n = len(a)
    d = [r[:] for r in a]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] != INF and d[k][j] != INF:
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d

def path_cost(p, d, ret=True):
    c = sum(d[p[i]][p[i+1]] for i in range(len(p)-1))
    return c + d[p[-1]][p[0]] if ret else c

def held_karp(d, s=0):
    n = len(d)
    ALL = 1 << n
    dp, prev = {m: {} for m in range(ALL)}, {m: {} for m in range(ALL)}
    sm = 1 << s
    dp[sm][s] = 0
    for m in range(ALL):
        if not (m & sm): continue
        for u, cu in dp[m].items():
            for v in range(n):
                if not (m & (1 << v)):
                    nm, nc = m | (1 << v), cu + d[u][v]
                    if v not in dp[nm] or nc < dp[nm][v]:
                        dp[nm][v], prev[nm][v] = nc, u
    fm, bc, be = ALL-1, INF, None
    for v, c in dp[fm].items():
        t = c + d[v][s]
        if t < bc: bc, be = t, v
    if be is None: return [], INF
    p, m, c = [], fm, be
    while m != sm:
        p.append(c)
        c2 = prev[m][c]
        m ^= 1 << c
        c = c2
    p.append(s)
    p.reverse()
    return p, bc

def nearest_neighbor(d, s=0):
    n, u, p, c = len(d), set(range(len(d))), [s], s
    u.remove(s)
    while u:
        nxt = min(u, key=lambda x: d[c][x])
        p.append(nxt)
        u.remove(nxt)
        c = nxt
    return p

def two_opt(p, d, mi=1000):
    n, b, imp, it = len(p), p[:], True, 0
    while imp and it < mi:
        imp, it = False, it + 1
        for i in range(1, n-2):
            for j in range(i+1, n-1):
                dc = (d[b[i-1]][b[j]] + d[b[i]][b[j+1]]) - (d[b[i-1]][b[i]] + d[b[j]][b[j+1]])
                if dc < 0:
                    b[i:j+1] = reversed(b[i:j+1])
                    imp = True
                    break
            if imp: break
    return b

def nearest_neighbor_with_2opt(d, s=0):
    p = nearest_neighbor(d, s)
    o = two_opt(p, d)
    c = path_cost(o, d)
    return o, c

if __name__ == "__main__":
    road = [
        [0, 10, INF, 30, 100],
        [10, 0, 50, INF, INF],
        [INF, 50, 0, 20, 10],
        [30, INF, 20, 0, 60],
        [100, INF, 10, 60, 0]
    ]
    d = floyd_warshall(road)
    p, c = held_karp(d)
    print(f"Held-Karp: {p}, cost={c}")
    hp, hc = nearest_neighbor_with_2opt(d)
    print(f"Heuristic: {hp}, cost={hc}")
