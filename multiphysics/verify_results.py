"""Reproduce independent comparisons for the recorded multiphysics data."""
from pathlib import Path
import json
import numpy as np
from reference import section_ref,heat_reference,pipe_flow_ref,exchanger_profile,resistor_ref,current_ref,reactor_ref,reactor_trajectory,optical_matrix,optical_equilibrium
d=json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf8"))
for a in d["thermoelastic"]["cases"]:
    f=a["inputs"];n=f["cells_per_layer"];edges=np.array(a["edges"])
    T=heat_reference(edges,np.repeat(f["conductivities"],n),np.repeat(f["heat_capacities"],n),f["left"],f["right"],f["reference"],f.get("duration"))
    mech=section_ref(edges,np.repeat(f["moduli"],n),np.repeat(f["expansions"],n),T-f["reference"],f["width"])
    assert abs(np.max(abs(T-a["temperature"]))-a["temperature_error"])<1e-8
    assert abs(abs(mech[1]-a["section"]["curvature"])-a["curvature_error"])<1e-9
    if "duration" not in f:
        assert np.max(abs(T-a["temperature"]))<1e-7
        assert abs(a["net_flux"])<1e-5
print("PASS thermoelastic",len(d["thermoelastic"]["cases"]),"heat fields and section equilibria")
for a in d["heat_exchanger"]["cases"]:
    f=a["inputs"]
    h=pipe_flow_ref(f["hot_head"],f["hot_length"],f["hot_diameter"],f["nu"])
    c=pipe_flow_ref(f["cold_head"],f["cold_length"],f["cold_diameter"],f["nu"])
    assert abs(h-a["hot_flow"])<1e-12 and abs(c-a["cold_flow"])<1e-12
    Ch=h*f["density"]*f["cp"];Cc=c*f["density"]*f["cp"]
    ref=exchanger_profile(f["hot_in"],f["cold_in"],Ch,Cc,f["ua"],f["arrangement"],np.linspace(0,1,f["cells"]+1))
    np.testing.assert_allclose(ref,a["reference_profiles"],atol=1e-9)
    heat=Ch*(f["hot_in"]-ref[-1,0])
    assert abs(heat-a["reference"]["heat_rate"])<1e-7
    assert abs(abs(heat-a["numerical_heat"])-a["heat_error"])<1e-7
    assert abs(a["energy_residual"])<1e-7
print("PASS heat exchange",len(d["heat_exchanger"]["cases"]),"hydraulic/thermal profiles")
for a in d["electrothermal"]["cases"]:
    T,I=resistor_ref(a["inputs"])
    assert np.max(abs(T-a["temperature"]))<1e-7 and abs(I-a["current"])<1e-9
    assert abs(a["total_power"]-a["current"]*a["inputs"]["voltage"])<1e-9
    assert abs(a["thermal_residual"])<1e-7
c=d["electrothermal"]["constant_current"]
threshold=np.sqrt(c["G"]/(c["R0"]*c["alpha"]))
assert abs(threshold-c["critical_current"])<1e-13
for a in c["cases"]:
    t=current_ref(c["times"],a["current"],c["R0"],c["alpha"],c["G"],c["C"])
    assert np.max(abs(t-a["rise"]))<1e-6
print("PASS electrothermal",len(d["electrothermal"]["cases"]),"spatial equilibria and",len(c["cases"]),"transient current cases")
r=d["reactor"]
for a in r["sweep"]:
    ref=reactor_ref(dict(r["base"],gamma=a["gamma"]))
    got=[s["temperature"] for s in a["states"]]
    assert len(ref)==len(got)
    np.testing.assert_allclose(ref,got,atol=1e-7,rtol=0)
for a in r["cases"]:
    ref=reactor_ref(a["inputs"])
    np.testing.assert_allclose(ref,a["independent_roots"],atol=1e-7,rtol=0)
    for c in a["curves"]:
        out=reactor_trajectory(a["inputs"],c["initial"],a["times"])
        assert np.max(abs(out[0]-c["fraction"]))<1e-6 and np.max(abs(out[1]-c["temperature"]))<1e-4
print("PASS reactor",len(r["sweep"]),"steady-state sweep points and 9 trajectories")
for a in d["optical"]["cases"]:
    T=optical_equilibrium(a["inputs"])
    ref=optical_matrix(a["inputs"],T)
    assert abs(T-a["temperature"])<1e-7
    assert np.max(abs(ref-[a["R"],a["T"],a["A"]]))<1e-9
    assert abs(a["heat_residual"])<1e-7 and abs(a["energy_error"])<1e-10
print("PASS optothermal",len(d["optical"]["cases"]),"coupled equilibria")

