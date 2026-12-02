"""Reproduce the provenance checks in PROVENANCE.md (dates, metadata, shared notes, score overlap)."""
import itertools
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

RAW = Path(__file__).resolve().parent / "raw_scores"
D = [f"Q{i}" for i in range(1, 8)]
sheets, notes = {}, {}
for f in sorted(RAW.glob("BQAI_scoring_*.xlsx")):
    name = f.stem.split("_")[-1]
    wb = load_workbook(f); ws = wb["Scoring"]; p = wb.properties
    print(f"{f.name}: date cell={ws['C3'].value!r} created={p.created} modified={p.modified} lastModifiedBy={p.lastModifiedBy}")
    df = pd.read_excel(f, sheet_name="Scoring", header=5)
    df = df.rename(columns={c: q for c in df.columns for q in D if str(c).strip().startswith(q)}
                   | {c: "benchmark" for c in df.columns if str(c).strip() == "Benchmark"})
    df = df[df.benchmark.apply(lambda x: isinstance(x, str))].dropna(subset=D, how="all").set_index("benchmark")
    sheets[name] = df[D]
    ncol = [c for c in df.columns if "Nota" in str(c)]
    notes[name] = {b: str(v).strip() for b, v in df[ncol[0]].items() if pd.notna(v)} if ncol else {}
for a, b in itertools.combinations(sheets, 2):
    x, y = sheets[a].align(sheets[b], join="inner")
    shared = [k for k in notes[a] if notes[b].get(k) == notes[a][k]]
    print(f"{a}-{b}: identical scores {int((x.round(3) == y.round(3)).sum().sum())}/{x.size}, "
          f"mean |diff| {(x - y).abs().mean().mean():.3f}, identical notes {len(shared)} {shared}")
