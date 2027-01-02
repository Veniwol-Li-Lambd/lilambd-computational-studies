"""Independent published checks for variable-viscosity pressure, acoustics and PV."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.optimize import brentq
root=Path(__file__).resolve().parent
def read(n):return json.loads((root/(n+'.json')).read_text(encoding='utf8'))
def viscosity(T):return 2.414e-5*np.exp(np.log(10)*247.8/(T-140))
def mobility(w,h,mu):
    # Graph-incidence assembly: one conductance per interior face and wall.
    ny,nz=mu.shape;dy=w/ny;dz=h/nz
    ids=np.arange(mu.size).reshape(mu.shape)
    pairs=[];g=[]
    for axis,d,face in ((0,dy,dz),(1,dz,dy)):
        l=np.take(ids,np.arange(mu.shape[axis]-1),axis=axis)
        r=np.take(ids,np.arange(1,mu.shape[axis]),axis=axis)
        left=mu.ravel()[l];right=mu.ravel()[r]
        pairs.extend(zip(l.ravel(),r.ravel()))
        g.extend((face/(d/(2*left)+d/(2*right))).ravel())
    edges=np.array(pairs)
    B=sparse.coo_matrix((np.tile([1.,-1.],len(edges)),(np.repeat(np.arange(len(edges)),2),edges.ravel())),shape=(len(edges),mu.size)).tocsr()
    walls=np.zeros(mu.shape)
    walls[0,:]+=2*mu[0,:]*dz/dy;walls[-1,:]+=2*mu[-1,:]*dz/dy
    walls[:,0]+=2*mu[:,0]*dy/dz;walls[:,-1]+=2*mu[:,-1]*dy/dz
    A=B.T@sparse.diags(g)@B+sparse.diags(walls.ravel())
    u=spsolve(A.tocsc(),np.full(mu.size,dy*dz)).reshape(mu.shape)
    return u.sum()*dy*dz,u
def transfer(f,lengths,areas,c):
    k=2*np.pi*f/c
    state=np.array([1.,0.])
    for L,A in zip(lengths,areas):
        q=k*L;s=np.sin(q);co=np.cos(q)
        state=np.array([[co,s/(k*A)],[-k*A*s,co]])@state
    return state[0]
def iv(v,p):
    iph,i0,rs,rsh,a=[p[n] for n in ('iph','i0','rs','rsh','a')]
    def residual(i):
        z=(v+i*rs)/a
        return iph-i-i0*np.expm1(np.clip(z,-745,700))-(0 if rsh is None else (v+i*rs)/rsh)
    lo,hi=-1.,1.
    while residual(lo)<0:lo*=2
    while residual(hi)>0:hi*=2
    return brentq(residual,lo,hi,xtol=1e-13)
def main():
    d=read('pressure');f=d['fixture']
    m,u=mobility(f['width'],f['height'],viscosity(np.array(f['temperature'])))
    fixture_error=float(np.max(abs(u/np.asarray(f['velocity'])-1)))
    assert fixture_error<1e-10
    errors=[]
    for case in read('field_fixtures'):
        T=np.repeat(np.repeat(np.array(case['temperature']),case['refine'],axis=0),case['refine'],axis=1)
        total=sum(case['q']/mobility(case['width'],case['height'],viscosity(T[:,:,j]))[0] for j in range(T.shape[-1]))*case['length']/T.shape[-1]
        err=abs(total/case['pressure']-1);assert err<1e-9;errors.append(err)
    a=read('acoustic'); acoustic=[]
    for item in a['rows']:
        if item['cells']!=96:continue
        area=[item['volume']/item['cavity_length'],np.pi*(item['diameter']/2)**2]
        length=[item['cavity_length'],item['length']+item['coeff']*item['diameter']/2]
        for f in item['transfer']:
            test=brentq(transfer,f*.998,f*1.002,args=(length,area,330.))
            acoustic.append(abs(test/f-1))
    assert max(acoustic)<1e-8
    p=read('pv');errors_iv=[];scores=0
    for data in p['cases'].values():
        v=np.array(data['v']);obs=np.array(data['i'])
        for fold in data['folds'].values():
            mask=np.array(fold['training'],bool)
            for model in fold['models'].values():
                pred=np.array([iv(x,model['fit']['params']) for x in v])
                e=float(max(abs(pred-model['prediction'])));assert e<1e-9
                result=float(np.sqrt(np.mean((pred[~mask]-obs[~mask])**2)))
                assert abs(result-model['heldout_rmse'])<1e-10
                errors_iv.append(e);scores+=1
    print(json.dumps(dict(pressure_fixture_relative=fixture_error,pressure_full_max_relative=max(errors),pressure_sections=192,acoustic_modes=len(acoustic),acoustic_max_relative=max(acoustic),pv_prediction_max_A=max(errors_iv),pv_model_folds=scores),indent=2))
if __name__=='__main__':main()
