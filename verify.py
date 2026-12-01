"""Corroborative checks for the worst-task adaptation theorem (not a proof)."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log2, ceil, sqrt, comb
from random import Random
rng = Random(20261201)
# Exact independent enumeration of likelihood ratio second moments.
count = 0
for n in range(1, 11):
    for d in [F(1, 100), F(1, 32), F(1, 8), F(1, 4)]:
        r = sum((F(1, 2)**n * ((1+2*d)**sum(y)*(1-2*d)**(n-sum(y)))**2 for y in product((0,1),repeat=n)),F(0))
        assert r == (1+4*d*d)**n
        count += 1
print('Exact likelihood-ratio enumerations:', count)
# Deterministic cumulative loss and exact distribution summation for batch risks.
paths = models = 0
maxerr = 0.
for _ in range(60):
    k=rng.randrange(1,8); p=F(rng.randrange(1,10),10); fs=[rng.random() for _ in range(4)]; alpha=10**(-rng.uniform(.31,4)); w=[1-alpha,alpha*4/7,alpha*2/7,alpha/7]; expected=0.
    for ys in product((0,1),repeat=k):
        ww=w.copy(); loss=0.; forecasts=[]; expert=[0.]*4
        for y in ys:
            z=sum(t*f for t,f in zip(ww,fs)); forecasts.append(z); loss+=(z-y)**2
            expert=[a+(f-y)**2 for a,f in zip(expert,fs)]
            ww=[t*exp(-.5*(f-y)**2) for t,f in zip(ww,fs)]; total=sum(ww); ww=[t/total for t in ww]
        for i in range(4):
            assert loss <= expert[i]+2*log(1/w[i])+1e-11
        expected+=float(p**sum(ys)*(1-p)**(k-sum(ys)))*(sum(forecasts)/k-float(p))**2
        paths+=1
    for i in range(4):
        bound=(fs[i]-float(p))**2+2*log(1/w[i])/k
        assert expected<=bound+1e-11
        maxerr=max(maxerr,expected-bound)
    models+=1
print('Aggregation paths:',paths,'; fully summed batch-risk cases:',models)
# Grid and rate checks: no claim of sharp numerical constants.
cases=0
for _ in range(10000):
    n=rng.randrange(2,100000); L=max(0.,rng.uniform(-10,100)); k=(n+1)//2
    # a=exp(-L/3)/n when L>0, else >=1/n; use a=1/n for L=0.
    a=exp(-L/3)/n; alpha=min(.5,k*a)
    assert -2*log(1-alpha)/k <= 4*a+1e-14
    assert log(1/alpha) <= log(2)+L/3+1e-12
    V=2*rng.random(); tau=rng.random(); q=min(V*V,(V/n)**(2/3)); s=max(0,ceil(log2(max(1.,V*sqrt(n)))))
    vs=min(2,2**s/sqrt(n)); qs=min(vs*vs,(vs/n)**(2/3))
    assert vs+1e-12>=V and qs<=2*(q+1/n)+1e-12
    assert (s+1)*log(2)<=3*(1+n*q)+1e-12
    phi=a+min(tau*tau,1/n)+min(tau*tau,q)
    assert a+min(tau*tau,(1+L)/n+q) <= (1+L)*phi+1e-12
    assert a+tau*tau <= n*phi+1e-12
    d=min(n,L); delta2=d/(48*n)
    if d>0:
        assert (d/(384*n))*exp(-L/3+d/12) <= delta2/8+1e-15
        assert delta2<1/16
    cases+=1
print('Rate, grid, prior-weight and lower-bound algebra cases:',cases)
print('All checks passed.')
