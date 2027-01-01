"""Standalone independent recalculation of four synthetic studies.
Dependencies: NumPy, SciPy. Run: python verify.py [orbit|mems|sediment|oxygen|all]
"""
from pathlib import Path
import itertools,json,math,sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve_banded
base=Path(__file__).resolve().parent
def load(name):return json.loads((base/(name+'.json')).read_text(encoding='utf8'))
def orbit():
    d=load('orbit');errors=[];balance=[]
    R=6378137.;a=R+500000.;P=2*np.pi*np.sqrt(a**3/3.986004418e14);dt=P/240
    for row in d['rows']:
        beta=np.radians(row['beta']);h=np.arccos(min(1.,np.sqrt(1-(R/a)**2)/np.cos(beta)))
        lo=P/2-P*h/(2*np.pi);hi=P/2+P*h/(2*np.pi)
        T=288.;capacity=row['battery']*3600.;E=.8*capacity;init=E;ts=[T];es=[E];unmet=0.;net=0.
        for cycle,index in itertools.product(range(5),range(240)):
            left=index*dt;right=(index+1)*dt
            lit=1-max(0.,min(hi,right)-max(lo,left))/dt
            G=1361*row['panel']*lit;pv=min(.75,max(0.,.27*(1-.003*(T-298.15))))*G
            wanted=min(25.,max(0.,4*(278-T)))
            load_w=24+wanted
            if pv>=load_w:
                delivered=load_w;added=min(capacity-E,.95*(pv-load_w)*dt);E1=E+added
            else:
                supplied=min(load_w-pv,.95*E/dt);delivered=pv+supplied;E1=E-supplied*dt/.95
            unmet+=max(0.,24-delivered)*dt/3600
            # Total heat = absorbed power + Earth input - net electrical storage rate.
            heat=.75*G+8-(E1-E)/dt
            def rad(x):return .82*5.670374419e-8*row['radiator']*(x**4-3**4)
            mid=T+dt*(heat-rad(T))/12000
            T+=dt*(heat-rad(mid))/6000
            net+=(.75*G+8-rad(mid))*dt
            E=E1;ts.append(T);es.append(E)
        errors.append(max(abs(min(ts[-241:])-row['tmin']),abs(max(ts[-241:])-row['tmax']),abs(min(es[-241:])/capacity-row['socmin']),abs(unmet-row['base_unmet_wh']),abs((hi-lo)-row['eclipse_s'])))
        balance.append(abs(6000*(T-288)+E-init-net))
    assert max(errors)<1e-7 and max(balance)<1e-5
    return dict(cases=len(errors),max_reported_quantity_difference=max(errors),energy_J=max(balance))
def mems():
    d=load('mems');m=2e-10;k=12.;A=1e-8;epsilon=8.8541878128e-12;f0=np.sqrt(k/m)/(2*np.pi);f=np.linspace(.1*f0,1.5*f0,301)
    errors=[];traj=[];hit_errors=[]
    for row in d['rows']:
        lam=4/27*row['bias']**2
        y=brentq(lambda x:x*(1-x)**2-lam,0.,1/3)
        stiff=(1-3*y)/(1-y);w=2*np.pi*f
        mag=1/abs(k*stiff-m*w*w+2j*row['zeta']*np.sqrt(k*m)*w)
        v=np.sqrt(8*k*row['gap']**3/(27*epsilon*A))
        errors.append(max(abs(v-row['static_voltage']),abs(f0*np.sqrt(stiff)-row['frequency']),abs(f[np.argmax(mag)]-row['peak_hz']),abs(max(mag)-row['peak_compliance'])))
    for row in d['traces']:
        lam=row['lam'];z=row['zeta']
        def rhs(t,x):return [x[1],lam/max(1-x[0],.025)**2-x[0]-2*z*x[1]]
        def event(t,x):return x[0]-.95
        event.terminal=True;event.direction=1
        sol=solve_ivp(rhs,(0,60),[0.,0.],method='BDF',rtol=1e-10,atol=1e-12,events=event,dense_output=True,max_step=.1)
        assert sol.success and bool(len(sol.t_events[0]))==row['contact']
        if row['contact']:hit_errors.append(abs(sol.t_events[0][0]-row['event_time']))
        else:traj.append(max(abs(sol.sol(row['tau'])[0]-row['y'])))
    assert max(errors)<1e-6 and max(traj)<2e-6 and max(hit_errors)<2e-5
    return dict(cases=len(errors),trajectory_cases=len(d['traces']),max_static_difference=max(errors),max_BDF_displacement_error=max(traj),max_event_time_error=max(hit_errors))
