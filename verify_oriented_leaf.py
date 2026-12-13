"""Discrete checks for the oriented-edge leaf extension. Run with asserts enabled."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, permutations
from helpers import perfect, decode, root_info


def margins():
    for k in range(8,16):
        s=F(1,10**k)
        c=s**9
        p=s-10*s**5
        assert (1-s)/(1-4*s**5)<1-p
        assert 40*s**7+20*c<60*s**7
        assert 1300*s**7<p**3/8
        assert p*(1-2*p)*s**5>2002*s**7
        assert p*(1-2*p)*s**2/4>1064*s**5
        assert p*(1-p)-63*s**5>4*p/5
        assert p*(1-p)*(F(1,3)-2*s**2)-4*s**2>p/4
        assert s-4*p/5+s**2<p/4
    print('oriented margins passed')


def grid(M,c,J,K):
    w=2*(c*M//40)
    H=J//4
    W=M-1+J
    zset=[z for z in range(-(-c*M//2),(1-c)*M//2) if not J-w<=z<J+K]
    positions=Counter()
    deficits=Counter()
    for z in zset:
        for i in range(w):
            positions[z+i]+=1
            positions[M-1-z-i]+=1
            for j in range(w):
                deficits[2*z+i+j]+=1
    assert w>0
    assert not any(positions[x] for x in range(J,J+K))
    wins=[0,0]
    for h in range(K,(M+1)//2):
        if h<H and h<K+w:
            continue
        if h>=H and min(abs(h-y) for y in (J,2*J,M/2-J,M/2))<=4*K:
            continue
        assert deficits[h]*2==w*w
        d=M-1-h
        for a in range(c*M//10+1):
            assert positions[d+a]==w
        assert positions[W-d]==w
        wins[int(h>=H)]+=1
    assert min(wins)>0
    return wins


def blocks():
    # A translated contact crosses few blocks and a reflected one never does.
    for W,B in product([201,233,266], [4,7,9]):
        def block(x):
            return min(x,W-x)//B
        assert max(Counter(block(x) for x in range(W+1)).values())<=2*B
        assert all(block(x)==block(W-x) for x in range(W+1))
        for a in range(B):
            assert sum(block(x)!=block(x-a) for x in range(a+1,W))<=2*(a+1)*(W/B+2)
        for a in range(3*B+1,W):
            assert all(abs(2*x-W-a)<B for x in range(a+1,W) if block(x)==block(x-a))
    print('reflected blocks passed')


def test_embeddings():
    tests=valid=rescued=dual=0
    for n in range(2,8):
        reps={}
        for code in product(range(n),repeat=n-2):
            adj=decode(code)
            if 1 not in adj[0]:
                continue
            key=root_info(adj,0,1)[0],root_info(adj,1,0)[0]
            reps[key]=adj
        M=n+2
        J=2
        K=2
        W=M-1+J
        for adj in reps.values():
            edges=[(v,y) for v in range(n) for y in adj[v] if v<y]
            for labels in permutations([x for x in range(1,M) if not J<=x<J+K],n-2):
                old=(0,W)+labels
                used={abs(old[v]-old[y]) for v,y in edges}
                if len(used)!=n-1:
                    continue
                tests+=1
                X=set(range(M))-set(old)
                Y=set(range(M,W))&used
                D=set(range(1,M))-used
                assert len(D)==len(X)+len(Y)
                top={d for d in D if M-1-d<K}
                band={W-d for d in top}
                assert band<=X
                candidates=(X-band)|Y
                old_hosts=set(old)-{W}
                G={d:{x:h for x in candidates for h in (x-d,x+d) if h in old_hosts}
                   for d in D-top}
                mat=perfect(G)
                if mat is None:
                    continue
                valid+=1
                rescued+=int(bool(Y))
                dual+=int(min(len(adj[0]),len(adj[1]))>1)
                added=[(x,0) for x in range(M,W) if x not in Y]+[(x,W) for x in band]
                added+=[(x,G[d][x]) for x,d in mat.items()]
                assert len(added)==W+1-n and {x for x,y in added}==set(range(W+1))-set(old)
                assert all(y in old for x,y in added)
                assert used|{abs(x-y) for x,y in added}==set(range(1,W+1))
    print(tests,'injections,',valid,'matching successes,',rescued,'reuse a high label,',dual,'internal edge')
    assert (tests,valid,rescued,dual)==(20504,16734,5032,8004)


if __name__=='__main__':
    assert __debug__
    margins()
    blocks()
    print('F1 and F2 counts:',[grid(m,F(1,500),m//9,m//200) for m in (20000,20001,40000,40001)])
    test_embeddings()
