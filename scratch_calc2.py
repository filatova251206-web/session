from fractions import Fraction as F
from itertools import permutations

# ---------- polynomial helpers (lowest-first) ----------
def pnorm(p):
    p=[F(x) for x in p]
    while len(p)>1 and p[-1]==0: p.pop()
    if len(p)==0: p=[F(0)]
    return p
def padd(a,b):
    n=max(len(a),len(b)); return pnorm([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])
def psub(a,b):
    n=max(len(a),len(b)); return pnorm([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(n)])
def pmul(a,b):
    if a==[0] or b==[0]: return [F(0)]
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return pnorm(r)
def pdivmod(a,b):
    a=pnorm(a); b=pnorm(b)
    if b==[F(0)]: raise ZeroDivisionError
    q=[F(0)]*max(1,len(a)-len(b)+1); r=list(a)
    while pnorm(r)!=[F(0)] and len(pnorm(r))>=len(b):
        r=pnorm(r); c=r[-1]/b[-1]; d=len(r)-len(b); q[d]+=c
        for i in range(len(b)): r[d+i]-=c*b[i]
        r=pnorm(r)
    return pnorm(q), pnorm(r)
def pgcd(a,b):
    a=pnorm(a); b=pnorm(b)
    while b!=[F(0)]:
        _,r=pdivmod(a,b); a,b=b,r
    return pnorm([x/a[-1] for x in a])
def pextgcd(a,b):
    old_r,r=a,b; old_s,s=[F(1)],[F(0)]; old_t,t=[F(0)],[F(1)]
    while pnorm(r)!=[F(0)]:
        q,rem=pdivmod(old_r,r)
        old_r,r=r,rem
        old_s,s=s,psub(old_s,pmul(q,s))
        old_t,t=t,psub(old_t,pmul(q,t))
    lc=old_r[-1]
    return pnorm([x/lc for x in old_r]), pnorm([x/lc for x in old_s]), pnorm([x/lc for x in old_t])
def pstr(p, var="x"):
    p=pnorm(p); terms=[]
    for i,c in enumerate(p):
        if c==0: continue
        if i==0: terms.append(str(c))
        else:
            cs="" if c==1 else ("-" if c==-1 else str(c))
            terms.append(f"{cs}{var}"+(f"^{i}" if i>1 else ""))
    return "+".join(terms).replace("+-","-") if terms else "0"
def fromstr(s):  # not used
    pass

# ---------- linear solve ----------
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

def poly_det(rows):
    n=len(rows); total=[F(0)]
    for perm in permutations(range(n)):
        # sign
        inv=0
        for i in range(n):
            for j in range(i+1,n):
                if perm[i]>perm[j]: inv+=1
        term=[F(1)]
        for i in range(n): term=pmul(term,rows[i][perm[i]])
        if inv%2: term=[-x for x in term]
        total=padd(total,term)
    return pnorm(total)

# ---------- synthetic division (highest-first coeffs) ----------
def synt(coeffs, x0):
    coeffs=[F(c) for c in coeffs]
    q=[]
    acc=F(0)
    for c in coeffs:
        acc=acc*x0+c
        q.append(acc)
    rem=q.pop()
    return q, rem

def taylor(coeffs, x0):
    # expand in powers of (x-x0); returns list lowest-first of coeffs of (x-x0)^k
    co=[F(c) for c in coeffs]
    cs=[]
    cur=co
    while True:
        q,rem=synt(cur,x0)
        cs.append(rem)
        if len(q)==0: break
        cur=q
    return cs

print("### S12 ###")
print("538a", pstr(pmul([1,1,1,-1,2],[1,-3,1])))
q,r=pdivmod([6,-5,4,-3,2],[1,-3,1]); print("539a q",pstr(q),"r",pstr(r))
print("631a gcd", pstr(pgcd([-1,-4,-3,1,1],[-1,-1,1,1])))
g,s,t=pextgcd([-2,-4,-1,2,1],[-2,-2,-1,1,1]); print("632a d",pstr(g),"s",pstr(s),"t",pstr(t))
g,s,t=pextgcd([2,1,-2,3],[1,-1,1]); print("633a d",pstr(g),"s",pstr(s),"t",pstr(t))
g,s,t=pextgcd([1,0,0,-4,1],[1,0,-3,1]); print("634a d",pstr(g),"s",pstr(s),"t",pstr(t))

print("### S13 ###")
def val(x0,co): 
    acc=F(0)
    for c in reversed(co): acc=acc*x0+F(c)
    return acc
print("544a f(4)", val(4,[16,-10,6,-3,1]))
print("545a", taylor([1,-4,-3,2,1],-1))   # coeffs of (x+1)^k
print("547a f(x+3)", pstr(pmul(pmul([3,1],[3,1]),pmul([3,1],[3,1]))  ))
f3=psub(padd(pmul(pmul([3,1],[3,1]),pmul([3,1],[3,1])), pmul(pmul([3,1],[3,1]),[3,1])),[ -1])
f3=padd(psub(pmul(pmul([3,1],[3,1]),pmul([3,1],[3,1])), pmul(pmul([3,1],[3,1]),[3,1])),[1])
print("547a real", pstr(f3))
print("548a taylor@2", taylor([10,-8,6,0,-4,1],2))
print("549a deriv values", [val(2,[-8,4,-2,7,-5,1]), val(2,[4,-4,21,-20,5]), val(2,[-4,42,-60,20]), val(2,[42,-120,60])])

