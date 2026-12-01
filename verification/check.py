from itertools import product
from random import Random

# Coefficients in bits 0..k-1, RHS in bit k.
def normalize(rows, k):
    pivots = {}
    for b in rows:
        while (coeff := b & ((1 << k)-1)):
            j = coeff.bit_length() - 1
            if j in pivots:
                b ^= pivots[j]
            else:
                pivots[j] = b
                break
        else:
            if b:
                return None
    return list(pivots.values())

def separate(rows,k):
    pivot = next((b for b in rows if b & 1),0)
    return [(b ^ (pivot if b & 1 else 0)) >> 1 for b in rows if b != pivot], pivot >> 1, bool(pivot)

def fast(a,b,qs):
    k=len(qs)
    parts=[u for x in [a,b] if (u:=normalize(x,k)) is not None]
    for quant in reversed(qs):
        split=[separate(x,k) for x in parts]
        if quant=='E':
            nexts=[p for p,_,_ in split]
        elif len(split)==2 and all(f for _,_,f in split):
            (p,s,_),(q,t,_)=split
            nexts=[p+q+[s^t^(1<<(k-1))]]
        else:
            nexts=[p for p,_,f in split if not f]
        k-=1
        parts=[u for x in nexts if (u:=normalize(x,k)) is not None]
    return bool(parts)

def truth(rows,k,z):
    return all(((row & z).bit_count()%2)==(row>>k) for row in rows)

def direct(qs, pred, z=0):
    if not qs:
        return pred(z)
    a=direct(qs[1:],pred,z*2)
    b=direct(qs[1:],pred,z*2+1)
    return (a or b) if qs[0]=='E' else (a and b)

def exhaustive(n):
    from itertools import combinations
    systems={}
    rows=list(range(1,1<<(n+1)))
    for j in range(n+1):
        for a in combinations(rows,j):
            systems.setdefault(tuple(truth(a,n,z) for z in range(1<<n)),a)
    count=0
    for at,a in systems.items():
        for bt,b in systems.items():
            for q in product('EA', repeat=n):
                assert fast(a,b,q)==direct(q,lambda z:at[z] or bt[z]), (n,a,b,q)
                count+=1
    return count

count=sum(exhaustive(n) for n in range(4))
rng=Random(4751)
for _ in range(3000):
    n=rng.randrange(1,9)
    a,b=[[rng.randrange(1<<(n+1)) for _ in range(rng.randrange(n+3))] for _ in range(2)]
    qs=rng.choices('EA',k=n)
    assert fast(a,b,qs)==direct(qs,lambda z:truth(a,n,z) or truth(b,n,z))
print(count, "exhaustive cases and 3000 seeded cases matched.")
