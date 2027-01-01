"""Independently validate the published numerical studies (numpy, scipy)."""
import json,math
from pathlib import Path
import numpy as np
from reference import wave_reference,projected_occlusions,route_reference,ctmc_reference,heat_reference

def main():
    d=json.loads((Path(__file__).parent/"results.json").read_text(encoding="utf-8"))
    f=d["wave"]["fixture"];n=0
    for row in d["wave"]["profiles"]:
        dx=row["dx"];edges=[x-dx/2 for x in row["centres"]]+[row["centres"][-1]+dx/2]
        a=wave_reference(edges,row["left"],row["right"],f["v"],f["w"],f["jam"],f["time"])
        assert np.allclose(a["averages"],row["analytic"],atol=1e-12,rtol=0)
        assert np.allclose(a["fronts"],[w["position"] for w in row["waves"]],atol=1e-10)
        err=np.abs(np.array(row["numerical"])-np.array(a["averages"]))
        assert math.isclose(float(err.sum()*dx),row["l1_vehicles"],abs_tol=1e-9)
        n+=len(a["averages"])
    f=d["route"]["fixture"];a=projected_occlusions(f["observers"],f["start"],f["end"],f["walls"],f["start_time"],f["end_time"])
    assert a==d["route"]["actual"]["occlusions"]
    assert route_reference(a,f["start_time"],f["end_time"],f["required"])==d["route"]["actual"]["sweep"]
    for row in d["route"]["thresholds"]:
        r=route_reference(a,0,40,row["required"])
        assert r["qualified_duration"]==row["qualified_duration"] and r["longest_blind"]==row["longest_blind"]
    m=0
    for fixture,result in ((d["repair"]["fixture"],d["repair"]["baseline"]),(d["repair"]["mitigated_fixture"],d["repair"]["mitigated"])):
        for p in fixture["plans"]:
            for s in fixture["scenarios"]:
                ref=ctmc_reference(fixture["machines"],p["repairers"],s["failure_rate"],s["repair_rate"],fixture["horizons"],fixture["threshold"])
                actual=result["details"][p["id"]][s["id"]]
                for a,b in zip(actual["transient"],ref["records"]):
                    assert np.allclose(a["probabilities"],b["probabilities"],atol=a["truncation_bound"]+1e-11,rtol=0)
                    m+=len(a["probabilities"])
                    for k in ("endpoint_risk","ever_risk","mean_down"):
                        assert abs(a[k]-b[k])<=fixture["machines"]*a["truncation_bound"]+1e-10
                        m+=1
                for key in ("steady_risk","steady_availability"):
                    assert abs(actual[key]-ref[key])<1e-10;m+=1
    f=d["thermal"]["fixture"];r=heat_reference(f["sizes"][-1],f["length"],f["base"],f["modes"],f["u"],f["v"],f["diffusivity"],f["time"])
    points=0
    for scheme,fields in d["thermal"]["finest"].items():
        assert np.allclose(r,fields["analytic"],atol=1e-12,rtol=0)
        error=np.sqrt(np.mean((np.array(fields["numerical"])-r)**2))
        assert abs(error-d["thermal"]["reports"][scheme]["rows"][-1]["l2"])<1e-12
        points+=r.size
    print(f"Verified {n} LWR cell averages, continuous visibility events and thresholds, {m} CTMC values and {points} Fourier cell averages.")

if __name__=="__main__":main()
