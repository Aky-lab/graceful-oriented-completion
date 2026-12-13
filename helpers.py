"""Tree decoding, rooted shape and augmenting paths for the finite checks."""
from collections import Counter
from math import factorial, prod


def decode(code):
    n = len(code)+2
    adj = [set() for _ in range(n)]
    counts = Counter(code)
    available = set(range(n))
    for parent in code:
        leaf = min(v for v in available if not counts[v])
        available.remove(leaf)
        adj[leaf].add(parent)
        adj[parent].add(leaf)
        counts[parent] -= 1
    a,b = available
    adj[a].add(b)
    adj[b].add(a)
    return adj


def root_info(adj,x,prev):
    children = [root_info(adj,v,x) for v in adj[x] if v!=prev]
    shape = tuple(sorted(c[0] for c in children))
    order = prod(c[1] for c in children)*prod(factorial(i) for i in Counter(shape).values())
    return shape,order


def perfect(G):
    assigned={}
    def augment(d,seen):
        for x in G[d]:
            if x not in seen:
                seen.add(x)
                if x not in assigned or augment(assigned[x],seen):
                    assigned[x]=d
                    return True
        return False
    if all(augment(d,set()) for d in G):
        return assigned