print("### S14 ###")
print("639b factor check", pstr(pmul(pmul(pmul([1,1],[1,1]),pmul([1,1],[1,1])),[-4,1])))

print("### S16 partial fractions ###")
# 655a
print("655a", solve([[2,0,0,0,0,0]],  [0]) if False else "")
# generic partial-fraction solver: choose factors list of (poly, unknown_form)
def partial(D, basis):
    # basis: list of poly numerators such that fraction = num/(denom_factor); we multiply by D -> poly
    # Build matrix: D = product of denominators; full polynomial identity sum coef_i * (D/denom_i * num_i?) ...
    pass

# manual 657c and 658a via linear system
# 657c: D=(x-1)^3 (x+1)^2 (x-2), unknowns A..F with num 1 each over factors
# Multiply: N = A D/(x-1) + B D/(x-1)^2 + C D/(x-1)^3 + D1 D/(x+1) + E D/(x+1)^2 + F D/(x-2)
x1=[-1,1]; xm1=[1,1]; xm2=[-2,1]
D=pmul(pmul(pmul(pmul(x1,x1),x1),pmul(xm1,xm1)),xm2)
def quot(D,f):
    q,_=pdivmod(D,f); return q
factors=[x1,pmul(x1,x1),pmul(pmul(x1,x1),x1),xm1,pmul(xm1,xm1),xm2]
cols=[quot(D,f) for f in factors]
N=[-23,6,5]
# build 6x6 system: coeff of x^k
Amat=[[cols[j][k] if k<len(cols[j]) else F(0) for j in range(6)] for k in range(6)]
bvec=[N[k] if k<len(N) else F(0) for k in range(6)]
sol=solve(Amat,bvec)
print("657c A..F", sol)
# 658a: D=(x+1)(x^2+1)^2 ; basis na = [1, x, 1, x, 1] denoms
q1=[1,1]; q2=[1,0,1]; D2=pmul(q1,pmul(q2,q2))
# fractions: A/(x+1); (Bx+C)/(x^2+1); (Dx+E)/(x^2+1)^2
f1=q1; f2=q2; f3=pmul(q2,q2)
num1=[1]; numB=[0,1]; numC=[1]; numD=[0,1]; numE=[1]
col1=quot(D2,f1); col2=pmul(quot(D2,f2),numB); col3=pmul(quot(D2,f2),numC); col4=pmul(quot(D2,f3),numD); col5=pmul(quot(D2,f3),numE)
cols2=[col1,col2,col3,col4,col5]
N2=[0,1]
Amat2=[[cols2[j][k] if k<len(cols2[j]) else F(0) for j in range(5)] for k in range(5)]
bvec2=[N2[k] if k<len(N2) else F(0) for k in range(5)]
print("658a A,B,C,D,E", solve(Amat2,bvec2))

print("### S3 #200 ###")
def poly(coeffs): return pnorm(coeffs)
X=[F(0),F(1)]
rows=[[pmul([0,5],X),[1],[2],[3]],  # 5x
      [X, X, [1],[2]],
      [[1],[2],X,[3]],
      [X,[1],[2],pmul([0,2],X)]]
D200=poly_det(rows)
print("200 det", pstr(D200))
c3=D200[3] if len(D200)>3 else 0
c4=D200[4] if len(D200)>4 else 0
print("coef x^4", c4, "coef x^3", c3)

print("### S2 permutations ###")
def count_inv(p):
    n=len(p);c=0
    for i in range(n):
        for j in range(i+1,n):
            if p[i]>p[j]: c+=1
    return c
print("130a", count_inv([1,3,4,7,8,2,6,9,5]))
print("130b", count_inv([2,1,7,9,8,6,3,5,4]))
def comp(a,b): return [a[b[i]-1] for i in range(len(a))]  # (a∘b)(k)=a(b(k)), 1-based values
print("169", comp([4,1,3,2],[3,2,4,1]))
print("171", comp([3,5,1,2,4],[3,4,1,5,2]))
def cycles(p):
    n=len(p); seen=[False]*n; res=[]
    for i in range(n):
        if not seen[i]:
            cyc=[]; j=i
            while not seen[j]:
                seen[j]=True; cyc.append(j+1); j=p[j]-1
            if len(cyc)>1: res.append(cyc)
    return res
print("151", cycles([4,1,5,2,3]))
print("153", cycles([8,1,3,6,5,7,4,2]))
print("155", cycles([2,3,4,5,6,7,8,9,1]))
A176=[3,5,4,1,7,10,2,6,9,8]
# order
cur=list(range(1,11)); k=0
import copy
p=A176[:]
def apply(p,x): return p[x-1]
def power(p,m):
    # m-fold composition p^m using cycle structure
    n=len(p); res=list(range(1,n+1)); seen=[False]*n
    for i in range(n):
        if not seen[i]:
            cyc=[]; j=i
            while not seen[j]:
                seen[j]=True; cyc.append(j); j=p[j]-1
            L=len(cyc)
            for idx,node in enumerate(cyc):
                res[node]=cyc[(idx+m)%L]+1
    return res
order=1
for m in range(1,201):
    if power(A176,m)==list(range(1,11)): order=m;break
print("176 order", order)
print("176 A^100", power(A176,100))
