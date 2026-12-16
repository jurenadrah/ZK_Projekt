# Usage: python -I ck_analyze.py <ck-out dir> <src root> <evidence dir>
# Summarises CK class.csv / method.csv and classifies classes and methods into risk levels.
import csv, os, re, sys, statistics as st
sys.stdout.reconfigure(encoding="utf-8")
ck, src_root, out = sys.argv[1], sys.argv[2], sys.argv[3]

def rows(name):
    with open(os.path.join(ck, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

classes = [r for r in rows("class.csv") if r["type"] != "anonymous"]
methods = rows("method.csv")
short = lambda q: q.split(".")[-1]

# ---- thresholds (Java) ----
# method CC: SEI / McCabe risk bands; method LOC: Filo et al. 2015 (MLOC)
CC = [(10, "nizko"), (20, "zmerno"), (50, "visoko"), (10**9, "zelo visoko")]
MLOC = [(10, "nizko"), (30, "zmerno"), (10**9, "visoko")]
# class metrics: Filo et al. 2015 (WMC, DIT, LCOM-HS); Shatnawi et al. 2010 (CBO 8-13, RFC 36-44 across system sizes)
CLASS_T = {
    "wmc": [(11, "nizko"), (34, "zmerno"), (10**9, "visoko")],
    "cbo": [(8, "nizko"), (13, "zmerno"), (10**9, "visoko")],
    "rfc": [(36, "nizko"), (44, "zmerno"), (10**9, "visoko")],
    "lcom*": [(0.167, "nizko"), (0.725, "zmerno"), (10**9, "visoko")],
    "dit": [(2, "nizko"), (4, "zmerno"), (10**9, "visoko")],
}
def band(v, table):
    for lim, name in table:
        if v <= lim:
            return name

def num(x):
    try:
        return float(x)
    except ValueError:
        return float("nan")

def dist(values, table):
    order = [n for _, n in table]
    counts = {n: 0 for n in order}
    for v in values:
        counts[band(v, table)] += 1
    n = len(values)
    return ", ".join(f"{k} {c} ({100*c/n:.1f} %)" for k, c in counts.items())

lines = []
p = lines.append
p(f"Razredi/tipi (brez anonimnih): {len(classes)}  (" + ", ".join(f"{t}: {sum(1 for c in classes if c['type']==t)}" for t in sorted({c['type'] for c in classes})) + ")")
p(f"Metode: {len(methods)}")
loc_cls = [num(c["loc"]) for c in classes]
p(f"LOC (SLOC) skupaj v analiziranih tipih: {int(sum(loc_cls))}; mediana na razred {st.median(loc_cls):.0f}, max {int(max(loc_cls))}")

cc = [num(m["wmc"]) for m in methods]
mloc = [num(m["loc"]) for m in methods]
p(f"\nMETODE  CC: min {min(cc):.0f}, mediana {st.median(cc):.0f}, povprecje {st.mean(cc):.2f}, max {max(cc):.0f}")
p("  CC tveganje: " + dist(cc, CC))
p(f"  delez metod s CC <= 10: {100*sum(1 for v in cc if v <= 10)/len(cc):.1f} %")
p("  LOC metode tveganje: " + dist(mloc, MLOC))

p("\nRAZREDI")
for key, table in CLASS_T.items():
    vals = [num(c[key]) for c in classes]
    vals_ok = [v for v in vals if v == v]
    p(f"  {key.upper():6} min {min(vals_ok):g}, mediana {st.median(vals_ok):g}, max {max(vals_ok):g} | " + dist(vals_ok, table)
      + (f" | NaN: {len(vals)-len(vals_ok)}" if len(vals_ok) != len(vals) else ""))
cbo = [num(c["cbo"]) for c in classes]
p(f"  delez razredov s CBO <= 13: {100*sum(1 for v in cbo if v <= 13)/len(cbo):.1f} %")

def top(items, key, n, fmt):
    return [fmt(x) for x in sorted(items, key=key, reverse=True)[:n]]

p("\nNajvisja CC (metode):")
for s in top(methods, lambda m: num(m["wmc"]), 10, lambda m: f"  CC {m['wmc']:>3}  LOC {m['loc']:>4}  {short(m['class'])}.{m['method'].split('/')[0]}"):
    p(s)
p("\nRazredi z visokim tveganjem pri vsaj eni metriki (WMC, CBO, RFC):")
hi = [c for c in classes if any(band(num(c[k]), CLASS_T[k]) == "visoko" for k in ("wmc", "cbo", "rfc"))]
p(f"  stevilo: {len(hi)} od {len(classes)}")
for c in sorted(hi, key=lambda c: num(c["wmc"]), reverse=True)[:15]:
    p(f"  WMC {c['wmc']:>4} CBO {c['cbo']:>3} RFC {c['rfc']:>4} LCOM* {num(c['lcom*']):.2f} LOC {c['loc']:>5}  {short(c['class'])}")

# records skipped by CK 0.7.0
rec_files, rec_logic = 0, 0
for d, _, fs in os.walk(src_root):
    for f in fs:
        if f.endswith(".java"):
            t = open(os.path.join(d, f), encoding="utf-8").read()
            if re.search(r"^\s*(public\s+)?(final\s+)?record\s", t, re.M):
                rec_files += 1
                if re.search(r"\b(if|for|while|switch|catch)\s*\(|\?\s*[^:]+:", t):
                    rec_logic += 1
p(f"\nJava zapisi (record), ki jih CK 0.7.0 ne analizira: {rec_files}; od tega z vejitveno logiko: {rec_logic}")

text = "\n".join(lines)
print(text)
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "ck-povzetek.txt"), "w", encoding="utf-8").write(text + "\n")

# per-class and per-method risk tables for the appendix
with open(os.path.join(out, "ck-razredi-tveganje.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["razred", "tip", "loc", "wmc", "wmc_tveganje", "cbo", "cbo_tveganje", "rfc", "rfc_tveganje", "lcom*", "lcom_tveganje", "dit", "dit_tveganje"])
    for c in sorted(classes, key=lambda c: num(c["wmc"]), reverse=True):
        w.writerow([short(c["class"]), c["type"], c["loc"]] + sum(([c[k], band(num(c[k]), CLASS_T[k]) if num(c[k]) == num(c[k]) else "n/a"] for k in ("wmc", "cbo", "rfc", "lcom*", "dit")), []))
with open(os.path.join(out, "ck-metode-tveganje.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["razred", "metoda", "cc", "cc_tveganje", "loc", "loc_tveganje"])
    for m in sorted(methods, key=lambda m: num(m["wmc"]), reverse=True):
        w.writerow([short(m["class"]), m["method"], m["wmc"], band(num(m["wmc"]), CC), m["loc"], band(num(m["loc"]), MLOC)])
