from fractions import Fraction as F

def rref(A, b):
    n = len(A); m = len(A[0])
    M = [[F(A[i][j]) for j in range(m)] + [F(b[i])] for i in range(n)]
    r = 0; pivots = []
    for c in range(m):
        piv = next((i for i in range(r, n) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][k] - f * M[r][k] for k in range(m + 1)]
        pivots.append(c); r += 1
        if r == n: break
    return M, pivots

def det(A):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] for i in range(n)]
    d = F(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None: return F(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            M[i] = [M[i][k] - f * M[c][k] for k in range(n)]
    return d

for name, A, b in [
    ("578", [[2,7,3,1],[1,3,5,-2],[1,5,-9,8],[5,18,4,5]], [5,3,1,12]),
    ("580", [[4,-3,2,-1],[3,-2,1,-3],[2,-1,0,-5],[5,-3,1,-8]], [8,7,6,1]),
]:
    print("---", name, "det=", det(A))
    M, pv = rref(A, b)
    for row in M: print([str(v) for v in row], "  pivots", pv)
    # check inconsistency: row of zeros with nonzero rhs
    incons = any(all(row[j] == 0 for j in range(len(A[0]))) and row[-1] != 0 for row in M)
    print("inconsistent:", incons, "rank A:", len(pv))

print("262 det", det([[2,-5,4,3],[3,-4,7,5],[4,-9,8,5],[-3,2,-5,3]]))
print("264 det", det([[3,-5,-2,2],[-4,7,4,4],[4,-9,-3,7],[2,-6,-3,2]]))
