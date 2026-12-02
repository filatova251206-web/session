from fractions import Fraction as F

def det(A):
    n=len(A); M=[[F(A[i][j]) for j in range(n)] for i in range(n)]; d=F(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]!=0),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]; M[i]=[M[i][k]-f*M[c][k] for k in range(n)]
    return d

# 237 numeric check: predicted 2a-8b+c+5d
a,b,c,d=1,2,3,4
print("237 numeric =", det([[5,a,2,-1],[4,b,4,-3],[2,c,3,-2],[4,d,5,-4]]), " predicted", 2*a-8*b+c+5*d)
# sample another
a,b,c,d=2,-1,5,0
print("237 numeric2 =", det([[5,a,2,-1],[4,b,4,-3],[2,c,3,-2],[4,d,5,-4]]), " predicted", 2*a-8*b+c+5*d)

# 156 should be 0
al,be,ga,de=1,2,3,4
print("156 =", det([[al**2,(al+1)**2,(al+2)**2,(al+3)**2],
                    [be**2,(be+1)**2,(be+2)**2,(be+3)**2],
                    [ga**2,(ga+1)**2,(ga+2)**2,(ga+3)**2],
                    [de**2,(de+1)**2,(de+2)**2,(de+3)**2]]))

# 157 identity check
A,B,C,A1,B1,C1,A2,B2,C2=1,2,3,4,5,6,7,8,9
lhs=det([[B+C,C+A,A+B],[B1+C1,C1+A1,A1+B1],[B2+C2,C2+A2,A2+B2]])
rhs=2*det([[A,B,C],[A1,B1,C1],[A2,B2,C2]])
print("157 lhs=",lhs," rhs=",rhs)

def invs(p):
    return sum(1 for i in range(len(p)) for j in range(i+1,len(p)) if p[i]>p[j])
print("189 perm (2,3,6,5,4,1) inv=",invs([2,3,6,5,4,1]))
# 197
print("197 i=5,k=1 perm (4,1,3,6,5,2) inv=",invs([4,1,3,6,5,2]))
