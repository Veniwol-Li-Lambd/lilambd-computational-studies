"""Independent CPU reference checks of stored CUDA results and timing summaries.
Run with NumPy; optional --gpu checks CuPy standard-array calculations separately.
"""
from pathlib import Path
import json,sys,numpy as np
root=Path(__file__).resolve().parent
def read(n):return json.loads((root/(n+'.json')).read_text(encoding='utf8'))
def fluid_reference(f,c,w,tau,steps,xp=np):
    x=xp.asarray(f,dtype=xp.float64);c=np.asarray(c);w=xp.asarray(w,dtype=xp.float64)
    for _ in range(steps):
        a=xp.stack([xp.roll(x[q],(int(z),int(y),int(xx)),axis=(0,1,2)) for q,(xx,y,z) in enumerate(c)])
        rho=xp.sum(a,axis=0)
        u=xp.stack([xp.sum(a*xp.asarray(c[:,j])[:,None,None,None],axis=0)/rho for j in range(3)])
        dot=xp.einsum('qa,azyx->qzyx',xp.asarray(c),u)
        eq=w[:,None,None,None]*rho*(1+3*dot+4.5*dot**2-1.5*xp.sum(u*u,axis=0))
        x=a+(eq-a)/tau
    return x
def heat_reference(T,k,r,steps):
    T=np.asarray(T,float);k=np.asarray(k,float);matrix=np.eye(T.size)
    for point in np.ndindex(T.shape):
        i=np.ravel_multi_index(point,T.shape)
        for axis in range(3):
            nxt=list(point);nxt[axis]=(nxt[axis]+1)%T.shape[axis];nxt=tuple(nxt)
            j=np.ravel_multi_index(nxt,T.shape)
            a=r/(.5/k[point]+.5/k[nxt])
            matrix[i,i]-=a;matrix[j,j]-=a;matrix[i,j]+=a;matrix[j,i]+=a
    return (np.linalg.matrix_power(matrix,steps)@T.ravel()).reshape(T.shape)
def maxwell_reference(f,s,steps,xp=np):
    x=xp.asarray(f,dtype=xp.float64);E=x[:3];H=x[3:]
    def curl(F,forward):
        def d(a,axis):return xp.roll(a,-1,axis)-a if forward else a-xp.roll(a,1,axis)
        return xp.stack((d(F[2],1)-d(F[1],0),d(F[0],0)-d(F[2],2),d(F[1],2)-d(F[0],1)))
    for _ in range(steps):
        H=H-s*curl(E,True);E=E+s*curl(H,False)
    return xp.concatenate([E,H])
def cpml_1d(d):
    # Transverse-uniform 1D reduction, independently derived from staggered curls.
    n=160;dt=.5;x=np.arange(n,dtype=float)
    E=np.exp(-.5*((x-48)/8)**2);H=np.exp(-.5*((x+.5+dt/2-48)/8)**2)
    ph=np.zeros(n);pe=np.zeros(n)
    coeff=[]
    for shift in (.5,0.):
        if d:
            coord=x+shift;t=np.minimum(1.,np.maximum(np.maximum(d-coord,coord-(n-1-d)),0)/d)
            sigma=-4*np.log(1e-8)/(2*d)*t**3;kappa=1+2*t**3;alpha=.04*(1-t)*(t>0)
            b=np.exp(-(sigma/kappa+alpha)*dt);den=kappa*(sigma+kappa*alpha)
            a=np.divide(sigma*(b-1),den,out=np.zeros_like(t),where=den!=0)
        else:a=np.zeros(n);b=np.ones(n);kappa=np.ones(n)
        coeff.append((a,b,kappa))
    trace=[]
    for _ in range(520):
        a,b,k=coeff[0];der=np.roll(E,-1)-E;ph=b*ph+a*der;H-=dt*(der/k+ph)
        a,b,k=coeff[1];der=H-np.roll(H,1);pe=b*pe+a*der;E-=dt*(der/k+pe)
        trace.append(E[48])
    return np.asarray(trace)
def main():
    f=read('fixtures');a=f['fluid'];b=f['heat'];c=f['maxwell']
    err={}
    err['fluid_fixture']=float(np.max(abs(fluid_reference(a['initial'],a['directions'],a['weights'],a['tau'],a['steps'])-np.array(a['output']))))
    err['heat_fixture']=float(np.max(abs(heat_reference(b['initial'],b['k'],b['r'],b['steps'])-np.array(b['output']))))
    err['maxwell_fixture']=float(np.max(abs(maxwell_reference(c['initial'],c['s'],c['steps'])-np.array(c['output']))))
    for k,v in err.items():assert v<2e-6,(k,v)
    cpml=read('cpml')['pulse']
    for name,d in [('absorbing',20),('periodic',0)]:
        wave=cpml_1d(d);err['cpml_'+name]=float(max(abs(wave-cpml[name]['trace'])))
        assert err['cpml_'+name]<1e-5
    timing_count=0;mem_count=0
    for name in ('fluid','heat','maxwell','cpml'):
        d=read(name)
        for row in d['matched']:
            cmed=np.median(row['cpu_samples_s']);gmed=np.median(row['gpu_samples_s'])
            assert abs(cmed/gmed-row['speedup'])<1e-10
            assert abs(cmed/(gmed+row['upload_s']+row['download_s'])-row['end_to_end_speedup'])<1e-10
            timing_count+=1
        for row in d['large']:
            assert np.prod(row['shape'])==row['cells']
            assert row['planned_bytes']<=row['free_before_bytes']*.83
            mem_count+=1
    for row in read('fluid')['long']:
        n,steps=row['n'],row['steps'];weights=np.array([1/6,2/3,1/6]);A=.02*weights.astype(complex);p=np.exp(-1j*2*np.pi/n*np.array([1,0,-1]))
        for _ in range(steps):A=A*p;A=(1-1/.8)*A+weights*A.sum()/.8
        assert abs(A.sum().real-row['actual'])<1e-6
    if '--gpu' in sys.argv:
        import cupy as xp
        for name,result in [('fluid',fluid_reference(f['fluid']['initial'],f['fluid']['directions'],f['fluid']['weights'],f['fluid']['tau'],f['fluid']['steps'],xp)),('maxwell',maxwell_reference(f['maxwell']['initial'],f['maxwell']['s'],f['maxwell']['steps'],xp))]:
            err['independent_gpu_'+name]=float(np.max(abs(result.get()-np.asarray(f[name]['output']))))
            assert err['independent_gpu_'+name]<2e-6
    print(json.dumps(dict(reference_max_abs=err,timing_cases=timing_count,memory_cases=mem_count),indent=2))
if __name__=='__main__':main()
