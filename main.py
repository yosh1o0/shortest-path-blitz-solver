"""Single-source shortest path answers (Python 3.13, standard library
only, no network).

Standard input holds one case, or several back to back: a line with
N, M and Q, then M lines u v w for a directed edge from u to v of
non-negative integer weight w, then Q lines s t. For every query the
program writes one line with the exact minimum total weight from s to
t, or -1 when t is unreachable.

Node ids may be 0-based or 1-based; the case is normalised by the
smallest id present, which relabels every node uniformly and so keeps
every answer exact. Queries sharing a source share one Dijkstra run,
and a run stops as soon as every target for that source is settled."""

import sys
from heapq import heappush, heappop

INF = 1 << 62  # larger than any reachable total weight


def dijkstra(adj, src, targets):
    dist = {src: 0}
    want = set(targets)
    found = {}
    heap = [(0, src)]
    while heap and want:
        d, u = heappop(heap)
        if d != dist.get(u):
            continue
        if u in want:
            found[u] = d
            want.discard(u)
            if not want:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                heappush(heap, (nd, v))
    return found


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    pos = 0
    total = len(data)
    while pos < total:
        n, m, q = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        edges = []
        ids = []
        for _ in range(m):
            u, v, w = data[pos], data[pos + 1], data[pos + 2]
            pos += 3
            edges.append((u, v, w))
            ids.append(u)
            ids.append(v)
        queries = []
        for _ in range(q):
            s, t = data[pos], data[pos + 1]
            pos += 2
            queries.append((s, t))
            ids.append(s)
            ids.append(t)
        base = 0 if (ids and min(ids) == 0) else 1
        adj = [[] for _ in range(n + 1)]
        for u, v, w in edges:
            adj[u - base].append((v - base, w))
        by_source = {}
        for idx, (s, t) in enumerate(queries):
            by_source.setdefault(s - base, []).append((idx, t - base))
        answers = [-1] * q
        for s, lst in by_source.items():
            found = dijkstra(adj, s, [t for _, t in lst])
            for idx, t in lst:
                if t in found:
                    answers[idx] = found[t]
        out.extend(str(a) for a in answers)
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
