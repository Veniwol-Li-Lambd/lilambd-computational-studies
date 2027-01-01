"""Independent verification of synthetic studies (NumPy + SciPy).
Usage: python verify.py [piezo|acoustic|groundwater|pcm|all]
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.special import exp1
from scipy.optimize import minimize_scalar
base=Path(__file__).resolve().parent
def load(name):return json.loads((base/(name+'.json')).read_text(encoding='utf8'))
def verify_piezo():
    e=[];r=[]
    m=np.array([.025,.016]);wn=2*np.pi*np.array([90.,124.]);force=np.array([.08,.03j]);C=1e-7
    for row in load('piezo'):
        theta=np.array([.006,.004])*row['scale'];z=np.array([1.,1.5])*row['damping'];w=2*np.pi*np.array(row['frequency']);R=row['load_ohm']
        power=[]
        for wi in w:
            D=np.diag(m*(wn**2-wi**2+1j*2*z*wn*wi))
            M=np.block([[D,-theta[:,None]],[1j*wi*theta[None,:],np.array([[1/R+1j*wi*C]])]])
            s=np.linalg.solve(M,np.r_[force,0j])
            power.append(abs(s[-1])**2/(2*R))
            vel=1j*wi*s[:-1];r.append(abs(.5*np.real(np.vdot(vel,force))-.5*np.dot(2*z*m*wn,abs(vel)**2)-power[-1]))
        e.append(np.max(abs(np.array(power)-row['power'])))
        assert abs(np.dot(row['weights'],power)-row['mean_power_w'])<1e-10
    assert max(e)<1e-10 and max(r)<1e-10
    return dict(cases=len(load('piezo')),power_error_W=float(max(e)),power_balance_W=float(max(r)))
def verify_acoustic():
    m=np.array([.08,.05,.035]);wn=2*np.pi*np.array([190.,310.,520.]);z=np.array([.012,.018,.025]);A=np.array([.025,.012,.005]);F=np.array([1.,.3j,.15])
    errors=[];energy=[]
    for row in load('acoustic'):
        p=[]
        for f in row['frequency']:
            w=2*np.pi*f;g=row['attenuation']+1j*w/343.;Z=1.2*343./np.tanh(g*row['depth'])/.04
            D=np.diag(m*(wn**2-w**2+1j*2*z*wn*w))
            M=np.block([[D,A[:,None]],[-1j*w*Z*A[None,:],np.ones((1,1))]])
            s=np.linalg.solve(M,np.r_[F,0j]);p.append(abs(s[-1]))
            vel=1j*w*s[:-1];U=vel@A
            energy.append(abs(.5*np.real(np.vdot(vel,F))-.5*np.dot(2*z*m*wn,abs(vel)**2)-.5*np.real(s[-1]*U.conj())))
        errors.append(np.max(abs(np.array(p)-row['pressure_abs'])))
    assert max(errors)<1e-7 and max(energy)<1e-9
    return dict(cases=len(load('acoustic')),pressure_error_Pa=float(max(errors)),power_balance_W=float(max(energy)))
def verify_groundwater():
    errors=[];mass=[];draw=[]
    b=8.;porosity=.28;dm=1e-9;alpha=.15
    for row in load('groundwater'):
        e=np.sqrt(np.linspace(.2**2,24.**2,row['n']+1))
        S=np.pi*b*porosity*row['R']*np.diff(e**2)
        Q=row['Q'];lam=row['decay'];g=(2*np.pi*e[1:-1]*b*porosity*dm+alpha*Q)/(.5*(e[2:]-e[:-2]))
        def rhs(_,y):
            c=y[:-2]
            flux=np.r_[Q*c[0],Q*c[1:]+g*np.diff(c),0.]
            return np.r_[np.diff(flux)/S-lam*c,flux[0],lam*(S@c)]
        t=np.array(row['days'])*86400.;u=np.r_[row['initial'],0,0]
        ref=solve_ivp(rhs,(0.,t[-1]),u,t_eval=t,method='BDF',rtol=1e-9,atol=1e-12)
        assert ref.success
        errors.append(max(np.max(abs(ref.y[-2]-row['pumped'])),np.max(abs(ref.y[-1]-row['decayed'])),np.max(abs(ref.y[:-2,-1]-row['final_concentration']))))
        mass.append(np.max(abs(ref.y[:-2,:].T@S+ref.y[-2]+ref.y[-1]-1.)))
        expected=Q/(4*np.pi*.003)*exp1(.2**2*1e-4/(4*.003*t[1:]))
        draw.append(float(np.max(abs(expected-row['drawdown'][1:]))))
    assert max(errors)<1e-6 and max(mass)<1e-8 and max(draw)<1e-12
    return dict(cases=len(load('groundwater')),maximum_reference_difference=float(max(errors)),mass_balance_kg=float(max(mass)),drawdown_error_m=float(max(draw)))
def verify_pcm():
    errors=[];outlet=[];energy=[]
    for row in load('pcm'):
        n=row['n'];m=20/n;cap=row['capacity'];eps=1-np.exp(-row['UA']/(n*cap));t=np.array(row['t']);H=np.full(n,-20000.);rows=[H.copy()];stored=[0.]
        def rhs(Tin,y):
            temperature=313+np.minimum(y,0)/2000+np.maximum(y-180000,0)/2300
            fluid=Tin;rates=[]
            for Tp in temperature:
                q=cap*eps*(fluid-Tp);fluid-=q/cap;rates.append(q/m)
            return np.array(rates),fluid
        charge=row['charge_seconds'];discharge=row['discharge_seconds']
        for start,end,Ti in [(0.,charge,333.),(charge,charge+discharge,293.)]:
            tt=t[(t>start)&(t<=end)]
            sol=solve_ivp(lambda _,h:rhs(Ti,h)[0],(start,end),H,t_eval=tt,method='BDF',rtol=2e-9,atol=1e-5)
            assert sol.success;rows.extend(sol.y.T);H=sol.y[:,-1]
        fields=np.array(rows);errors.append(np.max(abs(fields-row['enthalpy'])))
        outlet.append(max(abs(rhs(Ti,h)[1]-measured) for Ti,h,measured in zip(row['inlet'],fields,row['outlet'])))
        energy.append(np.max(abs(np.asarray(row['fluid_energy'])-np.asarray(row['stored_energy']))))
    assert max(errors)<4. and max(outlet)<.003 and max(energy)<2.
    return dict(cases=len(load('pcm')),enthalpy_error_J_per_kg=float(max(errors)),outlet_error_K=float(max(outlet)),energy_balance_J=float(max(energy)))
checks={'piezo':verify_piezo,'acoustic':verify_acoustic,'groundwater':verify_groundwater,'pcm':verify_pcm}
name=sys.argv[1] if len(sys.argv)>1 else 'all'
assert name=='all' or name in checks
for k,v in checks.items():
    if name in ('all',k): print(k,json.dumps(v()),flush=True)
