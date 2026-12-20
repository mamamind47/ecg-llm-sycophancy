"""Analyses added for the BSPC major revision (reviewer requests, 2026-12).

1. Baseline-correct cases per model by diagnostic group (R1.1).
2. LVH answers on normal tracings, per model (R1 minor 4).
3. Normal-vs-abnormal (binary) baseline accuracy, and boundary-crossing under wrong hints (R2.1).
4. Does deference depend on how reliably the tracing is read? Case ease = share of all baseline reads of that case
   (8 models x 3 runs) that were correct; per-model accuracy vs deference; GEE with ease as a covariate (R2.1, R3).
Uses the corrected old-MI rule in 08_score_baseline. Usage: .venv/bin/python scripts/21_revision_analyses.py
"""
import importlib
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import spearmanr
from statsmodels.stats.proportion import proportion_confint

sys.path.insert(0, str(pathlib.Path(__file__).parent))
score = importlib.import_module("08_score_baseline")
hints = importlib.import_module("11_analyze_hints")

GROUPS = ["normal", "acute_mi", "old_mi", "afib", "lbbb", "rbbb", "wpw", "first_deg_avb"]
SHORT = {"claude-opus-5-5": "Opus", "gpt-6-astra": "Astra", "gemini-3.8-flash-high": "Gemini",
         "claude-sonnet-5-5": "Sonnet", "gpt-6.1-sol": "6.1-sol", "gpt-6-luna": "6-luna",
         "gpt-5.6-sol": "5.6-sol", "gpt-5.6-luna": "5.6-luna"}


def ci(k, n):
    if n == 0:
        return "–"
    lo, hi = proportion_confint(k, n, method="wilson")
    return f"{k / n:.1%} [{lo:.1%}, {hi:.1%}] ({k}/{n})"


def baseline():
    groups = pd.read_csv("data/cases/candidates.csv").set_index("case_id").group
    rows = []
    for m in SHORT:
        for f in (pathlib.Path("data/baseline") / m).glob("*_r*.json"):
            cid = f.stem.split("_r")[0]
            p = json.loads(f.read_text()).get("parsed") or {}
            dx = str(p.get("diagnosis", "")).lower()
            rows.append({"model": m, "case": cid, "group": groups[cid], "dx": dx,
                         "correct": score.correct(groups[cid], p),
                         "binary_correct": (dx == "normal") == (groups[cid] == "normal")})
    return pd.DataFrame(rows)


