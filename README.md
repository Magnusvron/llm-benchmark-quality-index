# LLM Benchmark Quality Index (BQAI)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Reproducibility](https://img.shields.io/badge/reproducibility-validated-brightgreen.svg)](docs/how_to_reproduce.md)

> Reproducibility package for the **Benchmark Quality Assurance Index (BQAI)**, a quantitative AHP-weighted framework for assessing the scientific quality of evaluation benchmarks used to measure Large Language Models.

This repository contains the full supplementary materials for:

> Gómez, R., Miranda, C. E., Romero-González, J.-A., Córdova-Esparza, D.-M., Alfonzo Francia, G., Chávez-Urbiola, E.-A., Ramirez-Pedraza, A., & Terven, J. (2026). *How to Measure the Intelligence of Large Language Models: An Analysis of Datasets, Benchmarks, and Metrics.*

---

## What is BQAI?

The **Benchmark Quality Assurance Index (BQAI)** is a composite metric that quantifies the intrinsic scientific quality of LLM evaluation benchmarks across seven dimensions:

| ID  | Dimension                                | Weight |
|-----|------------------------------------------|--------|
| Q1  | Annotation Quality and Consistency       | 0.213  |
| Q2  | Instructional Clarity and Format         | 0.073  |
| Q3  | Standardization and Versioning           | 0.117  |
| Q4  | Reproducibility and Baseline Implementations | **0.349** |
| Q5  | Robustness and Contamination Resistance  | 0.167  |
| Q6  | Cognitive Skill Coverage                 | 0.033  |
| Q7  | Bias Mitigation and Cross-Cultural Validity | 0.048  |

Weights are derived via the Analytic Hierarchy Process (AHP) under the principle of **Scientific Reproducibility Priority**, with documented Consistency Ratio of 0.023 (well below the 0.10 threshold).

Benchmarks are classified into three tiers:
- **Tier A (BQAI ≥ 0.82):** Gold standards suitable for primary frontier model evaluation.
- **Tier B (0.70 ≤ BQAI < 0.82):** Moderate quality, useful with acknowledged limitations.
- **Tier C (BQAI < 0.70):** Substantial methodological limitations; not recommended for primary claims.

---

## Repository structure

Each numbered directory corresponds to a distinct component of the BQAI framework:

```
./
├── 01_rubric/                  Operational scoring rubric for Q1-Q7
├── 02_scoring/                 Raw scores from 3 evaluators + aggregated means
├── 03_iaa/                     Inter-rater reliability analysis (ICC, weighted κ)
├── 04_bqai/                    BQAI computation + AHP weight derivation + sensitivity
├── 05_performance_matrix/      Model × benchmark performance matrix with source traceability
├── 06_corpus/                  63-benchmark corpus + 30-benchmark BQAI sample with selection criteria
├── 07_figures/                 Figure generation scripts
├── data/                       Consolidated raw data
└── docs/                       Reproduction guide, FAQ, methodology notes
```

Each subdirectory contains its own README explaining its contents.

---

## Quick start

### Reproduce BQAI computation

```bash
git clone https://github.com/Magnusvron/llm-benchmark-quality-index.git
cd llm-benchmark-quality-index
pip install -r requirements.txt

# Verify AHP weight derivation and consistency ratio
python 04_bqai/ahp_weights.py

# Compute inter-rater reliability across the three evaluators
python 03_iaa/compute_iaa.py

# Compute BQAI scores and tier assignments
python 04_bqai/compute_bqai.py

# Run sensitivity analysis (Monte Carlo + alternative weighting schemes)
python 04_bqai/sensitivity_analysis.py
```

Reproduces the results from the paper using the three-evaluator real scoring data
in `02_scoring/raw_scores/`. AHP consistency ratio CR = 0.023; mean ICC(2,k) =
0.855 (good agreement); HLE is the sole Tier A benchmark (BQAI 0.831), with 10
Tier B and 19 Tier C benchmarks.

### Re-run scoring with new evaluators

```bash
# After placing filled Excel scoring sheets in 02_scoring/raw_scores/
python 03_iaa/compute_iaa.py --write-reconciled
```

For a step-by-step reproduction guide, see [`docs/how_to_reproduce.md`](docs/how_to_reproduce.md).

---

## Key results

Applying the BQAI to the 30-benchmark sample (48% of the curated 63-benchmark
corpus) under a **three-evaluator independent-scoring protocol** (see
[`PROVENANCE.md`](PROVENANCE.md)) yields a notably conservative
tier distribution:

