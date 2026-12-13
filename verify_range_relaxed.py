"""Finite tests for the short range proof. No asymptotic claims in the tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import exp, prod


def grid(N,c):
    zs=range(-(-c*N//2), (1-c)*N//2)
    w=2*(c*N//40)
    assert w>0
    labels=Counter()
    diffs=Counter()
    for z in zs:
        for i in range(w):
            x=z+i
            labels[x]+=1
            labels[N-1-x]+=1
            for j in range(w):
                d=N-1-2*z-i-j
                diffs[d]+=1
    assert min(labels)>c*N/10 and min(diffs)>c*N/10
    assert 2*len(zs)>=(1-2*c)*N-4>=(1-3*c)*N
    assert max(labels.values())<=w
    assert max(diffs.values())*2<=w*w
    return sum(diffs.values())


def budgets():
    checks=0
    for epsilon in [F(1,2),F(1,7),F(1,100),F(1,1000)]:
        c=rho=epsilon/100
        for n in [500,511,10000]:
            N=-(-(1+epsilon)*n//1)
            u=1/((1-3*c)*N)
            for f in [0,1,n//2,n-2,n-1,n]:
                hot=f*u/(1-rho)**2
                assert 0<=hot<1
                assert hot*(1-rho)**2==f*u
                assert (1-hot)*(1-rho)>(n-f)*u
                checks+=1
    print(checks,'single and grouped token budgets')


def check_round():
    # Enumerate 0,1,>=2 outcomes for a small hypergraph with intersecting
    # triples, unequal edge sizes and positive dummy masses.
    real=[(0,1,2),(0,3),(1,3),(2,3),(0,),(1,2)]
    weights=[.16,.22,.11,.08,.28,.21]
    obj=[2.,5.,1.,3.,1.,2.]
    vertices=range(4)
    edges=real+[(v,) for v in vertices]
    weights+=[1-sum(w for e,w in zip(real,weights) if v in e) for v in vertices]
    assert min(weights)>0
    val=sum(w*z for w,z in zip(weights,obj))
    touch=[[j for j,g in enumerate(edges) if set(e)&set(g)] for e in real]
    for t in (.05,.3):
        probs=[]
        for weight in weights:
            p0=exp(-weight*t)
            probs.append([p0,p0*t*weight,1-p0-p0*t*weight])
        gained=survived=0.
        cond=[0.]*4
        for counts in product(range(3),repeat=len(edges)):
            probability=prod(p[i] for p,i in zip(probs,counts))
            for j,e in enumerate(real):
                hits=sum(counts[i] for i in touch[j])
                if hits==1 and counts[j]==1:
                    gained+=probability*obj[j]
                if hits==0:
                    w=weights[j]*exp(t*(len(e)-1))
                    survived+=probability*obj[j]*w
                    for v in e:
                        cond[v]+=probability*w*exp(t)
        assert gained>=t*exp(-3*t)*val-1e-10
        assert survived>=exp(-t)*val-1e-10
        pair=max(sum(w for e,w in zip(edges,weights) if a in e and b in e)
                 for a,b in combinations(vertices,2))
        assert max(cond)<=exp(3*t*pair)+1e-10
        for j,e in enumerate(real):
            incident=sum(weights[i] for i in touch[j])
            assert len(e)-len(e)*(len(e)-1)*pair/2<=incident+1e-10<=len(e)+1e-8
    print(2*3**len(edges),'Poisson event patterns')


if __name__=='__main__':
    assert __debug__
    # The test densities enlarge the jitter widths so that the offset
    # products can be enumerated on short intervals.
    print(sum(grid(n,c) for n in (1000,1001,2048,2049)
              for c in (F(1,10),F(1,20),F(1,25))),'discrete offset triples')
    budgets()
    check_round()
