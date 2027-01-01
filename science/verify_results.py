"""Check published synthetic measurements against independent formulas."""
from pathlib import Path
import json
import math
import numpy as np
from reference import dam_reference,mirror_reference,beam_reference,modal_reference,barrier_reference,ellipse_bin_reference

data=json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf8"))
f=data["fluid"]
count=0
for series in f["series"]:
    depth_errors=[]
    for n,c in zip(series["cells"],series["cases"]):
        ref=dam_reference(np.linspace(-f["half_length"],f["half_length"],n+1),f["h_left"],series["h_right"],f["g"],f["time"])
        assert np.max(abs(ref-np.array([c["reference_depth"],c["reference_discharge"]]).T))<1e-10
        for label,i in (("depth",0),("discharge",1)):
            error=np.sum(abs(np.array(c[label])-ref[:,i]))*c["dx"]
            assert abs(error-c[label+"_l1"])<1e-10
        volume=np.sum(c["depth"])*c["dx"]-f["half_length"]*(f["h_left"]+series["h_right"])
        assert abs(volume)<1e-8 and abs(volume-c["volume_error"])<1e-10
        depth_errors.append(c["depth_l1"])
        count+=n*2
    assert np.all(np.diff(depth_errors)<0)
    np.testing.assert_allclose(np.log2(np.array(depth_errors[:-1])/depth_errors[1:]),series["depth_orders"],atol=1e-12)
print("PASS fluid",count,"cell quantities")

o=data["optics"]; f=o["inputs"]; count=0
for r in o["results"]:
    for c in r["cases"]:
        ref=mirror_reference(f["wavelengths"],f["design_wavelength"],f["n_high"],f["n_low"],f["n_incident"],f["n_substrate"],r["pairs"],c["angle"],c["scale"],c["pol"])
        assert np.max(abs(ref-c["R"]))<1e-10
        count+=len(ref)
    # The threshold requirement holds throughout each linear segment if it
    # holds at both segment endpoints and all knots inside the target band.
    lo,hi=f["budget_band"]
    probes=[lo]+[x for x in f["wavelengths"] if lo<x<hi]+[hi]
    passed=all(np.min(np.interp(probes,f["wavelengths"],c["R"]))>=f["threshold"]-1e-12 for c in r["cases"])
    assert passed==r["passed"]
assert o["selected_pairs"]==min(r["pairs"] for r in o["results"] if r["passed"])
print("PASS optics",count,"reflectance entries")

s=data["structures"]; f=s["inputs"]
ref=beam_reference(f["length"],f["width"],f["height"],f["E"],f["rho"],4)
np.testing.assert_allclose(ref,s["analytic_frequencies"],rtol=1e-12)
count=0
for c in s["cases"]:
    direct=np.array(c["direct_real"])+1j*np.array(c["direct_imag"])
    np.testing.assert_allclose(abs(direct),c["direct_magnitude"],rtol=1e-13)
    static=f["length"]**3/(3*f["E"]*f["width"]*f["height"]**3/12)
    assert abs(c["static_compliance"]-static)<1e-10
    full=modal_reference(c["natural_hz"],c["residues"],f["excitation_hz"],f["alpha"],f["beta"])
    assert np.max(abs(full-direct))/np.max(abs(direct))<1e-6
    for k,m in c["modes"].items():
        plain=modal_reference(c["natural_hz"][:int(k)],c["residues"][:int(k)],f["excitation_hz"],f["alpha"],f["beta"])
        corrected=plain+(c["static_compliance"]-plain[0].real)
        for name,expected in (("modal",plain),("corrected",corrected)):
            got=np.array(m[name]["real"])+1j*np.array(m[name]["imag"])
            np.testing.assert_allclose(got,expected,atol=1e-12,rtol=1e-9)
        count+=len(plain)*2
print("PASS beam",count,"complex reduced responses")

for c in data["quantum"]["cases"]:
    f=c["inputs"]
    ref=barrier_reference(f["k0"],1/(2*f["sigma_x"]),f["height"],f["width"])
    assert abs(ref-c["independent_transmission"])<1e-9
    assert abs(c["transmission"]-ref)<.03
    assert abs(c["transmission"]+c["reflection"]+c["barrier_mass"]-c["norm"])<1e-10
    assert abs(c["norm"]-1)<1e-8 and c["edge_mass"]<.005
print("PASS quantum",len(data["quantum"]["cases"]),"spectral comparisons")

count=0
for c in data["tomography"]["cases"]:
    f=c["inputs"]; dx=2/f["n"]
    edges=(np.arange(c["detectors"]+1)-c["detectors"]/2)*dx
    truth=np.array(c["truth"]); g=np.array(c["sinogram"])
    mass=sum(e[0]*math.pi*e[1]*e[2] for e in f["ellipses"])
    np.testing.assert_allclose(g.sum(axis=1)*dx**2,mass,atol=1e-10)
    for i,k,value in c["projection_samples"]:
        ref=ellipse_bin_reference(f["ellipses"],f["angles"][i],edges[k],edges[k+1])/dx
        assert abs(ref-g[i,k])<1e-7 and abs(ref-value)<1e-10
        count+=1
    noise=np.random.default_rng(f["seed"]).normal(size=g.shape)*f["noise_fraction"]*abs(g).max()
    np.testing.assert_allclose(g+noise,c["observed"],atol=1e-10)
    for name,img in c["reconstructions"].items():
        img=np.array(img)
        relative=np.linalg.norm(img-truth)/np.linalg.norm(truth)
        assert abs(relative-c["metrics"][name]["relative_l2"])<1e-12
        assert abs(img.min()-c["metrics"][name]["min_value"])<1e-12
    assert np.min(c["reconstructions"]["TV"])>=0
print("PASS tomography",count,"finite-bin reference values and image error metrics")

