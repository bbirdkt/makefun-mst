import os, glob, heapq
def locate():
    inp = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    files = sorted(glob.glob(os.path.join(inp, '*.in')))
    if files: return files[0], os.path.join(out, os.path.basename(files[0])[:-3] + '.out')
    return '/input/input.in', '/output/input.out'
def main():
    path, outpath = locate()
    with open(path, 'rb') as f: nums = map(int, f.read().split())
    it = iter(nums)
    T = next(it)
    ans = []
    for _ in range(T):
        N = next(it); M = next(it)
        edges = []
        for _e in range(M):
            u = next(it); v = next(it); w = next(it)
            if u != v: edges.append((w, u, v))
        if N == 1: ans.append('0'); continue
        edges.sort()
        parent = list(range(N)); rank = [0] * N
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x
        total = 0; taken = 0
        for w, u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv: continue
            if rank[ru] < rank[rv]: ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]: rank[ru] += 1
            total += w; taken += 1
            if taken == N - 1: break
        ans.append(str(total if taken == N - 1 else -1))
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, 'w', encoding='utf-8', newline='\n') as f: f.write('\n'.join(ans) + ('\n' if ans else ''))
if __name__ == '__main__': main()
