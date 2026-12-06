from fractions import Fraction as F

def matmul(A,B):
    n=len(A); m=len(B[0]); k=len(B)
    return [[sum(A[i][t]*B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

def det(A):
    A=[[F(x) for x in row] for row in A]
    n=len(A); d=F(1)
    for c in range(n):
        p=None
        for r in range(c,n):
            if A[r][c]!=0: p=r;break
        if p is None: return F(0)
        if p!=c:
            A[c],A[p]=A[p],A[c]; d=-d
        d*=A[c][c]
        inv=A[c][c]
        for r in range(c+1,n):
            f=A[r][c]/inv
            for j in range(c,n):
                A[r][j]-=f*A[c][j]
    return d

def inv(A):
    n=len(A)
    M=[[F(A[i][j]) for j in range(n)]+[F(1 if i==j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=None
        for r in range(c,n):
            if M[r][c]!=0: p=r;break
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        pv=M[c][c]
        M[c]=[x/pv for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]
                M[r]=[M[r][j]-f*M[c][j] for j in range(2*n)]
    return [row[n:] for row in M]

def solve(A,b):
    n=len(A)
    M=[[F(A[i][j]) for j in range(n)]+[F(b[i])] for i in range(n)]
    for c in range(n):
        p=None
        for r in range(c,n):
            if M[r][c]!=0: p=r;break
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[M[r][j]-f*M[c][j] for j in range(n+1)]
    return [M[i][n] for i in range(n)]

def show(M):
    if M is None: return "None"
    return "[" + "; ".join(", ".join(str(x) for x in row) for row in M) + "]"

print("=== S1 ===")
print("1 AB", show(matmul([[2,1],[3,2]],[[1,-1],[1,1]])))
print("2 AB", show(matmul([[3,1,1],[2,1,2],[1,2,3]],[[1,1,-1],[2,-1,1],[1,0,1]])))
print("3 AB", show(matmul([[1,2,3],[2,4,6],[3,6,9]],[[-1,-2,-4],[-1,-2,-4],[1,2,4]])))
print("4 A2", show(matmul([[2,1,1],[3,1,0],[0,1,2]],[[2,1,1],[3,1,0],[0,1,2]])))
A=[[2,1],[1,3]]; A3=matmul(matmul(A,A),A); print("5 A3", show(A3))
Am=[[1,2,1],[2,1,2],[1,2,3]]; Bm=[[4,1,1],[-4,2,0],[1,2,1]]
AB=matmul(Am,Bm); BA=matmul(Bm,Am)
print("6 AB-BA", show([[AB[i][j]-BA[i][j] for j in range(3)] for i in range(3)]))
Am=[[2,1,1],[3,1,2],[1,-1,0]]
A2=matmul(Am,Am); I=[[1,0,0],[0,1,0],[0,0,1]]
fA=[[A2[i][j]-Am[i][j]-I[i][j] for j in range(3)] for i in range(3)]
print("7 f(A)", show(fA))
print("8 AB", show(matmul([[2,1,1],[3,0,1]],[[3,1],[2,1],[1,0]])))

print("=== S3 dets ===")
print("9 |1 1 1;-1 0 1;-1 -1 0|=", det([[1,1,1],[-1,0,1],[-1,-1,0]]))
print("s4:")
print("163", det([[13547,13647],[28423,28523]]))
print("155", det([[2,0,4],[5,2,7],[2,5,5]]))
print("237 cof a", det([[4,4,-3],[2,3,-2],[4,5,-4]]))   # -M12
print("237 cof b", det([[5,2,-1],[2,3,-2],[4,5,-4]]))   # M22
print("237 cof c", det([[5,2,-1],[4,4,-3],[4,5,-4]]))   # -M32
print("237 cof d", det([[5,2,-1],[4,4,-3],[2,3,-2]]))   # M42
print("257", det([[1,1,1,1],[1,-1,1,1],[1,1,-1,1],[1,1,1,-1]]))
print("260", det([[-3,9,3,6],[-5,8,2,7],[4,-5,-3,-2],[7,-8,-4,-5]]))
print("262", det([[2,-5,4,3],[3,-4,7,5],[4,-9,8,5],[-3,2,-5,3]]))
print("264", det([[3,-5,-2,2],[-4,7,4,4],[4,-9,-3,7],[2,-6,-3,2]]))

print("=== S5 systems ===")
print("554", solve([[2,2,-1,1],[4,3,-1,2],[8,5,-3,4],[3,3,-2,2]],[4,6,12,6]))
print("556", solve([[2,5,4,1],[1,3,2,1],[2,10,9,7],[3,8,9,2]],[20,11,40,37]))

print("=== S6 inverse ===")
print("836", show(inv([[1,2],[3,4]])))
print("840", show(inv([[2,5,7],[6,3,4],[5,-2,-3]])))
print("842", show(inv([[2,7,3],[3,9,4],[1,5,3]])))
print("841", show(inv([[3,-4,5],[2,-3,1],[3,-5,-1]])))
print("844", show(inv([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])))

print("=== S7 ===")
print("861 X", show(matmul(inv([[1,2],[3,4]]),[[3,5],[5,9]])))
print("7.2 X", show(matmul([[2,0,0],[0,6,2],[-1,0,4]], inv([[2,-1,1],[7,-4,0],[5,-4,0]]))))
print("863 X", show(matmul(matmul(inv([[3,-1],[5,-2]]),[[14,16],[9,10]]), inv([[5,6],[7,8]]))))
print("7.5", solve([[2,7,3],[3,9,4],[2,5,3]],[8,11,4]))
print("7.6", solve([[1,2,3],[4,5,6],[7,1,2]],[-5,-11,4]))

print("=== S8 gauss ===")
print("567", solve([[3,-2,-5,1],[2,-3,1,5],[1,2,0,-4],[1,-1,-4,9]],[3,-3,-3,22]))
print("578", solve([[2,7,3,1],[1,3,5,-2],[1,5,-9,8],[5,18,4,5]],[5,3,1,12]))
print("580", solve([[4,-3,2,-1],[3,-2,1,-3],[2,-1,0,-5],[5,-3,1,-8]],[8,7,6,1]))
