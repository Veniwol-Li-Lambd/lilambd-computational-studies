"""Independent verifier for the public synthetic data. Python + NumPy + SciPy."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
d=json.loads(Path(__file__).with_name('results.json').read_text(encoding='utf8'))
maxerr={}
# 1. Reconstruct valve history from a delayed reflection series without spatial marching.
errs=[]
for r in d['water_hammer']:
    t=np.array(r['t']);L=250.;rho=998.;E=r['E'];a=(rho*(1/2.2e9+.15/(E*.007)))**(-.5)
    period=2*L/a;u=.012/(np.pi*.15**2/4);tc=r['close_s']
    def drop(t):
        return u*(np.where(t>period*1e-9,1.,0.) if tc==0 else np.clip(t/tc,0,1))
    p=drop(t)
    for k in range(1,5):p+=2*(-1)**k*drop(t-k*period)
    errs.append(np.max(abs(rho*a*p-r['valve_dp'])))
assert max(errs)<1e-5;maxerr['valve pressure Pa']=float(max(errs))
# 2. Independently assemble a resistance-network Laplacian by incidence vectors.
errs=[]
for r in d['consolidation']:
    n=r['n'];edges=np.linspace(0,4,n+1);dx=np.diff(edges);upper=edges[:-1]<2
    if r['profile']=='uniform':mv=np.full(n,4e-7);k=np.full(n,2e-8)
    else:
        slow=upper if r['profile']=='slow_upper' else ~upper
        mv=np.where(slow,7e-7,2e-7);k=np.where(slow,3e-9,3e-8)
    C=mv*dx;res=9810*dx/(2*k);A=np.zeros((n,n))
    for i in range(n-1):
        q=np.zeros(n);q[i]=1;q[i+1]=-1
        A-=np.outer(q,q)/(res[i]+res[i+1])
    A[0,0]-=1/res[0]
    if r['double_drain']:A[-1,-1]-=1/res[-1]
    A=A/C[:,None]
    y=np.zeros(n);last=0;total=0;sett=[]
    for day,inc in zip(r['days'],[75000,0,0,25000,0,0]):
        total+=inc;y=expm(A*(day-last)*86400)@(y+inc);sett.append(C@(total-y)*1000);last=day
    errs.append(np.max(abs(np.array(sett)-r['settlement_mm'])))
assert max(errs)<1e-7;maxerr['settlement mm']=float(max(errs))
# 3. Continuous radial shell-flux BDF integration, using its own thermal equations.
F=96485.33212;R=8.31446261815324
errs=[];s_errors=[]
for r in d['battery']:
    n=24;radius=5e-6;face=np.linspace(0,radius,n+1);center=.5*(face[1:]+face[:-1]);vol=np.diff(face**3)/3
    y=np.r_[np.full(n,21000.),298.15];last=0;T=[];surf=[]
    for end,j in zip(r['t'],r['j']):
        def rhs(_,v):
            temp=v[-1];D=1.5e-14*np.exp(30000/R*(1/298.15-1/temp));j0=1.2*np.exp(22000/R*(1/298.15-1/temp))
            fl=np.r_[0.,-D*np.diff(v[:-1])/np.diff(center),j/F]
            dc=(face[:-1]**2*fl[:-1]-face[1:]**2*fl[1:])/vol
            eta=2*R*temp/F*np.arcsinh(j/(2*j0))
            return np.r_[dc,(1.5*j*(eta+j*.015)-r['hA']*(temp-298.15))/30]
        ans=solve_ivp(rhs,(last,end),y,method='BDF',rtol=2e-9,atol=1e-8,t_eval=[end]);assert ans.success
        y=ans.y[:,-1];last=end;T.append(y[-1])
        D=1.5e-14*np.exp(30000/R*(1/298.15-1/y[-1]))
        moment=(3/5)*(face[-1]**5-face[-2]**5)/(face[-1]**3-face[-2]**3)/radius**2
        surf.append(y[-2]-j/F*radius/D*(1-moment)/2)
    errs.append(np.max(abs(np.array(T)-r['temperature'])))
    s_errors.append(np.max(abs(np.array(surf)-r['surface'])))
    mean=.7*30000-3/(F*radius)*np.cumsum(np.array(r['j'])*np.diff(np.r_[0,r['t']]))
    assert np.max(abs(mean-r['mean']))<1e-7
assert max(errs)<.018 and max(s_errors)<20
maxerr['battery temperature K']=float(max(errs));maxerr['surface mol/m3']=float(max(s_errors))
# 4. Moist-air humidity equilibrium and wall resistance, using independent Buck correlation.
def sat(t):return 611.21*np.exp((18.678-t/234.5)*t/(257.14+t))
def w(t,rh):
    pv=rh*sat(t);return .621945*pv/(101325-pv)
errs=[];qerrs=[]
for r in d['hvac']:
    if r['status']!='feasible':continue
    v=r['vent'];wo=w(r['outdoor_c'],r['outdoor_rh']);ws=w(r['adp'],1);g=r['moisture']
    dry=wo+g/(.6*v)
    wref=dry if v*wo+(1-v)*dry<=ws else (.15*v*wo+.85*ws+g/.6)/(1-.15*(1-v))
    errs.append(abs(wref-r['zone_w']))
    qerrs.append(abs(20*(r['outdoor_c']-24)/(1/15+.08/.08+.10/.5+1/8)-r['wall_gain']))
    assert abs(r['condensate']-(.6*v*(w(r['outdoor_c'],r['outdoor_rh'])-r['zone_w'])+g))<1e-5
assert max(errs)<3e-5 and max(qerrs)<1e-8
maxerr['humidity kg/kg (Buck)']=float(max(errs));maxerr['wall W']=float(max(qerrs))
print(json.dumps({'cases':{k:len(d[k]) for k in ['water_hammer','consolidation','battery','hvac']},'maximum_differences':maxerr},indent=2))
