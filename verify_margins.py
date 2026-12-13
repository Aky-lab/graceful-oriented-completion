from fractions import Fraction as Q
assert __debug__
for j in range(8,101):
    s=Q(1,10**j)
    p=s-10*s**5
    assert p*(1-2*p)*s**5-2002*s**7>s**6/2
    assert p*(1-2*p)*s**2/4-1064*s**5>s**3/8
    assert p*(1-p)-63*s**5>Q(9,10)*p
    assert p*(1-p)*(Q(1,3)-2*s**2)-4*s**2>Q(3,10)*p
    assert p/20>s**6/5
    assert (s+s*s)/(1-s)<2*s
print("93 rational parameter checks passed")
