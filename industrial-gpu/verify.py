"""Independent CPU-only verification of GPU fixtures and published case arithmetic."""
from pathlib import Path
import json
import numpy as np
root=Path(__file__).resolve().parent
load=lambda name:json.loads((root/name).read_text(encoding='utf8'))
fixture=load('fixtures.json')
def pin():
    d=fixture['pin'];m=np.array(d['mask'],bool);f=np.array(d['initial']);tau=d['tau'];a=d['a']
    C=np.array([(x,y,z) for z in (-1,0,1) for y in (-1,0,1) for x in (-1,0,1) if abs(x)+abs(y)+abs(z)<=2])
    # File population order follows the declared D3Q19 sequence.
    c=np.array([[0,0,0],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1],[1,1,0],[-1,1,0],[1,-1,0],[-1,-1,0],[1,0,1],[-1,0,1],[1,0,-1],[-1,0,-1],[0,1,1],[0,-1,1],[0,1,-1],[0,-1,-1]])
    assert set(map(tuple,C))==set(map(tuple,c))
    w=np.where(np.abs(c).sum(1)==0,1/3,np.where(np.abs(c).sum(1)==1,1/18,1/36));o=np.array([list(map(tuple,c)).index(tuple(-x)) for x in c])
    W=w[:,None,None,None];wp=1/tau;wm=1/(.5+3/16/(tau-.5));cx=c[:,0,None,None,None]
    for _ in range(d['steps']):
        v=np.empty_like(f)
        for q,(x,y,z) in enumerate(c):
            wall=np.roll(m,(z,y,x),(0,1,2))
            if z>0:wall[:z]=True
            if z<0:wall[z:]=True
            v[q]=np.where(wall,f[o[q]],np.roll(f[q],(z,y,x),(0,1,2)))
        rho=v.sum(0)+1;u=np.einsum('qa,qzyx->azyx',c,v)/rho;u[0]+=a/2
        dot=np.einsum('qa,azyx->qzyx',c,u)
        eq=W*(rho*(1+3*dot+4.5*dot**2-1.5*(u*u).sum(0))-1)
        forcing=W*rho*a*(3*(cx-u[0])+9*dot*cx)
        # Matrix even/odd projectors, independent of optimized local CUDA implementation.
        even=(np.eye(19)+np.eye(19)[o])/2;odd=np.eye(19)-even
        L=wp*even+wm*odd
        f=v-np.einsum('pq,qzyx->pzyx',L,v-eq)+np.einsum('pq,qzyx->pzyx',np.eye(19)-L/2,forcing)
        f[:,m]=0
    e=float(np.max(abs(f-d['gpu'])));assert e<1e-7,e
    return e
def heat():
    d=fixture['heat'];m=np.array(d['mask'],bool);cells=list(map(tuple,np.argwhere(m)));i={p:j for j,p in enumerate(cells)};N=len(cells)
    dx=d['dx'];k=d['k'];A=np.zeros((N+1,N+1));air=np.zeros(N+1);base=np.zeros(N)
    def edge(j,l,G):
        A[j,j]+=G;A[l,l]+=G;A[j,l]-=G;A[l,j]-=G
    for j,p in enumerate(cells):
        for axis in range(3):
            for sign in (-1,1):
                q=list(p);q[axis]+=sign;q=tuple(q)
                if q in i:
                    if i[q]>j:edge(j,i[q],k*dx)
                elif axis==0 and q[0]<0:
                    base[j]=2*k*dx;edge(j,N,base[j])
                else:
                    h=d['he'] if q[axis]<0 or q[axis]>=m.shape[axis] else d['hc']
                    air[j]=air[j]+1/(1/(h*dx**2)+1/(2*k*dx))
    A+=np.diag(air)
    steady=np.linalg.solve(A[:N,:N],base*d['theta'])
    M=np.r_[np.repeat(d['capacity'],N),d['water_capacity']]
    x=np.r_[steady,d['theta']]
    y=np.linalg.solve(A+np.diag(M/d['dt']),M*x/d['dt'])
    es=float(np.max(abs(steady-d['steady'])));et=float(np.max(abs(y-d['after'])))
    assert max(es,et)<1e-5
    closure=abs(M@(x-y)-d['dt']*air@y);assert closure<1e-8
    return [es,et,closure]
def records():
    source=load('source_data.json')
    p=load('pin_cases.json');h=load('heat_cases.json')
    for item in p:
        r=item['rows'][-10:];re=np.mean([v['bulk']*item['pitch_y']/(item['pitch_y']-item['d'])*item['d']/item['nu'] for v in r])
        f=np.mean([v['a']*item['pitch_x']/(2*(v['bulk']*item['pitch_y']/(item['pitch_y']-item['d']))**2) for v in r])
        assert abs(re-item['summary']['Re'])<1e-9 and abs(f-item['summary']['f'])<1e-10
        assert item['cell_updates']==int(np.prod(item['shape']))*item['rows'][-1]['step']
    for item in h:
        assert abs(item['steady_q']-item['base_q'])<.001
        assert abs(item['water_drop']-(item['rows'][0]['water']-item['rows'][-1]['water']))<1e-9
        assert item['rows'][-1]['time']==960
        assert item['max_step_energy_error']<.01
    return len(p),len(h)
if __name__=='__main__':print(json.dumps(dict(pin_max_abs=pin(),heat_errors=heat(),cases=records())))
