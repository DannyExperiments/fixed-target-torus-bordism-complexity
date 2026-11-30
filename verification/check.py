"""First homology of a polygonal presentation for a punctured surface times tori."""
from itertools import combinations
def gf2_rank(rows):
    pivots={}
    for row in rows:
        while row:
            bit=row.bit_length()-1
            if bit not in pivots:
                pivots[bit]=row
                break
            row^=pivots[bit]
    return len(pivots)
for g in range(1,10):
    for n in range(2,8):
        # One 0-cell; 2g handle loops, the boundary loop and n-1 torus loops.
        # Surface word = product of commutators times the inverse boundary loop.
        word=[v for i in range(g) for v in (2*i,2*i+1,2*i,2*i+1)]+[2*g]
        loops=2*g+n
        words=[word]+[[i,j,i,j] for i in range(2*g+1) for j in range(2*g+1,loops)]
        words += [[i,j,i,j] for i,j in combinations(range(2*g+1,loops),2)]
        rows=[]
        for w in words:
            boundary=0
            for edge in w: boundary^=1<<edge
            rows.append(boundary)
        assert loops-gf2_rank(rows)==2*g+n-1
print("54 product presentations: mod-two first Betti number equals 2g+n-1.")
