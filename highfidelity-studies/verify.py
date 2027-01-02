"""Independent cross-checks for the published study summaries.
Run with Python, NumPy and SciPy. No credentials or external data required.
For full NASA validation, obtain the four pinned MAT files in the article.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
root=Path(__file__).resolve().parent
def read(name):
    return json.loads((root/(name+'.json')).read_text(encoding='utf8'))
def rect_mobility(w,h,mu):
    a,b=max(w,h),min(w,h)
    odd=np.arange(1,2000,2,dtype=float)
    return a*b**3/(12*mu)*(1-192*b/(np.pi**5*a)*np.sum(np.tanh(np.pi*odd*a/(2*b))/odd**5))
def reference_thermal(f):
    # Independently assemble row-by-row a small dense system.
    nx,ny,nz=f['shape']; dx=np.array(f['dx']);dy=np.array(f['dy']);dz=np.array(f['dz'])
    k=np.array(f['conductivity']);capacity=np.array(f['capacity'])
    shape=(nx,ny,nz);A=np.zeros((np.prod(shape),np.prod(shape)));b=np.array(f['source']).ravel()
    sizes=(dx,dy,dz)
    for point in np.ndindex(shape):
        row=np.ravel_multi_index(point,shape)
        for axis in range(3):
            for step in (-1,1):
                neighbor=list(point);neighbor[axis]+=step
                if not 0<=neighbor[axis]<shape[axis]:continue
                neighbor=tuple(neighbor);col=np.ravel_multi_index(neighbor,shape)
                area=np.prod([sizes[j][point[j]] for j in range(3) if j!=axis])
                conductance=area/(sizes[axis][point[axis]]/(2*k[point])+sizes[axis][neighbor[axis]]/(2*k[neighbor]))
                A[row,row]+=conductance;A[row,col]-=conductance
        cap=capacity[point[1:]]
        A[row,row]+=cap
        if point[0]:
            col=np.ravel_multi_index((point[0]-1,*point[1:]),shape)
            A[row,col]-=cap
    return np.linalg.solve(A,b).reshape(shape)
def beam_ref(b,k):
    mat=np.diag(np.ones(3),1);mat[3,0]=b**4
    root=np.array([[0,0],[1,0],[k,0],[0,1]],float)
    return np.linalg.det((expm(mat)@root)[2:])
def main():
    c=read('cht');fixture=read('fixture')
    delta=float(np.max(abs(reference_thermal(fixture)-np.array(fixture['temperature_rise']))))
    assert delta<1e-8
    hydraulic=[]
    for x in c['experiments']:
        dp=x['flow_ml_s']*1e-6/100*.01/rect_mobility(x['width_um']*1e-6,x['height_um']*1e-6,.00093)
        assert abs(dp/x['analytic_pressure']-1)<1e-7
        hydraulic.append(abs(x['pressure_3d']/dp-1))
    assert max(hydraulic)<.01
    b=read('beam');g=b['geometry'];k=b['fit']['kappa'];freq=[]
    for lo,hi in ((1.5,2.1),(4.3,5.),(7.5,8.2)):
        beta=brentq(beam_ref,lo,hi,args=(k,))
        freq.append(beta**2*np.sqrt(g['E']*g['I']/g['rhoA'])/(2*np.pi*g['L']**2))
    err=float(np.max(abs(np.array(freq)/b['fit']['continuum']-1)))
    assert err<1e-8
    battery=read('battery');thermal=[]
    for name,data in battery['cells'].items():
        t=np.array(data['trace']['t']);current=np.array(data['trace']['current']);obs=np.array(data['trace']['observed']);ambient=data['trace']['ambient']
        health=data['rows'][-1]['health']
        for j,label in enumerate(('constant','age')):
            p=data['fits'][j];a=p['a0']*np.exp(p['gamma']*(1-health));out=[obs[0]]
            for dt,i in zip(np.diff(t),current[:-1]):
                sol=solve_ivp(lambda _,T:a*i*i-(T-ambient)/p['tau'],[0,dt],[out[-1]],rtol=1e-11,atol=1e-11)
                out.append(sol.y[0,-1])
            error=float(np.max(abs(np.array(out)-data['trace'][label])))
            assert error<1e-7,(name,label,error)
            thermal.append(error)
        for label in ('baseline','constant','age'):
            rmse=np.sqrt(np.mean([r[label+'_rmse']**2 for r in data['rows']]))
            assert abs(rmse-data['test_summary'][label+'_rmse'])<1e-10
    print(json.dumps(dict(dense_CHT_max_K=delta,hydraulic_max_relative=max(hydraulic),beam_transfer_relative=err,
        battery_ODE_max_K=max(thermal),battery_traces=len(thermal),experiments=len(hydraulic)),indent=2))
if __name__=='__main__':
    main()
