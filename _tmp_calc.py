from fractions import Fraction as F
from itertools import product

def matmul(A,B):
    n=len(A); m=len(B[0]); k=len(B)
    return [[sum(A[i][t]*B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

def det(M):
    M=[[F(x) for x in row] for row in M]
    n=len(M); res=F(1)
    for i in range(n):
        p=None
        for r in range(i,n):
            if M[r][i]!=0:
                p=r;break
        if p is None: return F(0)
        if p!=i:
            M[i],M[p]=M[p],M[i]; res=-res
        res*=M[i][i]
        inv=F(1)/M[i][i]
        for r in range(i+1,n):
            f=M[r][i]*inv
            for c in range(i,n):
                M[r][c]-=f*M[i][c]
    return res

def charpoly(A):
    # returns list of coeffs [c_n,...,c_0] for det(A - xI)*? use Leverrier
    n=len(A)
    I=[[F(1) if i==j else F(0) for j in range(n)] for i in range(n)]
    B=[[F(0)]*n for _ in range(n)]
    coefs=[F(1)]  # c0=1 (for x^0?) we'll compute p_k
    # Leverrier: s_k = trace(A^k)
    # p_0=1; p_k = -(s_k + p_1 s_{k-1}+...+p_{k-1}s_1)/k
    Ak=I
    s=[]
    for k in range(1,n+1):
        Ak=matmul(Ak,A)
        s.append(sum(Ak[i][i] for i in range(n)))
    p=[F(1)]
    for k in range(1,n+1):
        val=sum(p[j]*s[k-1-j] for j in range(k))
        p.append(-val/F(k))
    # p[k] coefficient of x^{n-k}? Actually p_k are coeffs of char poly det(xI-A)= x^n + p1 x^{n-1}+...
    return p  # p[0..n]

def polyval(p,x):
    r=F(0)
    for c in p:
        r=r*x+c
    return r

def roots_rational(p):
    # p list highest first, integer-ish
    # make integer
    from math import gcd
    # denominators lcm
    dens=[c.denominator for c in p]
    from math import lcm as _lcm
    L=1
    for d in dens: L=_lcm(L,d)
    q=[int(c*L) for c in p]
    # remove leading zeros
    while q and q[0]==0: q.pop(0)
    if len(q)<=1: return ([],q)
    a0=q[-1]; an=q[0]
    def divs(x):
        x=abs(x); d=[]
        i=1
        while i*i<=x:
            if x%i==0:
                d.append(i)
                if i!=x//i:d.append(x//i)
            i+=1
        return sorted(d) if x!=0 else [0]
    cand=set()
    for num in divs(a0):
        for den in divs(an):
            for sg in (1,-1):
                cand.add(F(sg*num,den))
    rts=[]
    for r in sorted(cand):
        if polyval([F(c) for c in q],r)==0:
            rts.append(r)
    return (rts,q)

def deflate(q,r):
    # divide by (x - r), q integer coeffs highest first
    out=[]
    cur=q[0]
    out.append(cur)
    for c in q[1:-1]:
        cur=c+cur*r  # not integer friendly but ok
        out.append(cur)
    return out

def eigen_vectors(A,lam):
    n=len(A)
    M=[[A[i][j]-(lam if i==j else 0) for j in range(n)] for i in range(n)]
    # gaussian to RREF
    M=[[F(x) for x in row] for row in M]
    pivots=[]
    row=0
    for col in range(n):
        p=None
        for r in range(row,n):
            if M[r][col]!=0: p=r;break
        if p is None: continue
        M[row],M[p]=M[p],M[row]
        inv=F(1)/M[row][col]
        M[row]=[x*inv for x in M[row]]
        for r in range(n):
            if r!=row and M[r][col]!=0:
                f=M[r][col]
                M[r]=[M[r][c]-f*M[row][c] for c in range(n+1)] if False else [M[r][c]-f*M[row][c] for c in range(n)]
        pivots.append(col); row+=1
        if row==n:break
    free=[c for c in range(n) if c not in pivots]
    vecs=[]
    for fc in free:
        v=[F(0)]*n; v[fc]=F(1)
        for i,pc in enumerate(pivots):
            v[pc]=-M[i][fc]
        vecs.append(v)
    return vecs

def report(A,label):
    print("===",label)
    p=charpoly(A)
    print("charpoly:",[str(c) for c in p])
    rts,q=roots_rational(p)
    # factor fully numeric roots
    print("rat roots:",[str(r) for r in rts])
    for r in rts:
        vs=eigen_vectors(A,r)
        print(" lam",r,"vecs",[[str(x) for x in v] for v in vs])

# Section 25 #4
report([[1,1,0,2],[0,1,1,-3],[1,2,1,-1],[1,0,-1,5]],"25-4")
report([[1,3,5,1],[2,1,3,1],[4,7,13,3],[3,-1,1,1]],"25-5")

# Section 26
report([[2,-1,2],[5,-3,3],[-1,0,-2]],"26-2")
report([[0,0,1],[0,1,0],[1,0,0]],"26-3")
report([[3,-2,6],[-2,6,3],[6,3,-2]],"26-4.1")
report([[4,2,-6],[2,1,-3],[-6,-3,9]],"26-4.2")
report([[-2,-2,-3],[2,3,6],[-1,-2,-4]],"26-4.3")

# Section 31 #4.4
report([[-1,-2,-2,-2],[-2,3,-2,2],[-2,-2,3,2],[-2,2,2,-1]],"31-4.4")
# Section 31 others
report([[0,2,2],[2,3,-1],[2,-1,3]],"31-1")
report([[6,-2,2],[-2,5,0],[2,0,7]],"31-2")
report([[1,2,2],[2,1,2],[2,2,1]],"31-3")
report([[-2,-2,2],[-2,1,1],[2,1,1]],"31-4.1")
report([[-1,2,2],[2,2,-1],[2,-1,2]],"31-4.2")
report([[0,-1,1],[-1,0,1],[1,1,0]],"31-4.3")
