from itertools import combinations, combinations_with_replacement, product

def is_affine(S):
    return all(a ^ b ^ c in S for a, b, c in product(S, repeat=3))

def subsets_affine(n):
    return [s for m in range(1 << n)
            if is_affine(s := {i for i in range(n) if m >> i & 1})]

affine = subsets_affine(8)
checks = 0
for triple in combinations_with_replacement(affine, 3):
    union = set.union(set(), *triple)
    fibers = [{y:{x for x in (0,1) if 2*y+x in a} for y in range(4)} for a in triple]
    E = {y for d in fibers for y,f in d.items() if f}
    A = [{y for y,f in d.items() if len(f)==2} for d in fibers]
    A += [{y for y in range(4) if len(d[y])==len(e[y])==1 and d[y]!=e[y]}
          for d,e in combinations(fibers,2)]
    A = [a for a in A if a]
    assert len(A)<=3 and all(map(is_affine,A))
    assert E=={p//2 for p in union}
    assert set.union(set(),*A)=={y for y in range(4) if {2*y,2*y+1}<=union}
    checks+=2
assert len(affine)==52 and checks==49608
print(f'{checks} quantified one-bit checks passed. This is a diagnostic, not the proof.')
