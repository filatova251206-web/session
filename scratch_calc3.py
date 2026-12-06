from fractions import Fraction as F
from itertools import permutations

def det(A):
    A=[[F(x) for x in row] for row in A]
    n=len(A); d=F(1)
    for c in range(n):
        p=None
        for r in range(c,n):
            if A[r][c]!=0: p=r;break
        if p is None: return F(0)
        if p!=c: A[c],A[p]=A[p],A[c]; d=-d
        d*=A[c][c]; inv=A[c][c]
        for r in range(c+1,n):
            f=A[r][c]/inv
            for j in range(c,n): A[r][j]-=f*A[c][j]
    return d

def mat(x):
    return [[5*x,1,2,3],[x,x,1,2],[1,2,x,3],[x,1,2,2*x]]

# evaluate det at many x
pts=[(x,det(mat(x))) for x in range(0,7)]
print("det vals", pts)
# Lagrange interpolation to get coeffs degree<=6 as Fractions
def interp(pts):
    # returns coeffs low->high
    n=len(pts)
    # use Newton / solve Vandermonde
    # solve sum c_k x^k = y  for k=0..n-1
    m=n
    A=[[F(x)**k for k in range(m)] for x,y in pts]
    b=[F(y) for x,y in pts]
    # gaussian
    for c in range(m):
        p=next(r for r in range(c,m) if A[r][c]!=0)
        A[c],A[p]=A[p],A[c]; b[c],b[p]=b[p],b[c]
        pv=A[c][c]; A[c]=[v/pv for v in A[c]]; b[c]/=pv
        for r in range(m):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[A[r][j]-f*A[c][j] for j in range(m)]; b[r]-=f*b[c]
    return b
co=interp(pts)
print("coeffs x^0..x^6:", co)

# taylor recompute
def synt(coeffs, x0):
    acc=F(0); q=[]
    for c in coeffs:
        acc=acc*x0+F(c); q.append(acc)
    rem=q.pop(); return q,rem
def taylor(coeffs,x0):
    cur=[F(c) for c in coeffs]; cs=[]
    while True:
        q,rem=synt(cur,x0); cs.append(rem)
        if len(q)==0: break
        cur=q
    return cs
print("545a taylor", taylor([1,2,-3,-4,1],-1))
print("548a taylor", taylor([1,0,-4,6,-8,10],2))
def val(x0,co):
    a=F(0)
    for c in reversed(co): a=a*x0+F(c)
    return a
print("548 f(2)",val(2,[10,-8,6,-4,0,1]))
print("548 f'(2)",val(2,[-8,12,-12,0,5]))
print("548 f''(2)",val(2,[12,-24,0,20]))
print("548 f'''(2)",val(2,[-24,0,60]))
print("548 f''''(2)",val(2,[0,120]))
print("548 f'''''(2)",val(2,[120]))
