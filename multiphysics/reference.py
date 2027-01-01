"""Independent calculations for five multiphysics experiments (synthetic inputs)."""
import math
import numpy as np
from scipy.linalg import expm
from scipy.optimize import root,brentq
from scipy.integrate import solve_ivp

def section_ref(edges,E,alpha,delta,width):
    """Mechanical section matrix and thermal load by Gaussian quadrature."""
    z0=(edges[0]+edges[-1])/2
    points,weights=np.polynomial.legendre.leggauss(3)
    K=np.zeros((2,2));b=np.zeros(2)
    for i,(l,r) in enumerate(zip(edges[:-1],edges[1:])):
        for q,w in zip(points,weights):
            z=(l+r)/2+(r-l)/2*q-z0
            v=np.array([1.,z])
            fac=E[i]*width*(r-l)/2*w
            K+=fac*np.outer(v,v);b+=fac*alpha[i]*delta[i]*v
    return np.linalg.solve(K,b)

def conductive_matrix(edges,k,left,right,area=1.,h=None):
    """Explicit conductance matrix and boundary loads, independent construction."""
    dx=np.diff(edges);k=np.asarray(k);n=len(k)
    A=np.zeros((n,n));b=np.zeros(n)
    for i in range(n-1):
        g=area/(dx[i]/(2*k[i])+dx[i+1]/(2*k[i+1]))
        A[i,i]+=g; A[i+1,i+1]+=g;A[i,i+1]-=g;A[i+1,i]-=g
    for i,T in ((0,left),(n-1,right)):
        g=area/(dx[i]/(2*k[i])+(0 if h is None else 1/h))
        A[i,i]+=g;b[i]+=g*T
    return A,b

def heat_reference(edges,k,rc,left,right,reference,duration=None):
    """Exact steady resistance or matrix-exponential semidiscrete transient."""
    edges=np.asarray(edges);k=np.asarray(k);rc=np.asarray(rc);dx=np.diff(edges)
    A,b=conductive_matrix(edges,k,left,right)
    steady=np.linalg.solve(A,b)
    if duration is None:
        return steady
    C=rc*dx
    return steady+expm(-A/C[:,None]*duration)@(np.full(len(k),reference)-steady)

def pipe_flow_ref(head,length,diameter,nu):
    return math.pi*9.80665*diameter**4*head/(128*nu*length)

def exchanger_profile(hot_in,cold_in,Ch,Cc,ua,arrangement,x):
    """Exact continuous two-stream linear ODE via independent matrix exponential."""
    M=np.array([[-ua/Ch,ua/Ch],[ua/Cc,-ua/Cc]])
    if arrangement=="counterflow":
        M[1]*=-1
        P=expm(M)
        cold_at_zero=(cold_in-P[1,0]*hot_in)/P[1,1]
    else:
        cold_at_zero=cold_in
    return np.array([expm(M*t)@np.array([hot_in,cold_at_zero]) for t in x])

def resistor_ref(f):
    n=f["cells"];dx=f["length"]/n
    edges=np.linspace(0,f["length"],n+1)
    ambient=f["ambient"];area=f["area"]
    K,b=conductive_matrix(edges,np.full(n,f["conductivity"]),ambient,ambient,area,f["h"])
    factor=np.asarray(f.get("source_factors") or [1.]*n)
    R0=f["R0"]*factor/factor.sum()
    def calc(T):
        R=R0*(1+f["alpha"]*(T-ambient))
        I=f["voltage"]/R.sum()
        return I,I*I*R
    def residual(T):
        return K @ T-b-calc(T)[1]
    out=root(residual,np.full(n,ambient+5),tol=1e-10)
    if np.max(abs(residual(out.x)))>1e-9:
        raise ValueError("independent heat/circuit residual")
    return out.x,calc(out.x)[0]

def current_ref(times,I,R0,alpha,G,C):
    return solve_ivp(lambda t,y:[(I*I*R0*(1+alpha*y[0])-G*y[0])/C],(0,max(times)),[0.],t_eval=times,rtol=1e-11,atol=1e-12,method="DOP853").y[0]

def reactor_ref(f):
    tau,Tf,Tc,kref,Tref,B,beta,gamma=[f[k] for k in ("tau","Tf","Tc","kref","Tref","B","beta","gamma")]
    lo=(Tf+gamma*tau*Tc)/(1+gamma*tau)
    hi=lo+beta/(1+gamma*tau)
    def fun(T):
        k=kref*np.exp(B*(1/Tref-1/T))
        x=1/(1+tau*k)
        return (Tf-T)/tau+beta*k*x-gamma*(T-Tc)
    if hi==lo:return np.array([lo])
    grid=np.linspace(lo,hi,4001);values=fun(grid)
    z=[]
    for i in range(len(grid)-1):
        if values[i]==0:z.append(grid[i])
        if values[i]*values[i+1]<0:z.append(brentq(fun,grid[i],grid[i+1],xtol=1e-12))
    if values[-1]==0:z.append(grid[-1])
    return np.array(z)

def reactor_trajectory(f,initial,times):
    tau,Tf,Tc,kref,Tref,B,beta,gamma=[f[k] for k in ("tau","Tf","Tc","kref","Tref","B","beta","gamma")]
    def rhs(t,y):
        x,T=y;k=kref*math.exp(B*(1/Tref-1/T))
        return [(1-x)/tau-k*x,(Tf-T)/tau+beta*k*x-gamma*(T-Tc)]
    return solve_ivp(rhs,(0,times[-1]),initial,t_eval=times,rtol=1e-11,atol=1e-12,method="BDF").y

def optical_matrix(f,temperature):
    delta=temperature-f["ambient"]
    indices=np.array(f["index_real"])+delta*np.array(f["dn_dT"])+1j*np.array(f["index_imag"])
    ds=np.array(f["thickness"])*(1+delta*np.array(f["expansion"]))
    M=np.eye(2,dtype=complex)
    for n,d in zip(indices,ds):
        phase=2*np.pi*n*d/f["wavelength"]
        M=M @ np.array([[np.cos(phase),-1j*np.sin(phase)/n],[-1j*n*np.sin(phase),np.cos(phase)]])
    n0=1.;ns=f["substrate"]
    den=n0*M[0,0]+n0*ns*M[0,1]+M[1,0]+ns*M[1,1]
    r=(n0*M[0,0]+n0*ns*M[0,1]-M[1,0]-ns*M[1,1])/den
    t=2*n0/den
    R=abs(r)**2;T=ns/n0*abs(t)**2
    return np.array([R,T,1-R-T])

def optical_equilibrium(f):
    def fun(T):
        loss=f["h"]*(T-f["ambient"])+f["eps"]*5.670374419e-8*(T**4-f["sky"]**4)
        return loss-f["irradiance"]*optical_matrix(f,T)[2]
    return brentq(fun,min(f["ambient"],f["sky"]),1500,xtol=1e-11)

