"""Internal consistency of LAMDA collision files: line frequencies, upper energies, rate direction, duplicates, spikes with temperature."""
import glob,os,re,numpy as np,pandas as pd,sys
from concurrent.futures import ProcessPoolExecutor
c=29.9792458; num=lambda s:float(re.sub(r'(?<=\d)[dD](?=[-+\d])','e',s))
def read(f):
    L=open(f,encoding='latin1').read().replace('\r','').split('\n'); p=0
    def nxt():
        nonlocal p
        while L[p].lstrip().startswith('!') or not L[p].strip(): p+=1
        p+=1; return L[p-1]
    name=nxt().strip(); nxt(); n=int(nxt().split()[0]); lev={}
    for _ in range(n): a=nxt().split(); lev[int(a[0])]=(num(a[1]),num(a[2]),' '.join(a[3:]))
    m=int(nxt().split()[0]); rad=[]
    for _ in range(m): a=nxt().split(); rad.append([int(a[1]),int(a[2])]+[num(x) for x in a[3:6]])
    np_=int(nxt().split()[0]); col=[]
    for _ in range(np_):
        part=nxt().strip(); nc=int(nxt().split()[0]); nt=int(nxt().split()[0]); T=[num(x) for x in nxt().split()][:nt]
        R=[]
        for _ in range(nc):
            a=nxt().split(); r=[num(x) for x in a[3:3+len(T)]]; R.append([int(a[1]),int(a[2])]+r+[np.nan]*(len(T)-len(r)))
        col.append((part,np.array(T),np.array(R,float)))
    return name,lev,rad,col
def check(f):
    b=os.path.basename(f); out=[]; add=lambda k,w,v:out.append((b,k,w,v))
    try: name,lev,rad,col=read(f)
    except Exception as e: return [(b,'nao leu',repr(e)[:70],0)]
    for r in rad:
        u,l,A,nu=r[:4]; d=(lev[u][0]-lev[l][0])*c
        if abs(d-nu)>max(.01*nu,.3): add('freq',f'{u}->{l} {lev[u][2]}->{lev[l][2]}: linha {nu} GHz, niveis {d:.3f}',abs(d/nu-1))
        if len(r)>4 and abs(r[4]-lev[u][0]*1.4387769)>max(.02*r[4],.5): add('Eu',f'{u}->{l}: Eu {r[4]} niveis {lev[u][0]*1.43878:.2f}',abs(lev[u][0]*1.43878-r[4]))
        if A<=0: add('A<=0',f'{u}->{l}',A)
    if len({(r[0],r[1]) for r in rad})<len(rad): add('linha repetida','',len(rad)-len({(r[0],r[1]) for r in rad}))
    for part,T,R in col:
        P=part[:40]
        if np.any(np.diff(T)<=0): add('T fora de ordem',P+str(T),0)
        k=pd.Series(list(zip(R[:,0],R[:,1]))); 
        if k.duplicated().any(): add('par repetido',P+' ex '+str(k[k.duplicated()].iloc[0]),int(k.duplicated().sum()))
        up=[(int(a),int(d)) for a,d in R[:,:2] if a in lev and d in lev and lev[a][0]<lev[d][0]-1e-6]
        if up: add('sobe',P+' ex '+str(up[0]),len(up))
        if np.isnan(R).any(): add('faltam valores',P,int(np.isnan(R).any(1).sum()))
        X=R[:,2:]; 
        if (X<0).any(): add('negativa',P,int((X<0).sum()))
        if (X>1e-6).any(): i=np.argwhere(X>1e-6)[0]; add('enorme',P+f' {R[i[0],:2]} T={T[i[1]]} {X[i[0],i[1]]:.2g}',int((X>1e-6).sum()))
        if len(T)>=4:
            with np.errstate(all='ignore'): Y=np.log10(np.where(X>0,X,np.nan)); t=np.log10(T)
            for i in range(1,len(T)-1):
                e=Y[:,i-1]+(Y[:,i+1]-Y[:,i-1])*(t[i]-t[i-1])/(t[i+1]-t[i-1]); d=Y[:,i]-e
                # pico: desvio grande no ponto e pequeno na vizinhanca
                for j in np.where(np.abs(d)>.25)[0]: add('pico',f'{P} {int(R[j,0])}->{int(R[j,1])} T={T[i]}: {X[j,i-1]:.3g} {X[j,i]:.3g} {X[j,i+1]:.3g}',round(abs(d[j]),2))
    return out
if __name__=='__main__':
    F=sorted(glob.glob('dados/dat/*'))
    with ProcessPoolExecutor(6) as ex: d=pd.DataFrame([x for r in ex.map(check,F) for x in r],columns='arquivo tipo onde valor'.split())
    # at most the 100 largest flags of each kind per file; 'total' says how many there were
    d['total']=d.groupby(['arquivo','tipo']).valor.transform('size')
    d.sort_values(['arquivo','tipo','valor'],ascending=[True,True,False],kind='stable').groupby(['arquivo','tipo']).head(100).to_csv('results/flags.csv',index=False); print(len(F),'arquivos')
    print(d.groupby(['arquivo','tipo']).agg(n=('valor','size'),max=('valor','max')).to_string())
    for k in ['nao leu','freq','T fora de ordem','enorme','negativa','A<=0']: print('##',k); print(d[d.tipo==k].groupby('arquivo').head(3)[['arquivo','onde']].to_string(header=False,index=False,max_colwidth=130))
