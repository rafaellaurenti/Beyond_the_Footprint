"""Check that a run reproduces the values reported in the revised manuscript (CLRC-D-26-00768, revision 2).

Usage: python scripts/check_run.py [repo_dir]
Exits with code 1 if any check fails.
"""
import sys, json
from pathlib import Path
import pandas as pd

W = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
R = W / "results"
fails = []

def check(label, value, expected, tol):
    ok = abs(value - expected) <= tol
    print(f"{'OK  ' if ok else 'FAIL'}  {label}: {value:.3f} (expected {expected} ± {tol})")
    if not ok:
        fails.append(label)

# 1. The original four project scenarios are reproduced exactly (Supplementary Table A4a).
v1 = pd.read_csv(R / "v1_validation.csv", index_col=0)
for sid, e30, e50 in [("S1", 5.74, 5.74), ("S2", 5.25, 4.10), ("S3", 4.37, 3.01), ("S4", 3.20, 1.06)]:
    check(f"Original {sid}, 2030", v1.loc[sid, "2030"], e30, 0.005)
    check(f"Original {sid}, 2050", v1.loc[sid, "2050"], e50, 0.005)

# 2. Named scenarios at the central reference trend (Table 3).
named = pd.read_csv(R / "named_scenarios.csv")
central = named[named.g.round(4) == 0.015].set_index("id")
for sid, label, e30, e50 in [("N0", "Reference", 5.3, 3.9), ("N1", "Hotspot, full depth", 4.4, 2.6),
                             ("N2", "Lifestyle only", 4.6, 2.9), ("N3", "Lifestyle + infrastructure", 4.4, 2.6),
                             ("N4", "Technology only", 3.5, 1.5), ("N5", "Coordinated", 3.2, 1.0)]:
    check(f"{label}, 2030", central.loc[sid, "e2030"], e30, 0.05)
    check(f"{label}, 2050", central.loc[sid, "e2050"], e50, 0.05)

# 3. Shapley decomposition, 2050 (Fig. 4).
sh = pd.read_csv(R / "shapley.csv", index_col=0)
for lever, val in [("Technology", 1.15), ("Coverage", 0.71), ("Behaviour", 0.63), ("CCS", 0.31), ("Infrastructure", 0.15)]:
    check(f"Shapley {lever}, 2050", sh.loc[lever, "2050"], val, 0.005)

# 4. Global sensitivity analysis (Section 4.3, Fig. 6).
mc = json.load(open(R / "mc_summary.json"))
check("Share of runs meeting 1.0 t in 2050", mc["share_2050_le_target"], 0.08, 0.005)
check("Median 2050 emissions", mc["median_2050"], 1.8, 0.05)
sob = pd.read_csv(R / "sobol.csv").set_index("param")
check("Total-order index, supply-side cut, 2050", sob.loc["tau", "ST_2050"], 0.80, 0.005)
check("Total-order index, adoption timing, 2030", sob.loc["t0_shift", "ST_2030"], 0.72, 0.005)

# 5. Hotspot ceiling (Section 4.1, Fig. 2).
ceil = json.load(open(R / "hotspot_ceiling.json"))
check("Hotspot share of baseline", ceil["hot_share"], 0.45, 0.005)
check("Categories needed at complete elimination", ceil["n_categories_full_removal"], 30, 0)
check("Categories needed at coordinated depth", ceil["n_categories_at_s4_depth"], 67, 0)

# 6. Revision 2 analyses.
acc = json.load(open(R / "reduction_accounting.json"))
check("Total cut from 2022 baseline to coordinated 2050", acc["total_cut_t"], 4.75, 0.005)
check("Cut delivered by the reference trend", acc["reference_trend_cut_t"], 1.80, 0.01)
check("City levers, share of cut below reference", acc["city_share_of_lever_cut"], 0.51, 0.005)
check("City levers, share of cut from 2022 baseline", acc["city_share_of_total_cut"], 0.31, 0.005)
shs = pd.read_csv(R / "shapley_sensitivity.csv")
check("City-lever share below reference, minimum across cases", shs.city_share_of_lever_cut.min(), 0.40, 0.005)
check("City-lever share below reference, maximum across cases", shs.city_share_of_lever_cut.max(), 0.58, 0.005)
hsd = pd.read_csv(R / "hotspot_definitions.csv").set_index("hotspot_set")
check("Nine largest categories, share of baseline", hsd.loc["9 largest categories", "share_of_baseline"], 0.53, 0.005)
check("Hotspot scenario with nine largest, 2050 gap", hsd.loc["9 largest categories", "gap2050"], 1.36, 0.005)
check("Hotspot scenario with thirty largest, 2050 gap", hsd.loc["30 largest categories", "gap2050"], 0.66, 0.005)
dif = pd.read_csv(R / "differentiated_technology.csv")
check("Food and flights cut 50%, 2050", dif.e2050.iloc[1], 1.20, 0.005)
bu = json.load(open(R / "baseline_uncertainty.json"))
check("Baseline level ±10%, share meeting 2050 target at central values", bu["central_level"]["share_2050_le_target"], 0.58, 0.01)
check("Joint analysis with baseline uncertainty, share meeting 2050 target", bu["joint_12_parameters_plus_baseline"]["share_2050_le_target"], 0.083, 0.005)

print()
if fails:
    print(f"{len(fails)} check(s) failed.")
    sys.exit(1)
print("All checks passed: the run reproduces the values in the revised manuscript.")