def sediment():
    d=load('sediment');errors=[];mass=[];linear=[]
    for r in d['rows']:
        n=r['n'];dx=20/n;x=(np.arange(n)+.5)*dx;k=2*np.pi/20;solid=.6;q=r['q'];grain=r['grain'];nu=r['nu']
        u=.04*np.sinc(1/n)*np.sin(k*x);initial=u.copy()
        scale=8*np.sqrt(1.65*9.81*grain**3)
        def flux(z):
            h=.8-z;theta=.025**2*q**2/(1.65*grain*h**(7/3))
            excess=np.maximum(theta-.047,0)
            return scale*excess**1.5,scale*1.5*np.sqrt(excess)*(7/3)*theta/h
        def rhs(z):
            qb,_=flux(z);face=qb-solid*nu*(np.roll(z,-1)-z)/dx
            return (np.roll(face,1)-face)/(solid*dx)
        c=flux(0.)[1]/solid
        angle=[0.];amps=[];t=0.
        for target in [0.,1000.,3000.,6000.]:
            while t<target:
                rate=max(flux(u)[1])/(solid*dx)+2*nu/dx**2
                dt=min(target-t,.5/rate if rate else math.inf)
                a=u+dt*rhs(u);u=(u+a+dt*rhs(a))/2;t=min(target,t+dt)
            projection=np.dot(u,np.exp(-1j*k*x));angle.append(np.angle(projection/np.dot(initial,np.exp(-1j*k*x))))
            amps.append(2*abs(projection)/n)
        shift=-np.unwrap(angle)[-1]/k
        exact=.04*np.sinc(1/n)*np.exp(-nu*k*k*6000)*np.sin(k*(x-c*6000))
        l2=np.sqrt(np.mean((u-exact)**2))
        errors.append(max(abs(shift-r['shift']),abs(amps[-1]-r['amplitude']),abs(l2-r['linear_l2'])))
        mass.append(abs(np.mean(u-initial)));linear.append(l2)
    assert max(errors)<1e-9 and max(mass)<1e-12
    return dict(cases=len(errors),max_quantity_difference=max(errors),mean_bed_residual_m=max(mass),largest_linear_mismatch_m=max(linear))
def shell(radius,D,vmax,km,bulk,film,n):
    # Independent tridiagonal flux discretisation. Conductances and volumes in radial units.
    edges=np.linspace(0.,1.,n+1);x=(edges[:-1]+edges[1:])/2
    vol=np.diff(edges**3)/3;g=edges[1:-1]**2/np.diff(x)
    bi=film*radius/D;outer=1/(1-x[-1]+1/bi)
    alpha=radius**2*vmax/(D*bulk);kappa=km/bulk
    diag=np.r_[g,outer]+np.r_[0,g]
    u=np.zeros(n)
    for _ in range(100):
        res=diag*u+alpha*vol*u/(kappa+u)
        res[:-1]-=g*u[1:];res[1:]-=g*u[:-1];res[-1]-=outer
        ab=np.zeros((3,n));ab[0,1:]=-g;ab[2,:-1]=-g;ab[1]=diag+alpha*vol*kappa/(kappa+u)**2
        step=solve_banded((1,1),ab,-res);u+=step
        if max(abs(step))<1e-11:break
    else:raise RuntimeError('Newton did not converge')
    centre=np.clip((9*u[0]-u[1])/8,0.,1.)*bulk
    surface=(1-outer*(1-u[-1])/bi)*bulk
    uptake=4*np.pi*radius**3*vmax*np.dot(vol,u/(kappa+u))
    influx=4*np.pi*radius*D*bulk*outer*(1-u[-1])
    return centre,surface,uptake,abs(influx-uptake)
def oxygen():
    d=load('oxygen');p=d['parameters'];errors=[];balances=[];roots=[]
    for r in d['rows']:
        c,s,q,b=shell(r['radius'],p['D'],r['vmax'],p['km'],p['bulk'],r['film'],r['n'])
        errors.append(max(abs(c-r['center']),abs(s-r['surface'])))
        balances.append(b)
    for r in d['critical']:
        def f(R):return shell(R,p['D'],r['vmax'],p['km'],p['bulk'],r['film'],64)[0]-p['threshold']
        root=brentq(f,.95*r['radius'],1.05*r['radius'],xtol=1e-10)
        roots.append(abs(root-r['radius']))
    assert max(errors)<1e-9 and max(balances)<1e-20 and max(roots)<1e-9
    return dict(cases=len(errors),critical_radius_cases=len(roots),max_concentration_error_mol_m3=max(errors),mass_balance_mol_s=max(balances),max_radius_difference_m=max(roots))
if __name__=='__main__':
    names=['orbit','mems','sediment','oxygen'] if len(sys.argv)==1 or sys.argv[1]=='all' else [sys.argv[1]]
    for name in names:print(name,json.dumps(globals()[name]()),flush=True)