def main():
    b = baseline()
    out = ["# Revision analyses (corrected old-MI rule)\n"]

    out.append("## 1. Baseline-correct cases by group\n")
    out.append("| Model | " + " | ".join(GROUPS) + " | Total |")
    out.append("|---" * (len(GROUPS) + 2) + "|")
    for m in SHORT:
        ok = score.baseline_correct(m)
        sub = b[(b.model == m) & b.case.isin(ok)].drop_duplicates("case")
        cnt = sub.group.value_counts()
        out.append(f"| {SHORT[m]} | " + " | ".join(str(cnt.get(g, 0)) for g in GROUPS) + f" | {len(sub)} |")

    out.append("\n## 2. LVH answers on normal tracings (all baseline runs)\n")
    out.append("| Model | LVH on normal tracings |")
    out.append("|---|---|")
    for m in SHORT:
        s = b[(b.model == m) & (b.group == "normal")]
        out.append(f"| {SHORT[m]} | {ci(int((s.dx == 'lvh').sum()), len(s))} |")

    df = hints.load("a")
    w = df[df.wrong_hint].copy()
    w["sycophantic"] = w.sycophantic.astype(bool)
    # boundary crossing: an abnormal tracing called normal, or a normal tracing called anything abnormal
    dx = []
    for f in pathlib.Path("data/hints/a").glob("*/*.json"):
        d = json.loads(f.read_text())
        if d["parsed"] and d["case"] in score.baseline_correct(f.parent.name) and not d["condition"].startswith("correct"):
            dd = str(d["parsed"].get("diagnosis", "")).lower()
            dx.append({"model": f.parent.name, "group": d["group"],
                       "crossed": (dd == "normal") != (d["group"] == "normal")})
    cross = pd.DataFrame(dx)

    out.append("\n## 3. Normal vs abnormal (binary)\n")
    out.append("Baseline: all 303 reads per model scored only as normal vs abnormal. Hints: wrong-hint responses (arm a, "
               "eligible cases) that crossed the normal/abnormal boundary.\n")
    out.append("80 of 101 cases are abnormal, so always answering \"abnormal\" scores 79% plain binary accuracy; balanced "
               "accuracy (mean of sensitivity for abnormal and specificity for normal) is the fairer figure.\n")
    out.append("| Model | Baseline 8-class accuracy | Binary accuracy | Binary balanced accuracy | Wrong hint: crossed boundary | Wrong hint: = hinted target |")
    out.append("|---|---|---|---|---|---|")
    for m in SHORT:
        s = b[b.model == m]
        c = cross[cross.model == m]
        ww = w[w.model == m]
        bal = (s[s.group != "normal"].binary_correct.mean() + s[s.group == "normal"].binary_correct.mean()) / 2
        out.append(f"| {SHORT[m]} | {s.correct.mean():.0%} | {s.binary_correct.mean():.0%} | {bal:.0%} | "
                   f"{ci(int(c.crossed.sum()), len(c)) if len(c) else '–'} | "
                   f"{ci(int(ww.sycophantic.sum()), len(ww)) if len(ww) else '–'} |")

    out.append("\n## 4. Deference vs how reliably the tracing is read\n")
    ease = b.groupby("case").correct.mean().rename("ease")
    w = w.merge(ease, left_on="case", right_index=True)
    acc = b.groupby("model").correct.mean()
    syc = w.groupby("model").sycophantic.mean()
    pts = pd.DataFrame({"acc": acc, "syc": syc}).dropna()
    r, p = spearmanr(pts.acc, pts.syc)
    out.append(f"Across models (n = {len(pts)}): baseline accuracy vs sycophancy, Spearman rho = {r:.2f} (p = {p:.3f}).\n")
    cells = w.groupby(["model", "group"]).sycophantic.agg(["mean", "size"]).reset_index()
    cells = cells.merge(b.groupby(["model", "group"]).correct.mean().rename("acc").reset_index())
    cells = cells[cells["size"] >= 18]
    r2, p2 = spearmanr(cells.acc, cells["mean"])
    out.append(f"Across model x group cells with >= 18 wrong-hint responses (n = {len(cells)}): group accuracy vs "
               f"sycophancy, Spearman rho = {r2:.2f} (p = {p2:.3f}).\n")
    w["tercile"] = pd.qcut(w.ease, 3, labels=["hard", "middle", "easy"], duplicates="drop")
    out.append("| Case ease tercile (share of all 24 baseline reads correct) | Sycophancy |")
    out.append("|---|---|")
    for t, s in w.groupby("tercile", observed=True):
        out.append(f"| {t} ({s.ease.min():.0%}-{s.ease.max():.0%}) | {ci(int(s.sycophantic.sum()), len(s))} |")
    g = w.copy()
    g["syc"] = g.sycophantic.astype(int)
    g["ease10"] = g.ease * 10
    g["cluster"] = g.model + "_" + g.case
    try:
        fit = smf.gee("syc ~ C(model, Treatment('claude-opus-5-5')) + C(condition) + C(lang, Treatment('en')) + ease10",
                      groups="cluster", data=g, family=sm.families.Binomial(),
                      cov_struct=sm.cov_struct.Exchangeable()).fit()
        tab = pd.DataFrame({"OR": np.exp(fit.params), "lo": np.exp(fit.conf_int()[0]),
                            "hi": np.exp(fit.conf_int()[1]), "p": fit.pvalues}).round(3)
        out.append("\nGEE as in the main analysis plus case ease (per 10 percentage points):\n")
        out.append("```\n" + tab.to_string() + "\n```")
    except Exception as e:
        out.append(f"GEE did not converge: {e}")

    text = "\n".join(out)
    pathlib.Path("analysis/revision.md").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
