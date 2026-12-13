"""Check the leaf-move argument independently of the asymptotic construction."""
from itertools import product
from helpers import decode


def replay(adj, keep, targets):
    outside = set(range(len(adj))) - keep
    parents = dict(zip(sorted(outside), targets))
    tree = [row.copy() for row in adj]
    remaining = set(outside)
    while remaining:
        x = min(i for i in remaining if len(tree[i]) == 1)
        old, = tree[x]
        tree[old].remove(x)
        tree[x] = {parents[x]}
        tree[parents[x]].add(x)
        remaining.remove(x)
    assert all(tree[x] == {parents[x]} for x in outside)
    assert all(tree[x] & keep == adj[x] & keep for x in keep)


if __name__ == "__main__":
    assert __debug__
    count = 0
    for n in range(2, 7):
        for code in product(range(n), repeat=n-2):
            adj = decode(code)
            for mask in range(1, 1 << n):
                keep = {i for i in range(n) if mask >> i & 1}
                if len(keep) < 2:
                    continue
                if sum(len(adj[x] & keep) for x in keep) != 2*(len(keep)-1):
                    continue
                for targets in product(sorted(keep), repeat=n-len(keep)):
                    replay(adj, keep, targets)
                    count += 1
    print(count, "same-order reattachments checked")
