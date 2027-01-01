"""Independent mathematical references used in the advanced synthetic studies."""
import math
import numpy as np
from scipy.linalg import expm
from fractions import Fraction

def wave_fixture():
    return dict(v=15.,w=3.,jam=.15,half_length=3000.,time=60.,states=[
        ("backward shock",.015,.1),("forward shock",.008,.055),("two contact waves",.1,.015)],grids=[100,200,400,800])

def wave_reference(edges,left,right,v,w,jam,t):
    crit=w*jam/(v+w)
    flux=lambda q:min(v*q,w*(jam-q))
    if left==right: fronts=[]; states=[left]
    elif left<right: fronts=[(flux(right)-flux(left))/(right-left)*t];states=[left,right]
    elif right>=crit: fronts=[-w*t];states=[left,right]
    elif left<=crit: fronts=[v*t];states=[left,right]
    else: fronts=[-w*t,v*t];states=[left,crit,right]
    values=[]
    for a,b in zip(edges,edges[1:]):
        points=[a]+[x for x in fronts if a<x<b]+[b]
        avg=0.
        for lo,hi in zip(points,points[1:]):
            mid=(lo+hi)/2
            idx=sum(f<=mid for f in fronts)
            avg+=states[idx]*(hi-lo)/(b-a)
        values.append(avg)
    return dict(averages=values,fronts=fronts)

def route_fixture():
    observers=[[0,y] for y in (-18,-12,-6,0,6,12,18)]
    walls=[[[5,-6],[5,-2]],[[10,-1],[10,3]],[[10,8],[10,9]],[[5,1.5],[5,1.75]]]
    return dict(observers=observers,walls=walls,start=[20,-20],end=[20,20],start_time=0,end_time=40,required=5)

def projected_occlusions(observers,start,end,walls,start_time,end_time):
    assert start[0]==end[0] and start[1]!=end[1] and all(o[0]==0 for o in observers)
    T=Fraction(end_time-start_time); a=Fraction(start_time)
    result=[]
    for ox,oy in observers:
        pieces=[]
        for (x,y1),(x2,y2) in walls:
            assert x==x2 and 0<x<start[0]
            f=Fraction(x)/Fraction(start[0])
            # Project sight line to wall x: y_wall = (1-f)*oy+f*y_target.
            y_at_start=(1-f)*Fraction(oy)+f*Fraction(start[1])
            delta=f*(Fraction(end[1])-Fraction(start[1]))
            lo,hi=sorted([(Fraction(y1)-y_at_start)/delta,(Fraction(y2)-y_at_start)/delta])
            lo=max(Fraction(0),lo);hi=min(Fraction(1),hi)
            if lo<=hi:pieces.append((a+T*lo,a+T*hi))
        merged=[]
        for lo,hi in sorted(pieces):
            if merged and lo<=merged[-1][1]:merged[-1][1]=max(merged[-1][1],hi)
            else:merged.append([lo,hi])
        result.append([[float(lo),float(hi)] for lo,hi in merged])
    return result

def route_reference(occlusions,start,end,k):
    events=sorted({start,end,*[t for sensor in occlusions for interval in sensor for t in interval]})
    visible=lambda t:sum(not any(a<=t<=b for a,b in sensor) for sensor in occlusions)
    runs={True:[],False:[]}
    last=None
    for i,t in enumerate(events):
        atoms=[(t,t,True,visible(t)>=k)]
        if i+1<len(events):atoms.append((t,events[i+1],False,visible((t+events[i+1])/2)>=k))
        for a,b,included,ok in atoms:
            if last==ok:runs[ok][-1][1:4]=[b,runs[ok][-1][2],included]
            else:runs[ok].append([a,b,included,included]);last=ok
    return dict(qualified_intervals=runs[True],blind_intervals=runs[False],
                qualified_duration=sum(b-a for a,b,_,_ in runs[True]),blind_duration=sum(b-a for a,b,_,_ in runs[False]),
                longest_qualified=max((b-a for a,b,_,_ in runs[True]),default=0),longest_blind=max((b-a for a,b,_,_ in runs[False]),default=0),
                event_counts=[dict(time=t,visible_count=visible(t)) for t in events],
                segments=[dict(start=a,end=b,visible_count=visible((a+b)/2)) for a,b in zip(events,events[1:])])

def repair_fixture():
    return dict(machines=12,scenarios=[dict(id="normal",failure_rate=.008,repair_rate=.5),dict(id="stress",failure_rate=.015,repair_rate=.4)],
                plans=[dict(id=f"crew-{i}",repairers=i,cost=900*i) for i in (1,2,3,4)],
                horizons=[0,6,24,72],threshold=3,max_ever=.2,max_endpoint=.03)

def ctmc_reference(n,c,lam,mu,horizons,threshold,initial_down=0):
    matrix=np.zeros((n+1,n+1))
    for i in range(n+1):
        if i<n:matrix[i,i+1]=(n-i)*lam
        if i:matrix[i,i-1]=min(i,c)*mu
        matrix[i,i]=-matrix[i].sum()
    stopped=matrix.copy();stopped[threshold:]=0.
    records=[]
    initial=np.eye(n+1)[initial_down]
    for t in horizons:
        p=initial @ expm(matrix*t); absorb=initial @ expm(stopped*t)
        records.append(dict(time=t,probabilities=p.tolist(),endpoint_risk=float(p[threshold:].sum()),
                            ever_risk=float(absorb[threshold:].sum()),mean_down=float(p @ np.arange(n+1))))
    # Stationary reference from global balance equations with normalization.
    a=matrix.T.copy();a[-1]=1;b=np.zeros(n+1);b[-1]=1;p=np.linalg.solve(a,b)
    return dict(records=records,steady_risk=float(p[threshold:].sum()),steady_availability=float(p @ (n-np.arange(n+1))/n))

def heat_fixture():
    return dict(sizes=[24,48,96],length=1.,base=1.,modes=[[1,1,.3,.2],[2,-1,.15,-.4]],u=.55,v=.31,diffusivity=.001,time=.5,schemes=["upwind","koren","weno"])

def heat_reference(n,length,base,modes,u,v,diffusivity,time):
    # Independent complex-exponential cell integrals, not sample-at-centre.
    h=length/n;edges=np.linspace(0,length,n+1)
    field=np.full((n,n),float(base))
    for kx,ky,amp,phase in modes:
        ax=2*math.pi*kx/length;ay=2*math.pi*ky/length
        ix=np.diff(np.exp(1j*ax*edges))/(1j*ax*h) if ax else np.ones(n,dtype=complex)
        iy=np.diff(np.exp(1j*ay*edges))/(1j*ay*h) if ay else np.ones(n,dtype=complex)
        coeff=amp*np.exp(1j*(phase-(ax*u+ay*v)*time)-diffusivity*(ax*ax+ay*ay)*time)
        field+=(coeff*np.outer(iy,ix)).real
    return field

if __name__=="__main__":
    import json
    f=repair_fixture()
    for p in f["plans"]:
        for s in f["scenarios"]:
            a=ctmc_reference(f["machines"],p["repairers"],s["failure_rate"],s["repair_rate"],f["horizons"],f["threshold"])
            print(p["id"],s["id"],round(a["records"][-1]["ever_risk"],6),round(a["records"][-1]["endpoint_risk"],6))
