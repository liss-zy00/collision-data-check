"""Optically thin statistical equilibrium (CMB only), to see how much a wrong level energy changes level populations and lines."""
import sys,numpy as np; sys.path.insert(0,'code'); from check import read
def pops(lev,rad,col,T,n,ip=0):
    N=len(lev); E=np.array([lev[i+1][0] for i in range(N)]); g=np.array([lev[i+1][1] for i in range(N)]); K=np.zeros((N,N)) # K[i,j]: i->j
    for r in rad:
        u,l,A,nu=r[0]-1,r[1]-1,r[2],r[3]; x=1/(np.exp(.0479924*nu/2.725)-1); K[u,l]+=A*(1+x); K[l,u]+=A*x*g[u]/g[l]
    p,t,R=col[ip]
    for row in R:
        u,l=int(row[0])-1,int(row[1])-1; k=np.interp(T,t,row[2:]); K[u,l]+=n*k; K[l,u]+=n*k*g[u]/g[l]*np.exp(-1.4387769*(E[u]-E[l])/T)
    M=K.T-np.diag(K.sum(1)); M[-1]=1; b=np.zeros(N); b[-1]=1; return np.linalg.solve(M,b)
if __name__=='__main__':
    name,lev,rad,col=read('dados/dat/oh2s.dat'); fix=dict(lev); fix[16]=(195.6614,)+lev[16][1:]
    print([c[0][:40] for c in col])
    L=[(2,1),(3,1),(4,3),(5,3),(6,5),(10,9),(12,10),(16,12),(20,16),(23,16)]
    for ip in (1,2):
      if ip>=len(col): continue
      for T in (30,100,300):
        for n in (1e5,1e7,1e9):
            a,b=pops(lev,rad,col,T,n,ip),pops(fix,rad,col,T,n,ip)
            print(ip,T,f'{n:.0e}',' '.join(f'{u}->{l}:{a[u-1]/b[u-1]:.2f}' for u,l in L))
