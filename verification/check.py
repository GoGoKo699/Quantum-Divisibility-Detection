"""Finite checks on the endpoint witness and the likelihood tilt."""
from itertools import product, combinations
from math import prod, log, isclose, sqrt
def powers(s):
    return [frozenset(t) for i in range(len(s)+1) for t in combinations(s,i)]

def test(n,k):
    sets=list(combinations(range(n),k))
    k0=sets[0]
    nodes=list(product([-1,1],repeat=n))
    mu=[0.39+0.06*i for i in range(n)]
    def w(a,x):
        return -prod((mu[i]-x[i])/sqrt(1-mu[i]**2) for i in a)
    p=[prod((1+m*y)/2 for m,y in zip(mu,x)) for x in nodes]
    def ev(p,f):return sum(q*f(x) for q,x in zip(p,nodes))
    eta=1e-4
    r=[q*(1+eta*w(k0,x)) for q,x in zip(p,nodes)]
    assert min(r)>0 and abs(sum(r)-1)<1e-13
    for a in sets:
        assert abs(ev(r,lambda x:w(a,x))-(eta if a==k0 else 0))<1e-13
    witness=0.
    for s in powers(k0):
        v=ev(r,lambda x:prod(x[i] for i in s))
        if len(s)<k:assert abs(v-prod(mu[i] for i in s))<1e-13
        witness+=(-1)**len(s)*log(v)/2**k
    predicted=(-1)**k*log(1+(-1)**(k+1)*eta*prod(sqrt(1-mu[i]**2)/mu[i] for i in k0))/2**k
    assert witness<0 and isclose(witness,predicted,abs_tol=1e-13,rel_tol=0.)
    print(k, 'site witness',round(witness,8))

if __name__=='__main__':
    for k in range(2,6):test(6,k)
    print('All margins and likelihood scores agree.')
