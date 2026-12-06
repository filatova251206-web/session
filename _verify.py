from fractions import Fraction as F

def pconst(c): return {0: F(c)}
def padd(p, q):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, F(0)) + v
    return {k: v for k, v in r.items() if v != 0}
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            r[k1 + k2] = r.get(k1 + k2, F(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}
def pneg(p): return {k: -v for k, v in p.items()}

def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    if n == 2:
        return padd(pmul(M[0][0], M[1][1]), pneg(pmul(M[0][1], M[1][0])))
    total = {}
    for j in range(n):
        minor = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = pmul(M[0][j], det(minor))
        if j % 2 == 1: term = pneg(term)
        total = padd(total, term)
    return total

def mconst(A): return [[pconst(A[i][j]) for j in range(len(A))] for i in range(len(A))]
def detval(A): 
    d = det(mconst(A)); return d.get(0, F(0))

def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]

def matpow(A, k):
    R = [[F(1 if i == j else 0) for j in range(len(A))] for i in range(len(A))]
    for _ in range(k): R = matmul(R, A)
    return R

def inv(A):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None: return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][k] - f * M[col][k] for k in range(2 * n)]
    return [row[n:] for row in M]

def solve(A, b):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None: return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][k] - f * M[col][k] for k in range(n + 1)]
    return [M[i][n] for i in range(n)]

def show(label, M):
    print(label, '=', M)

print("=== SECTION 1 ===")
show("464a", matmul([[2,1],[3,2]], [[1,-1],[1,1]]))
show("464c", matmul([[3,1,1],[2,1,2],[1,2,3]], [[1,1,-1],[2,-1,1],[1,0,1]]))
show("464d", matmul([[1,2,3],[2,4,6],[3,6,9]], [[-1,-2,-4],[-1,-2,-4],[1,2,4]]))
show("465a", matpow([[2,1,1],[3,1,0],[0,1,2]], 2))
show("465b", matpow([[2,1],[1,3]], 3))
A=[[1,2,1],[2,1,2],[1,2,3]]; B=[[4,1,1],[-4,2,0],[1,2,1]]
AB=matmul(A,B); BA=matmul(B,A)
show("468a AB", AB); show("468a BA", BA)
show("468a AB-BA", [[AB[i][j]-BA[i][j] for j in range(3)] for i in range(3)])
A=[[2,1,1],[3,1,2],[1,-1,0]]
A2=matpow(A,2)
show("470a A^2", A2)
show("470a f(A)=A^2-A-E", [[A2[i][j]-A[i][j]-(1 if i==j else 0) for j in range(3)] for i in range(3)])
show("506a", matmul([[2,1,1],[3,0,1]], [[3,1],[2,1],[1,0]]))

print("=== SECTION 3 ===")
print("127a det", detval([[2,3],[1,4]]))
print("127c det", detval([['sin','cos'],['-cos','sin']]) if False else "=1 (sin^2+cos^2)")
print("128a det", detval([[1,1,1],[-1,0,1],[-1,-1,0]]))
x = {1: F(1)}
# det 200 polynomial in x via poly matrix
X = {1: F(1)}
D200 = [[pmul(pconst(5),X), pconst(1), pconst(2), pconst(3)],
        [X, X, pconst(1), pconst(2)],
        [pconst(1), pconst(2), X, pconst(3)],
        [X, pconst(1), pconst(2), pmul(pconst(2),X)]]
print("200 poly", det(D200))
# 237 in a,b,c,d: use poly with 4 vars -> use symbol per var not supported. Do numeric-free not needed; we computed by hand. skip.

print("=== SECTION 4 ===")
print("163 det", detval([[13547,13647],[28423,28523]]))
print("257 det", detval([[1,1,1,1],[1,-1,1,1],[1,1,-1,1],[1,1,1,-1]]))
print("260 det", detval([[-3,9,3,6],[-5,8,2,7],[4,-5,-3,-2],[7,-8,-4,-5]]))
print("262 det", detval([[2,-5,4,3],[3,-4,7,5],[4,-9,8,5],[-3,2,-5,3]]))
print("264 det", detval([[3,-5,-2,2],[-4,7,4,4],[4,-9,-3,7],[2,-6,-3,2]]))

print("=== SECTION 5 systems ===")
print("554", solve([[2,2,-1,1],[4,3,-1,2],[8,5,-3,4],[3,3,-2,2]], [4,6,12,6]))
print("556", solve([[2,5,4,1],[1,3,2,1],[2,10,9,7],[3,8,9,2]], [20,11,40,37]))
print("5-3 constructed", solve([[1,2,3],[2,-1,1],[3,1,-2]], [14,3,-1]))
print("5-4 constructed", solve([[1,1,1],[2,-1,3],[1,2,-1]], [2,8,-1]))

print("=== SECTION 6 inverses ===")
show("836 inv", inv([[1,2],[3,4]]))
print("840 det", detval([[2,5,7],[6,3,4],[5,-2,-3]])); show("840 inv", inv([[2,5,7],[6,3,4],[5,-2,-3]]))
print("842 det", detval([[2,7,3],[3,9,4],[1,5,3]])); show("842 inv", inv([[2,7,3],[3,9,4],[1,5,3]]))
print("841 det", detval([[3,-4,5],[2,-3,1],[3,-5,-1]])); show("841 inv", inv([[3,-4,5],[2,-3,1],[3,-5,-1]]))
print("844 det", detval([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]))
show("844 inv", inv([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]))

print("=== SECTION 7 matrix equations ===")
show("861 X=A^-1 B", matmul(inv([[1,2],[3,4]]), [[3,5],[5,9]]))
A=[[2,-1,1],[7,-4,0],[5,-4,0]]; B=[[2,0,0],[0,6,2],[-1,0,4]]
print("863(2) det A", detval(A)); show("X=B A^-1", matmul(B, inv(A)))
A=[[3,-1],[5,-2]]; B=[[5,6],[7,8]]; C=[[14,16],[9,10]]
print("863 det A", detval(A), "det B", detval(B))
show("863 X=A^-1 C B^-1", matmul(matmul(inv(A), C), inv(B)))
print("867 det", detval([[2,-3],[4,-6]]), "(singular)")
print("7-5 system", solve([[2,7,3],[3,9,4],[2,5,3]], [8,11,4]))
print("7-6 system", solve([[1,2,3],[4,5,6],[7,1,2]], [-5,-11,4]))

print("=== SECTION 8 systems ===")
print("567", solve([[3,-2,-5,1],[2,-3,1,5],[1,2,0,-4],[1,-1,-4,9]], [3,-3,-3,22]))
print("578", solve([[2,7,3,1],[1,3,5,-2],[1,5,-9,8],[5,18,4,5]], [5,3,1,12]))
print("580", solve([[4,-3,2,-1],[3,-2,1,-3],[2,-1,0,-5],[5,-3,1,-8]], [8,7,6,1]))
print("8-4 constructed det", detval([[1,2,3,4],[2,-1,1,2],[1,1,-1,1],[3,1,2,-1]]))
print("8-4 constructed sol", solve([[1,2,3,4],[2,-1,1,2],[1,1,-1,1],[3,1,2,-1]], [10,4,2,5]))

print("=== SECTION 2 ===")
def invs(p):
    c=0
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: c+=1
    return c
print("130a", invs([1,3,4,7,8,2,6,9,5]))
print("130b", invs([2,1,7,9,8,6,3,5,4]))
print("131a i=8,k=3", invs([1,2,7,4,8,5,6,3,9]), " i=3,k=8", invs([1,2,7,4,3,5,6,8,9]))
