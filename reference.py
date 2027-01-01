"""Standalone synthetic data and independent oracles for three case studies.
No dependencies beyond the Python standard library. All data is fictional.
"""
import math
import random
import sqlite3
from fractions import Fraction
from itertools import combinations

BASE_HOURLY=[4,3,2,2,4,9,16,24,30,27,18,14,20,26,25,22,30,32,30,22,15,8,5,3]

def queue_fixture():
    scenarios=[]
    for si,name in enumerate(("normal","morning_surge","evening_surge","slow_service")):
        rng=random.Random(20270101+si)
        counts=[n+(n//3 if (name=="morning_surge" and 6<=h<=10) or (name=="evening_surge" and 15<=h<=19) else 0) for h,n in enumerate(BASE_HOURLY)]
        arrivals=[]; services=[]
        for h,n in enumerate(counts):
            arrivals.extend(h*3600+t for t in sorted(rng.randrange(120,3151) for _ in range(n)))
            services.extend(rng.randrange(100,421)+(80 if name=="slow_service" else 0) for _ in range(n))
        scenarios.append(dict(id=name,arrivals=arrivals,services=services,road_times=list(range(0,86401,3600)),
                              road_arrival_rates=[n/128 for n in counts],initial_queue=0))
    plans=[]
    for name,base,extras,rate in (("lean",1,0,.125),("base",2,0,.1875),("peak",2,1,.25),("high",3,0,.25),("adaptive",2,2,.3125),("reserve",4,0,.375),("extended",4,1,.3125),("max",5,0,.375)):
        schedule=[[[h*3600,(h+8)*3600]] for h in (0,8,16) for _ in range(base)]
        schedule += [[[a*3600,b*3600]] for a,b in ((6,11),(15,21)) for _ in range(extras)]
        hours=sum((b-a)//3600 for intervals in schedule for a,b in intervals)
        cost=hours*18+int(rate*3200)
        plans.append(dict(id=name,cost=cost,schedules=schedule,allow_overtime=False,road_service_rates=[rate]*24))
    targets=dict(wait_threshold=180,min_sla=.9,max_unserved=0,max_overtime=0,max_peak_queue=180,max_final_queue=0,max_delay=2_000_000)
    return scenarios,plans,targets

def dispatch_reference(arrivals,services,schedules):
    free=[0]*len(schedules); last=0; result=[None]*len(arrivals)
    for idx in sorted(range(len(arrivals)),key=lambda i:(arrivals[i],i)):
        eligible=[]
        for server,intervals in enumerate(schedules):
            for begin,end in intervals:
                start=max(arrivals[idx],last,free[server],begin)
                if start+services[idx]<=end:
                    eligible.append((start,server))
        if eligible:
            start,server=min(eligible)
            result[idx]=(start,server)
            free[server]=start+services[idx]; last=start
    return result

def fluid_reference(times,arrival,capacity,initial):
    # Exact rational running net-flow minimum (Skorokhod reflection).
    net=Fraction(initial); floor=min(Fraction(0),net); area=Fraction(0); peak=net-floor
    for h,a,s in zip((b-a for a,b in zip(times,times[1:])),arrival,capacity):
        slope=Fraction(a)-Fraction(s); q0=net-floor; finish=net+slope*h
        next_floor=min(floor,finish); q1=finish-next_floor
        if finish<floor:
            area+=q0*q0/(-2*slope)
        else:
            area+=(q0+q1)*h/2
        peak=max(peak,q1); net=finish; floor=next_floor
    return float(peak),float(net-floor),float(area)

def queue_reference(scenarios,plans,targets):
    reports={}; feasible=[]
    for plan in plans:
        per={}
        for s in scenarios:
            jobs=dispatch_reference(s["arrivals"],s["services"],plan["schedules"])
            sla=sum(j is not None and j[0]-a<=targets["wait_threshold"] for j,a in zip(jobs,s["arrivals"]))/len(jobs)
            peak,final,delay=fluid_reference(s["road_times"],s["road_arrival_rates"],plan["road_service_rates"],s["initial_queue"])
            per[s["id"]]=dict(sla=sla,unserved=sum(j is None for j in jobs),overtime=0,peak_queue=peak,final_queue=final,delay=delay)
        reports[plan["id"]]=per
        if all(m["sla"]>=targets["min_sla"] and m["unserved"]<=targets["max_unserved"] and m["overtime"]<=targets["max_overtime"] and m["peak_queue"]<=targets["max_peak_queue"] and m["final_queue"]<=targets["max_final_queue"] and m["delay"]<=targets["max_delay"] for m in per.values()):
            feasible.append((plan["cost"],plan["id"]))
    return dict(selected=min(feasible)[1] if feasible else None,feasible=[p[1] for p in sorted(feasible)],metrics=reports)

def sensor_fixture():
    # Four sealed rectangular rooms, 31 x 14 cells at 1 metre per cell.
    grid=[[int(x in (7,15,23)) for x in range(31)] for _ in range(14)]
    candidates=[];targets=[]
    for zone in range(4):
        x0=8*zone
        targets.extend([[x0+x,y] for x in (1,3,5) for y in (1,4,9,12)])
        for suffix,x,y,p,cost,active in (("A",1.5,2.5,.65,480,[True,True,False,True,True,True]),
                                         ("B",3.5,6.5,.94,700,[True]*6),
                                         ("C",5.5,10.5,.97,850,[True]*6)):
            candidates.append(dict(id=f"R{zone+1}{suffix}",cost=cost+zone*35,sensor=dict(x=x0+x,y=y,heading=0,half_fov=math.pi,range=20),probability=p,active=active))
    requirements=dict(detections=1,min_probability=.9,minimum_dwell=86400,maximum_gap=0,survive_one_failure=True,budget=None)
    return grid,candidates,list(range(0,86401,14400)),targets,requirements

def sensor_reference(grid,candidates,times,targets,requirements):
    # For this fixture only: a wall spans the entire grid height, so visibility
    # equals same-room membership. Every within-room target is within range.
    room=lambda x: int(x)//8
    coverage=[[j for j,(x,y) in enumerate(targets) if room(x)==room(c["sensor"]["x"])] for c in candidates]
    best=None; tested=0
    for n in range(len(candidates)+1):
        for chosen in combinations(range(len(candidates)),n):
            tested+=1
            cost=sum(candidates[i]["cost"] for i in chosen)
            if best is not None and cost>best[0]: continue
            if requirements["budget"] is not None and cost>requirements["budget"]:continue
            outages=[None,*chosen] if requirements["survive_one_failure"] else [None]
            good=True
            for f in outages:
                for interval in range(len(times)-1):
                    for zone in range(4):
                        p=1-math.prod(1-candidates[i]["probability"] for i in chosen if i!=f and room(candidates[i]["sensor"]["x"])==zone and candidates[i]["active"][interval])
                        if p<requirements["min_probability"]:
                            good=False;break
                    if not good:break
                if not good:break
            if good:
                rank=(cost,n,chosen)
                if best is None or rank<best:best=rank
    return dict(cost=best[0] if best else None,selected=[candidates[i]["id"] for i in best[2]] if best else None,
                coverage=coverage,subsets_tested=tested)

def database_rows(n=30000):
    return [dict(id=i,name="item-"+str(i),amount=(i*137)%100000,dept=i%12,status="active") for i in range(1,n+1)]

def sqlite_reference(source,target):
    # SQL aggregation uses a raw target bag so duplicate IDs are retained.
    with sqlite3.connect(":memory:") as conn:
        for table,rows in (("s",source),("t",target)):
            conn.execute(f"CREATE TABLE {table}(id INTEGER,name TEXT,amount INTEGER,dept INTEGER,status TEXT)")
            conn.executemany(f"INSERT INTO {table} VALUES (?,?,?,?,?)",([r[k] for k in ("id","name","amount","dept","status")] for r in rows))
            conn.execute(f"CREATE INDEX {table}_idx ON {table}(id)")
        counts={}
        counts["duplicate_key"]=sum(conn.execute(f"SELECT COALESCE(SUM(n),0) FROM (SELECT COUNT(*) n FROM {table} GROUP BY id HAVING COUNT(*)>1)").fetchone()[0] for table in ("s","t"))
        counts["missing"]=conn.execute("SELECT COUNT(*) FROM (SELECT id FROM s GROUP BY id HAVING COUNT(*)=1 EXCEPT SELECT id FROM t)").fetchone()[0]
        counts["extra"]=conn.execute("SELECT COUNT(*) FROM (SELECT id FROM t GROUP BY id HAVING COUNT(*)=1 EXCEPT SELECT id FROM s)").fetchone()[0]
        joined="FROM s JOIN t USING(id) WHERE s.id IN (SELECT id FROM s GROUP BY id HAVING COUNT(*)=1) AND t.id IN (SELECT id FROM t GROUP BY id HAVING COUNT(*)=1)"
        equality=" AND ".join("s."+k+" IS t."+k for k in ("name","amount","dept","status"))
        counts["unchanged"]=conn.execute("SELECT COUNT(*) "+joined+" AND "+equality).fetchone()[0]
        counts["changed"]=conn.execute("SELECT COUNT(*) "+joined+" AND NOT ("+equality+")").fetchone()[0]
        counts.update(missing_key=0,null_key=0)
        return counts

def sqlite_roundtrip(n=30000,include_snapshot=False):
    rows=database_rows(n)
    with sqlite3.connect(":memory:") as conn:
        conn.execute("CREATE TABLE old(id INTEGER PRIMARY KEY,name TEXT NOT NULL,amount INTEGER NOT NULL,dept INTEGER NOT NULL)")
        conn.executemany("INSERT INTO old VALUES (?,?,?,?)",([r[k] for k in ("id","name","amount","dept")] for r in rows))
        conn.execute("CREATE TABLE new(id INTEGER PRIMARY KEY,name TEXT NOT NULL,amount INTEGER NOT NULL,dept INTEGER NOT NULL,status TEXT NOT NULL)")
        conn.execute("INSERT INTO new SELECT id,name,amount,dept,'active' FROM old")
        conn.execute("CREATE TABLE recovered(id INTEGER PRIMARY KEY,name TEXT NOT NULL,amount INTEGER NOT NULL,dept INTEGER NOT NULL)")
        conn.execute("INSERT INTO recovered SELECT id,name,amount,dept FROM new")
        a=conn.execute("SELECT COUNT(*) FROM (SELECT * FROM old EXCEPT SELECT * FROM recovered)").fetchone()[0]
        b=conn.execute("SELECT COUNT(*) FROM (SELECT * FROM recovered EXCEPT SELECT * FROM old)").fetchone()[0]
        result=dict(source_rows=conn.execute("SELECT COUNT(*) FROM old").fetchone()[0],target_rows=conn.execute("SELECT COUNT(*) FROM new").fetchone()[0],
                    recovered_rows=conn.execute("SELECT COUNT(*) FROM recovered").fetchone()[0],roundtrip_differences=a+b)
        if include_snapshot:
            result["target_snapshot"]=[dict(zip(("id","name","amount","dept","status"),row)) for row in conn.execute("SELECT id,name,amount,dept,status FROM new ORDER BY id")]
        return result

def database_fault(source):
    rows=[dict(r) for r in source]
    rows.pop(4999)
    rows[9999]["amount"]+=1
    rows.append(dict(rows[14999]))
    rows.append(dict(rows[-2],id=35000))
    return rows

if __name__=="__main__":
    import json
    q=queue_reference(*queue_fixture()); s=sensor_reference(*sensor_fixture()); rows=database_rows()
    result=dict(queue=q,sensor=s,database=dict(normal=sqlite_reference(rows,rows),fault=sqlite_reference(rows,database_fault(rows)),roundtrip=sqlite_roundtrip()))
    print(json.dumps(result,indent=2))
