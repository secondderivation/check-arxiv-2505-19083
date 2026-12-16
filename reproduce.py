import math, csv, ast
def f(i,z):
    y=1+z
    return [(y**3+1,3*y*y),(y*y+1,2*y),(1+y,1),(y*y,2*y),(y,1),(z,1),(1,0)][i-1]
def terms(i,z,a,u,v):
    b,d=f(i,z)
    return 1/(a*b),v/(a*a*b),u*d/(a*b*b)
def sep(l,h,x,y):return h<x-1e-10 or y<l-1e-10
eps = .0005
with open('rows.csv') as table:
    rows = list(csv.reader(table))[1:]
assert len(rows)==105 and len({t[0] for t in rows})==105
misses = 0
for j,t in enumerate(rows):
    i = int(t[1])
    assert i==j%7+1
    z,u,a,v,e,sig = map(float,t[2:8])
    low = math.hypot(*terms(i,z+eps,a+eps,u-eps,v-eps)[1:])
    high = math.hypot(*terms(i,z-eps,a-eps,u+eps,v+eps)[1:])
    assert max(abs(low-float(t[8])),abs(high-float(t[9])))<1e-10
    miss = sep(low,high,sig-eps,sig+eps)
    assert miss==(t[10]=='True')
    if miss:
        misses += 1
        zz,aa,uu,vv,rho = ast.literal_eval(t[-1])
        ec,m,n = terms(i,zz,aa,uu,vv)
        assert abs(rho)<1
        values = (zz,uu,aa,vv,ec,math.sqrt(m*m+n*n+2*m*n*rho))
        assert max(abs(x-float(y)) for x,y in zip(values,t[2:8]))<eps
        print('source line, root, printed, interval, possible correlation', t[0],i,sig,low,high,rho)
assert misses==8
print(misses,'disjoint rows out of',len(rows))
