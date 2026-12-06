from fractions import Fraction as F

def det(M):
    M=[[F(x) for x in row] for row in M]
    n=len(M); res=F(1)
    for i in range(n):
        p=None
        for r in range(i,n):
            if M[r][i]!=0: p=r;break
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; res=-res
        res*=M[i][i]; inv=F(1)/M[i][i]
        for r in range(i+1,n):
            f=M[r][i]*inv
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return res

def leading_minors(M):
    n=len(M); out=[]
    for k in range(1,n+1):
        out.append(det([row[:k] for row in M[:k]]))
    return out

def gram(M):
    n=len(M)
    return [[sum(M[i][k]*M[j][k] for k in range(len(M[0]))) for j in range(n)] for i in range(n)]

# Sylvester for section 30
secs={
 "30-3a":[[3,-3,1],[-3,4,-1],[1,-1,1]],
 "30-3b":[[-3,2,-2],[2,-2,2],[-2,2,-4]],
 "30-3c":[[-2,-1,2],[-1,-1,1],[2,1,-2]],
 "30-3d":[[4,-4,-2],[-4,4,2],[-2,2,1]],
 "30-3e":[[2,-2,3],[-2,2,-3],[3,-3,4]],
 "30-5a":[[4,3,-2],[3,3,-2],[-2,-2,2]],
 "30-5b":[[-3,2,-3],[2,-4,1],[-3,1,-4]],
 "30-5c":[[-3,3,-2],[3,-3,2],[-2,2,-4]],
 "30-5d":[[2,-2,-1],[-2,2,1],[-1,1,3]],
 "30-5e":[[0,-3,1],[-3,0,2],[1,2,0]],
 "30-5f":[[3,-1,1],[-1,-2,-1],[1,-1,3]],
}
for k,M in secs.items():
    print(k, [str(x) for x in leading_minors(M)], "det",str(det(M)))

# parameter matrices (symbolic via evaluating at samples) - check lambda ranges by testing
def minors_at(Mfun,x):
    return leading_minors(Mfun(x))

# 1212
for l in [F(1),F(3)]:
    M=[[5,2,-1],[2,1,-1],[-1,-1,l]]
    print("1212 lam",l,[str(v) for v in leading_minors(M)])
# 1214
for l in [F(0),F(-1,2),F(1,2)]:
    M=[[1,l,-1],[l,1,2],[-1,2,5]]
    print("1214 lam",l,[str(v) for v in leading_minors(M)])
# 4a
for mu in [F(5),F(3)]:
    M=[[mu,2,-2],[2,mu,2],[-2,2,mu]]
    print("4a mu",mu,[str(v) for v in leading_minors(M)])
# 4b
for mu in [F(2),F(1)]:
    M=[[mu*mu+3*mu,2,-mu],[2,1,-1],[-mu,-1,2]]
    print("4b mu",mu,[str(v) for v in leading_minors(M)])
# 4c
for mu in [F(1),F(2)]:
    M=[[mu,mu,-mu],[mu,mu,-mu],[-mu,-mu,2*mu+1]]
    print("4c mu",mu,[str(v) for v in leading_minors(M)])
# 6a
for mu in [F(3),F(2)]:
    M=[[mu-1,mu,-mu],[mu,2*mu,-mu],[-mu,-mu,mu-2]]
    print("6a mu",mu,[str(v) for v in leading_minors(M)])
# 6b
for mu in [F(3),F(2)]:
    M=[[mu-1,mu-1,-mu],[mu-1,2*mu,-mu],[-mu,-mu,mu-2]]
    print("6b mu",mu,[str(v) for v in leading_minors(M)])
# 6c
for mu in [F(1,10),F(1,2)]:
    M=[[1-mu,0,-2*mu],[0,2-2*mu,0],[-2*mu,0,mu]]
    print("6c mu",mu,[str(v) for v in leading_minors(M)])

# Gram-Schmidt sec27 #4
def gs(vecs):
    b=[]
    for v in vecs:
        w=[F(x) for x in v]
        for u in b:
            coef=sum(w[i]*u[i] for i in range(len(w)))/sum(u[i]*u[i] for i in range(len(u)))
            w=[w[i]-coef*u[i] for i in range(len(w))]
        b.append(w)
    return b
print("gs27-4", [[str(x) for x in b] for b in gs([[1,2,1,3],[4,1,1,1],[3,1,1,0]])])
print("gs27-8", [[str(x) for x in b] for b in gs([[1,1,1,2,1],[1,0,0,1,-2],[2,1,-1,0,2]])])

# verify 28 #3 transformation C: x=C y, need C^T F C = H
def matmul(A,B):
    n=len(A);m=len(B[0]);k=len(B)
    return [[sum(F(A[i][t])*F(B[t][j]) for t in range(k)) for j in range(m)] for i in range(n)]
def T(A): return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
Fm=[[2,4,-2],[4,9,-5],[-2,-5,3]]
Hm=[[2,-2,-2],[-2,3,4],[-2,4,6]]
C=[[1,-3,-6],[0,1,3],[0,0,1]]
print("verify28-3", matmul(matmul(T(C),Fm),C))

# verify extras for 29
def fsq(fcoef,expr):
    pass
# extra A: x1^2+2x2^2+5x3^2+2x1x2+4x1x3+6x2x3 ; extra C: 4x1x2+2x1x3-2x2x3
print("done")
