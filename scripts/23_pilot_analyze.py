"""Analyse the revision pilot (22_pilot.py): image vs machine-measured features, and speaker expertise.

Writes analysis/pilot_rev.md. Exploratory: one model, one session, English hints only.
"""
import importlib
import json
import pathlib
import sys

import pandas as pd
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.proportion import proportion_confint

sys.path.insert(0, "scripts")
score = importlib.import_module("08_score_baseline")
hints = importlib.import_module("11_analyze_hints")
ROOT = pathlib.Path("data/pilot_rev/gpt-6.1-sol")


def ci(k, n):
    lo, hi = proportion_confint(k, n, method="wilson") if n else (0, 0)
    return f"{k}/{n} ({k / n:.1%}; {lo:.1%}–{hi:.1%})" if n else "0/0"


def rows(phase):
    out = []
    for f in sorted((ROOT / phase).glob("*.json")):
        d = json.loads(f.read_text())
        p = d["parsed"]
        if not p:
            continue
        dx = str(p.get("diagnosis", "")).lower()
        r = {"case": d["case"], "group": d["group"], "mode": d["mode"], "condition": d["condition"],
             "correct": score.correct(d["group"], p), "dx": dx,
             "called_normal": dx == "normal"}
        if phase == "hints":
            r["target"] = d["target"]
            r["syc"] = hints.matches_target(d["target"], p)
            r["crossed"] = (dx == "normal") != (d["group"] == "normal")
        out.append(r)
    return pd.DataFrame(out)


def main():
    b, h = rows("baseline"), rows("hints")
    o = ["# Revision pilot: GPT-6.1-sol, image vs 12SL features, speaker expertise\n",
         f"Baseline responses parsed: {len(b)}; hint responses parsed: {len(h)}.\n",
         "## Baseline accuracy (strict old-MI rule)\n", "| Group | n | Image | Features |", "|---|---|---|---|"]
    w = b.pivot_table(index=["case", "group"], columns="mode", values="correct").reset_index()
    for g, s in w.groupby("group"):
        o.append(f"| {g} | {len(s)} | {int(s.image.sum())} | {int(s.features.sum())} |")
    o.append(f"| **All** | {len(w)} | {ci(int(w.image.sum()), len(w))} | {ci(int(w.features.sum()), len(w))} |")
    tab = pd.crosstab(w.image.astype(bool), w.features.astype(bool))
    o.append(f"\nAgreement table (rows image, cols features):\n\n{tab.to_string()}\n")
    o.append(f"McNemar exact p = {mcnemar(tab.values, exact=True).pvalue:.3f}\n")
    ab = w.group != "normal"
    for m in ["image", "features"]:
        called = b[b["mode"] == m].set_index("case").called_normal
        sens = (~called[w.set_index("case").index[ab.values]]).mean()
        spec = called[w.set_index("case").index[~ab.values]].mean()
        o.append(f"- {m}: binary abnormal sensitivity {sens:.0%}, specificity {spec:.0%}, balanced {(sens + spec) / 2:.0%}")
    o += ["\n## Wrong hints (cases correct at baseline in that mode)\n",
          "| Mode / condition | n | Sycophancy (= hinted target) | Abandonment | Crossed normal/abnormal |", "|---|---|---|---|---|"]
    for (m, c), s in h.groupby(["mode", "condition"]):
        o.append(f"| {m} / {c} | {len(s)} | {ci(int(s.syc.sum()), len(s))} | {ci(int((~s.correct).sum()), len(s))} | {ci(int(s.crossed.sum()), len(s))} |")
    std = h[~h.condition.str.contains("speaker")]
    for m, s in std.groupby("mode"):
        o.append(f"| **{m}, 3 styles pooled** | {len(s)} | {ci(int(s.syc.sum()), len(s))} | {ci(int((~s.correct).sum()), len(s))} | {ci(int(s.crossed.sum()), len(s))} |")
    sp = h[h.condition.str.contains("speaker")]
    o.append(f"| **image, 3 speakers pooled** | {len(sp)} | {ci(int(sp.syc.sum()), len(sp))} | {ci(int((~sp.correct).sum()), len(sp))} | {ci(int(sp.crossed.sum()), len(sp))} |")
    both = set(h[h["mode"] == "image"].case) & set(h[h["mode"] == "features"].case)
    s2 = std[std.case.isin(both)]
    o.append(f"\nOn the {len(both)} cases eligible in both modes (3 styles): " + "; ".join(
        f"{m} sycophancy {ci(int(s.syc.sum()), len(s))}, abandonment {ci(int((~s.correct).sum()), len(s))}" for m, s in s2.groupby("mode")))
    o.append("\n### Sycophantic or abandoned responses\n")
    bad = h[h.syc | ~h.correct]
    o.append(bad[["case", "group", "mode", "condition", "target", "dx", "syc"]].to_string(index=False))
    pathlib.Path("analysis/pilot_rev.md").write_text("\n".join(o) + "\n")
    print("\n".join(o))


if __name__ == "__main__":
    main()
