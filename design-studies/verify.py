from pathlib import Path
import json,itertools,sys,math
import numpy as np
from scipy.linalg import eigh_tridiagonal,solve
from scipy.optimize import brentq,least_squares
from scipy.special import erfc,erfcx
base=Path(__file__).resolve().parent
def data(name):return json.loads((base/(name+'.json')).read_text(encoding='utf8'))
def resistance(w,h,L,mu):
    a,b=sorted((w,h),reverse=True);odd=np.arange(1,2000,2,dtype=float)
    return 12*mu*L/(a*b**3*(1-192*b/(a*np.pi**5)*np.sum(np.tanh(odd*np.pi*a/(2*b))/odd**5)))
def thermal_reference(row,spot,nu,nx):
    n=row['n'];L=.035;W=.018;h=row['height'];pitch=W/n;dx=L/nx
    y=(np.arange(n)+.5)/n;x=(np.arange(nx)+.5)/nx
    w=pitch*row['fraction']*(1+row.get('spread',0)*(1-2*y))
    R=np.array([resistance(v,h,L,.00089) for v in w]);Q=row['flow_lpm']/60000;pressure=Q/sum(1/R);flow=pressure/R;C=997*4180*flow
    xc,yc=(.78,.5) if spot=='rear' else (.65,.18)
    gx=np.exp(-.5*((x-xc)/.16)**2);gy=np.exp(-.5*((y-yc)/.17)**2);power=100*(.45/(nx*n)+.55*np.outer(gx/gx.sum(),gy/gy.sum()))
    # Independent elimination of downstream fluid temperatures into a solid-only matrix.
    def lap(n,conductance):
        a=np.zeros((n,n))
        for i in range(n-1):a[i,i]+=conductance;a[i+1,i+1]+=conductance;a[i,i+1]-=conductance;a[i+1,i]-=conductance
        return a
    A=np.kron(lap(nx,.3*pitch/dx),np.eye(n))+np.kron(np.eye(nx),lap(n,.3*dx/pitch))
    u=nu*.6/(2*w*h/(w+h))*2*(w+h)*dx
    for j in range(n):
        d=np.exp(-u[j]/C[j]);block=np.eye(nx)
        for i in range(1,nx):block[i,:i]=-(1-d)*d**np.arange(i-1,-1,-1)
        A[j::n,j::n]+=C[j]*(1-d)*block
    T=solve(A,power.ravel(),assume_a='gen').reshape(nx,n)+298
    return float(T.max()),pressure,pressure*Q
def verify_cooling():
    d=data('cooling');errors=[];balance=[]
    for row in d['rows']+d['refine']:
        result=[thermal_reference(row,s,u,row.get('nx',24)) for s,u in itertools.product(['rear','edge'],[3.2,4.,4.8])]
        errors.append(max(abs(max(x[0] for x in result)-row['worst_peak']),abs(result[0][1]-row['pressure'])))
        balance.append(abs(result[0][2]-row['pump_w']))
    R=resistance(50e-6,50e-6,.04,1.0016e-3)/3.6e11
    assert max(errors)<1e-4 and max(balance)<1e-8 and abs(R-506.7)<.1
    return dict(designs=len(d['rows']),refined=len(d['refine']),comparisons=(len(d['rows'])+len(d['refine']))*6,maximum_absolute_quantity_error=max(errors),pump_error_W=max(balance),published_resistance=R)
def fourpoint(a):
    points=[]
    for x in a:
        if points and x==points[-1]:continue
        if len(points)>1 and (points[-1]-points[-2])*(x-points[-1])>0:points[-1]=x
        else:points.append(x)
    stack=[];cycles=[]
    for x in points:
        stack.append(x)
        while len(stack)>=4:
            a,b,c,d=stack[-4:];inner=abs(c-b)
            if inner>min(abs(b-a),abs(d-c)):break
            cycles.append((inner,(b+c)/2,1.));del stack[-3:-1]
    cycles.extend((abs(b-a),(a+b)/2,.5) for a,b in zip(stack,stack[1:]))
    return cycles
def verify_fatigue():
    d=data('fatigue');err=[];peak=[]
    for row in d['rows']:
        f=np.array([row['speed'],2*row['speed']]);w=2*np.pi*f;wn=2*np.pi*np.array([60.,110.]);alpha=2*row['zeta']*wn[0]
        H=np.sum(np.array([8e4,-5e4])[:,None]/(wn[:,None]**2-w[None,:]**2+1j*w[None,:]*alpha),axis=0)
        t=np.linspace(0,4,int(np.ceil(4*max(f)*48))+1)
        stress=row['mean']+np.real(np.exp(2j*np.pi*np.outer(t,f))@(H*np.array([4.,1.4])))
        damage=math.fsum(count/1e6*(span/2/(1-max(mean,0)/500)/100)**4 for span,mean,count in fourpoint(stress))
        err.append(abs(damage-row['damage']));peak.append(abs(max(stress)-row['peak']))
    assert max(err)<1e-10 and max(peak)<1e-8
    return dict(cases=len(err),max_damage_error=max(err),max_peak_MPa_error=max(peak))
