# Minimum Spanning Tree Blitz — fast exact Kruskal solver.
# Pure Python 3.13, standard library only. Reads one graph from
# /input/<id>.in (or MAKEFUN_INPUT_DIR) and writes the exact MST total
# weight, or -1 when the graph is not connected, to /output/<id>.out.
# Weights are exact Python ints (answers pass 2**63); never floats.
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m == 0:
        return -1
    # Edges as (weight, u, v) tuples; zip over strided slices builds the
    # tuples in C, which beats a Python-level comprehension here.
    ws = nums[4::3]
    mw = max(ws)
    if mw <= 4096:
        # Counting sort by weight: the many-repeated-weights test has
        # weights 1..3 only, where a comparison sort wastes most of its
        # time. Buckets hold (u, v) pairs in input order.
        buckets = [[] for _ in range(mw + 1)]
        for w, u, v in zip(ws, nums[2::3], nums[3::3]):
            buckets[w].append((u, v))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, b in enumerate(buckets):
            for u, v in b:
                while parent[u] != u:
                    parent[u] = parent[parent[u]]
                    u = parent[u]
                ru = u
                while parent[v] != v:
                    parent[v] = parent[parent[v]]
                    v = parent[v]
                if ru != v:
                    if size[ru] < size[v]:
                        ru, v = v, ru
                    parent[v] = ru
                    size[ru] += size[v]
                    total += w
                    taken += 1
                    if taken == need:
                        return total
        return -1
    edges = sorted(zip(ws, nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if ru != v:
            if size[ru] < size[v]:
                ru, v = v, ru
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def _io_paths():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        return (os.path.join(in_dir, name),
                os.path.join(out_dir, name[:-3] + ".out"))
    return (None, None)


def main():
    in_path, out_path = _io_paths()
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        ans = solve(data)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(str(ans).encode() + b"\n")
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
