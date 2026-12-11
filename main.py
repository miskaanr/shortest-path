#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
For each query (s, t): least total weight of a directed path s -> t,
or -1 if unreachable. Exact integers, zero weights and parallel edges
supported. Dijkstra (heapq) once per distinct source, stopping as soon
as all of that source's targets are settled.
"""
import sys
import heapq


def main():
    import os
    in_dir = "/input"
    out_dir = "/output"
    in_files = os.listdir(in_dir)
    in_path = os.path.join(in_dir, in_files[0])
    case_id = os.path.splitext(in_files[0])[0]
    out_path = os.path.join(out_dir, case_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        open(out_path, "w").close()
        return
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it); v = next(it); w = next(it)
        adj[u].append((v, w))

    queries = []
    for _ in range(q):
        s = next(it); t = next(it)
        queries.append((s, t))

    ans = [-1] * q
    # Group query indices by source. A target node maps to the list of
    # query indices asking for it (revised: flat per-node lists instead
    # of a dict lookup on every heap pop).
    by_src = {}
    for qi, (s, t) in enumerate(queries):
        if s == t:
            ans[qi] = 0
        else:
            by_src.setdefault(s, []).append((qi, t))

    INF = float("inf")
    for s, qlist in by_src.items():
        tqs = [None] * n
        remaining = 0
        for qi, t in qlist:
            if tqs[t] is None:
                tqs[t] = [qi]
                remaining += 1
            else:
                tqs[t].append(qi)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        heappop = heapq.heappop
        heappush = heapq.heappush
        adj_local = adj
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            tq = tqs[u]
            if tq is not None:
                for qi in tq:
                    ans[qi] = d
                tqs[u] = None
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    with open(out_path, "w") as f:
        f.write("\n".join(str(a) for a in ans))
        f.write("\n")


if __name__ == "__main__":
    main()
