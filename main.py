import os
import sys


def alpha_clique(mask, comp, best):
    # Maximum clique in the complement graph (= maximum independent set
    # in the original): bitmask branch and bound (BBMC style) with a
    # greedy colouring bound.  `mask` holds the candidate vertices and
    # `comp[v]` is the complement adjacency bitmask of v.  Returns
    # max(best, clique size); `best` is a greedy incumbent to beat.
    def expand(depth, cand):
        nonlocal best
        # Greedy colouring of the complement graph: vertices sharing a
        # colour form a clique in the original, so a clique in the
        # complement meets each colour class at most once and the
        # colour number bounds what this branch can still add.
        order = []
        colours = []
        oappend = order.append
        cappend = colours.append
        colour = 0
        rest = cand
        while rest:
            colour += 1
            avail = rest
            while avail:
                bit = avail & -avail
                v = bit.bit_length() - 1
                oappend(v)
                cappend(colour)
                rest &= ~bit
                avail &= ~bit
                avail &= ~comp[v]
        for i in range(len(order) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = order[i]
            sub = cand & comp[v]
            if sub:
                expand(depth + 1, sub)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~(1 << v)

    expand(0, mask)
    return best


def cover_size(n, adj):
    # Vertices with no edges are never in a minimum cover.
    alive = 0
    deg = [0] * n
    for v in range(n):
        a = adj[v]
        if a:
            alive |= 1 << v
            deg[v] = a.bit_count()
    active = alive.bit_count()
    if not alive:
        return 0

    # Kernel peel: a vertex of degree <= 1 can always join a maximum
    # independent set (take the leaf, drop it and its only neighbour).
    alpha = 0
    stack = [v for v in range(n) if alive >> v & 1 and deg[v] <= 1]
    queued = [False] * n
    for v in stack:
        queued[v] = True
    while stack:
        v = stack.pop()
        if not (alive >> v) & 1 or deg[v] > 1:
            continue
        alpha += 1
        nbrs = adj[v] & alive
        removed = nbrs | (1 << v)
        alive &= ~removed
        if not alive:
            break
        # Refresh degrees of vertices that lost a neighbour.
        touched = 0
        r = removed
        while r:
            b = r & -r
            touched |= adj[b.bit_length() - 1]
            r ^= b
        touched &= alive
        while touched:
            b = touched & -touched
            w = b.bit_length() - 1
            touched ^= b
            deg[w] -= (adj[w] & removed).bit_count()
            if deg[w] <= 1 and not queued[w]:
                queued[w] = True
                stack.append(w)

    # Solve each remaining connected component on its own.
    while alive:
        seed = alive & -alive
        comp_mask = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            frontier = nxt & alive & ~comp_mask
            comp_mask |= frontier
        alive &= ~comp_mask
        verts = []
        m = comp_mask
        while m:
            b = m & -m
            verts.append(b.bit_length() - 1)
            m ^= b
        k = len(verts)
        if k == 1:
            alpha += 1
            continue
        # Complement adjacency inside this component.
        comp = [0] * n
        edge2 = 0
        for v in verts:
            inside = adj[v] & comp_mask
            edge2 += inside.bit_count()
            comp[v] = comp_mask & ~inside & ~(1 << v)
        if edge2 == k * (k - 1):
            alpha += 1  # a clique: independent set of size one
            continue
        # Greedy independent set (fewest neighbours first) as the
        # incumbent the clique search has to beat.
        greedy = 0
        rest = comp_mask
        order = sorted(verts, key=lambda v: deg[v])
        for v in order:
            if (rest >> v) & 1:
                greedy += 1
                rest &= ~(adj[v] | (1 << v))
                if not rest:
                    break
        alpha += alpha_clique(comp_mask, comp, greedy)
    return active - alpha


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        end = pos + 2 * m
        while pos < end:
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(cover_size(n, adj)))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        result = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "wb") as fh:
            fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