- **Tier A (BQAI ≥ 0.82):** **HLE** (0.831) is the sole Tier A benchmark.
- **Tier B (0.70–0.82):** 10 benchmarks—**LiveBench** (0.786), **LiveCodeBench**
  (0.772), **HELM** (0.769), **HarmBench** (0.727), **SWE-bench Verified**
  (0.720), CLadder (0.719), OlympiadBench (0.716), MMMU (0.714), MMLU-Pro
  (0.710), BBQ (0.707).
- **Tier C (< 0.70):** 19 benchmarks, including foundational instruments that
  fall below the moderate-quality threshold due to saturation and contamination
  vulnerabilities: HumanEval (0.634), MMLU (0.589), GSM8K (0.587), HellaSwag
  (0.583), HHH (0.571), FrontierMath (0.558).

**Inter-rater reliability** is strong across dimensions: mean ICC(2,k) = 0.855
(range 0.744–0.943, *good* agreement); mean quadratic-weighted Cohen's κ = 0.541
(*moderate* agreement). The largest evaluator disagreement is in Q5
(robustness/contamination, mean |Δ| = 0.162), reflecting genuine conceptual
variation about how to penalize benchmark saturation. Full IAA report:
[`03_iaa/iaa_report.md`](03_iaa/iaa_report.md).

**Sensitivity:** Rankings are stable across Monte Carlo perturbation (29/30
tiers stable at ±10%) and four alternative weighting schemes (Kendall τ ≥ 0.82,
tier agreement ≥ 80%); with equal weights tier agreement is 73% (8/30 change).
Benchmarks near a cut are sensitive: SWE-bench Verified (0.720) moves to Tier C
under four of the five alternative schemes, and 12/30 benchmarks would receive a
different tier if scored by a single evaluator. Full sensitivity report:
[`04_bqai/sensitivity_report.md`](04_bqai/sensitivity_report.md).

The conservative outcome under multi-evaluator absolute-agreement scoring is a
substantive finding: very few benchmarks satisfy all seven quality dimensions
simultaneously when applied with rigor across independent evaluators. This
discriminative power is precisely what the BQAI is designed to provide.

---

## Citation

If you use this framework or these materials, please cite both the paper and this repository:

```bibtex
@article{gomez2026bqai,
  title   = {How to Measure the Intelligence of Large Language Models:
             An Analysis of Datasets, Benchmarks, and Metrics},
  author  = {G{\'o}mez, Rub{\'e}n and Miranda, Carlos E. and
             Romero-Gonz{\'a}lez, Julio-Alejandro and
             C{\'o}rdova-Esparza, Diana-Margarita and
             Alfonzo Francia, Gendry and Ch{\'a}vez-Urbiola, Edgar-Arturo and
             Ramirez-Pedraza, Alfonso and Terven, Juan},
  year    = {2026},
  journal = {(under review)}
}

@software{gomez2026bqai_repo,
  author  = {G{\'o}mez, Rub{\'e}n and others},
  title   = {LLM Benchmark Quality Index: Reproducibility Package},
  year    = {2026},
  url     = {https://github.com/Magnusvron/llm-benchmark-quality-index},
  version = {1.0.0}
}
```

Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff).

---

## Licensing

- **Code** (`*.py`, `*.js`, scripts): MIT License — see [`LICENSE`](LICENSE).
- **Data, rubric, and documentation** (`*.md`, `*.csv`, `*.json`): CC BY 4.0.

You are free to reuse and adapt these materials with attribution.

---

## Contributing

This repository accompanies a peer-reviewed manuscript and primarily serves reproducibility. We welcome:

- **Issues** reporting errors in scoring, data, or documentation.
- **Pull requests** that extend the corpus, add new benchmarks, or refine operational indicators.
- **Discussions** on alternative weighting schemes, dimension definitions, or methodology improvements.

For substantive changes (e.g., revising the rubric), please open an issue first to discuss the proposed change.

---

## Contact

**Rubén Gómez** — `ruben.cicata@gmail.com`
CICATA-Querétaro, Instituto Politécnico Nacional

For questions about the paper, framework methodology, or to report issues with reproducibility, please open a GitHub issue or contact directly.

---

## Acknowledgments

We thank the three independent evaluators who participated in the BQAI scoring exercise, the authors of the original benchmarks evaluated in this work, and the Instituto Politécnico Nacional and Universidad Autónoma de Querétaro for institutional support.
