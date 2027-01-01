"""Check the published experiment results against the independent reference."""
import json, math
from pathlib import Path
from reference import queue_fixture, queue_reference, sensor_fixture, sensor_reference, database_rows, database_fault, sqlite_reference, sqlite_roundtrip

def main():
    results=json.loads((Path(__file__).parent/"benchmark_results.json").read_text(encoding="utf-8"))
    q=queue_reference(*queue_fixture())
    assert q["selected"]==results["queue"]["selected"]
    n=0
    for row in results["queue"]["plan_metrics"]:
        for key,value in q["metrics"][row["plan"]][row["scenario"]].items():
            assert math.isclose(value,row[key],rel_tol=1e-10,abs_tol=1e-7)
            n+=1
    s=sensor_reference(*sensor_fixture())
    assert s["selected"]==results["sensor"]["selected"] and s["cost"]==results["sensor"]["cost"]
    assert s["subsets_tested"]==results["sensor"]["exhaustive_subsets"]
    rows=database_rows()
    d=results["database"]
    assert sqlite_reference(rows,rows)==d["normal_counts"]
    assert sqlite_reference(rows,database_fault(rows))==d["fault_counts"]
    assert sqlite_roundtrip()==d["roundtrip"]
    print(f"Verified {n} queue metrics, {s['subsets_tested']} sensor subsets and 30,000-row database round-trip and defect counts.")

if __name__=="__main__":main()