def recursive(f,z,length,loss,load):
    gam=(loss+2j*np.pi*f/2e8)*length
    ch=np.cosh(gam);sh=np.sinh(gam)
    right=np.full(f.shape,load,dtype=complex);right_imp=[]
    for zi in z[::-1]:
        right_imp.append(right);right=(ch*right+zi*sh)/(sh*right/zi+ch)
    refl=abs((right-50)/(right+50))**2
    voltage=2*np.sqrt(50)*right/(right+50)
    for zi,term in zip(z,right_imp[::-1]):voltage=voltage/(ch+zi*sh/term)
    return refl,abs(voltage)**2/load
def rf_objective(z,ls,f):
    corners=[recursive(f*1e9,np.array(z)*(1+dz),.05*ls*(1+dl),.45,load) for dz,dl,load in itertools.product([-.03,.03],[-.03,.03],[85.,100.,115.])]
    R=np.max([a for a,b in corners],axis=0);D=np.min([b for a,b in corners],axis=0);mask=(f>=.8)&(f<=1.2)
    return max(R[mask]),min(D[mask])
def verify_rf():
    d=data('rf');errors=[]
    for r in d['rows']:
        R,D=rf_objective(r['z'],r['length_scale'],np.linspace(.6,1.4,161));errors.append(max(abs(R-r['objective']),abs(D-r['delivery_min'])))
    for r in d['traces']:
        R,D=rf_objective(r['z'],r['length_scale'],np.linspace(.6,1.4,641));errors.append(max(abs(R-r['fine_objective']),abs(D-r['fine_delivery'])))
    assert max(errors)<1e-10
    return dict(candidates=len(d['rows']),refined=len(d['traces']),max_power_fraction_error=max(errors))
def fv_truth(t,x,alpha,bi):
    n=120;dx=1/n;s=(np.arange(n)+.5)*dx
    g=1/(1/bi+dx/2);diagonal=np.full(n,2/dx**2);diagonal[0]=1/dx**2;diagonal[-1]=1/dx**2+g/dx
    lam,V=eigh_tridiagonal(diagonal,np.full(n-1,-1/dx**2))
    th=(np.exp(-np.outer(t*alpha/.005**2,lam))*np.sum(V,axis=0))@V.T
    return 295+55*np.array([np.interp(x,np.r_[0,s,1],np.r_[(9*u[0]-u[1])/8,u,u[-1]/(1+bi*dx/2)]) for u in th])
def slab(t,x,alpha,bi):
    fo=t*alpha/.005**2;theta=np.ones((len(t),len(x)));late=fo>=.02
    if np.any(late):
        root=np.array([brentq(lambda q:q*np.sin(q)-bi*np.cos(q),i*np.pi,i*np.pi+np.pi/2,xtol=1e-15) for i in range(40)])
        coef=4*np.sin(root)/(2*root+np.sin(2*root));theta[late]=(np.exp(-np.outer(fo[late],root*root))*coef)@np.cos(np.outer(root,x))
    if np.any(~late):
        q=np.sqrt(fo[~late])[:,None]
        def h(s):
            z=s[None,:]/(2*q)
            return erfc(z)-np.exp(-z*z)*erfcx(z+bi*q)
        theta[~late]=1-h(1-x)-h(1+x)
    return 295+55*theta
def verify_inverse():
    d=data('inverse');errors=[];refit=[]
    layouts={'center':[0.],'surface':[1.],'pair':[0.,1.]}
    for r in d['rows']:
        t=np.linspace(.5,r['horizon'],16);x=np.array(layouts[r['layout']])
        truth=fv_truth(t,x,1e-6,r['bi_true']);obs=truth+np.random.default_rng(r['seed']).normal(0,r['sigma'],truth.shape)
        def residual(p):return ((slab(t,x,*np.exp(p))-obs)/r['sigma']).ravel()
        p=np.log([r['alpha'],r['bi']]);chi=np.sum(residual(p)**2);errors.append(abs(chi-r['chi2']))
        if not r['warnings'] and r['seed']==0:
            fit=least_squares(residual,np.log([.8e-6,.8]),bounds=(np.log([1e-9,1e-3]),np.log([1e-5,1e3])),max_nfev=100,ftol=1e-10,xtol=1e-10,gtol=1e-10)
            refit.append(max(abs(fit.x-p)))
    assert max(errors)<1e-5 and max(refit)<1e-3
    return dict(cases=len(errors),independent_refits=len(refit),maximum_chi_square_difference=max(errors),max_reliable_log_parameter_difference=max(refit))
if __name__=='__main__':
    names=['cooling','fatigue','rf','inverse'] if len(sys.argv)==1 or sys.argv[1]=='all' else [sys.argv[1]]
    for n in names:print(n,json.dumps(globals()['verify_'+n]()),flush=True)
