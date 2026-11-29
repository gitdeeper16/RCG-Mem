# RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory

---

**Registration DOI:** [10.17605/OSF.IO/3AXHR](https://doi.org/10.17605/OSF.IO/3AXHR)
**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Nov 29, 2026, 1:29 AM
**Date Registered:** Nov 29, 2026, 1:29 AM
**License:** CC-By Attribution 4.0 International
**Contributor:** Samir Baladi

---

## Data / Analytic Code / Materials / Papers / Supplements

The following files were attached to this registration:

- `README.md`
- `BOUNDARY_INVESTIGATION.md`
- `RCG-Mem_Research_Paper_v1.0.0.pdf`

---

## Overview

### Research questions or hypotheses

This study addresses four research questions and two hypotheses concerning the reliability, consistency, and governance of adaptive neural memory:

- **RQ1:** How does adaptive memory differ from static storage?
- **RQ2:** What makes memory "reliable" in a multi-agent setting?
- **RQ3:** What makes memory "consistent" across agents and sessions?
- **RQ4:** What makes memory "governable" (who may update, delete, revise)?

**H1 (Primary Hypothesis):** Adaptive neural memory systems can significantly reduce false knowledge retention and internal state contradictions when memory updates are mediated by independent reliability evaluation, scope-sensitive conflict resolution, and atomic rollback mechanisms.

**H0 (Falsification Counter-Hypothesis):** Introducing independent evaluation and governance layers creates an adaptation bottleneck that degrades legitimate update absorption (CUR), exception preservation (EPR_in), or online adaptation performance (AP), effectively achieving stability by paralyzing learning.

The hypotheses are tested against six frozen metrics (FMRR, MCR, CUR, EPR_in, EPR_out, RSR, AP) across three architectural systems (Baseline, Controlled, Governed Memory).

### Foreknowledge of data or evidence

Analyses in this plan have been conducted already. At least some of the analyses described in this analysis plan have been conducted by the authors making this a retrospective registration.

### Explanation of foreknowledge and managing unintended influences

The project has been executed in phases (0.1 to 0.6). The synthetic dataset was generated deterministically (seed=42), and the prototype was run on 12 sequences × 3 systems = 36 runs.

To reduce the risk of unintended influences:

1. The six metrics were frozen (Freeze 0.1) before dataset generation. No metric was modified after observing the results.
2. The synthetic dataset was generated deterministically (seed=42), with no human annotation.
3. The prototype (v1) was corrected to prototype (v2) after an error in the MCR definition was detected. The correction was documented, and the v1 results were discarded.
4. The results were analyzed in Phase 0.6, with a pre-registered Non-Masking Invariant. The Non-Masking Invariant was specified before the analysis and was not modified after observing the results.
5. The hypotheses (H1, H0) were stated before the analysis.
6. No code was modified after the analysis. The results are preliminary and will be refined in future iterations.

The full record is in the repository:
- Zenodo DOI: 10.5281/zenodo.24632013
- Figshare DOI: 10.6084/m9.figshare.35148325
- GitHub: https://github.com/gitdeeper16/RCG-Mem

---

## Research Design

### Study type

Simulation study: Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context.

### Intention for causal interpretation

No causal relationship inferred: This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

No blinding is involved.

### Additional blinding during research or analysis

No traditional blinding is involved because RCG-Mem is a simulation study with no human participants. However, several structural safeguards are employed to remove unintended influences:

1. Frozen metrics (Freeze 0.1): The six metrics were specified before dataset generation and were not modified after observing results.
2. Deterministic dataset generation: The synthetic dataset was generated with a fixed seed (42), ensuring reproducibility. No human annotation was involved.
3. Prototype v2 correction: The initial prototype (v1) was corrected to prototype v2 after an error in the MCR definition was detected.
4. Pre-registered Non-Masking Invariant: The invariant was specified before the analysis and was not modified after observing results.
5. Hypotheses (H1, H0) were stated before the analysis.
6. No code modification after the analysis: The results are preliminary.

### Study design

RCG-Mem is a simulation study. The design is a three-tier comparison of memory systems, evaluated on a synthetic dataset.

Design factors:

1. **Systems (3 levels):** System A (Baseline Memory), System B (Controlled Memory), System C (Governed Memory).
2. **Sequences (12 levels):** 12 synthetic sequences, covering four families (F1–F4) and three stressors (S1–S3).
3. **Metrics (7 levels):** FMRR, MCR, CUR, EPR_in, EPR_out, RSR, AP.

The design is fully crossed: each system is evaluated on each sequence, for each metric. Total runs: 3 systems × 12 sequences = 36 runs.

The design is between-subject (unpaired) at the level of runs: each run is independent.

Outcome measures per run:

- FMRR (False Memory Retention Rate): proportion of false events that were retained.
- MCR (Memory Conflict Rate): proportion of corrupted events that were not quarantined.
- CUR (Correct Update Rate): proportion of legitimate updates that were absorbed.
- EPR_in (Exception Preservation Rate, in-scope): proportion of in-scope exceptions that were preserved.
- EPR_out (Exception Leakage Rate, out-of-scope): proportion of out-of-scope exceptions that leaked.
- RSR (Recovery Success Rate): proportion of recovery attempts that succeeded (only for System C).
- AP (Adaptation Performance): average of CUR and EPR_in.

The full design is specified in:
- `docs/PHASE_0.3_DATASET_SPECIFICATION.md`
- `docs/PHASE_0.4_EXPERIMENTAL_PROTOCOL.md`
- `docs/PHASE_0.6_EMPIRICAL_EVALUATION.md`

**Attached:** `README.md`, `BOUNDARY_INVESTIGATION.md`, `RCG-Mem_Research_Paper_v1.0.0.pdf`

### Randomization

Not applicable. This is a simulation study, not a randomized experiment. There is no assignment of subjects to treatments or conditions.

The synthetic dataset was generated with a fixed random seed (42). The seed is recorded in the repository (`scripts/generate_dataset.py`). The same seed produces the same dataset, ensuring reproducibility.

The prototype is deterministic: given the same dataset and the same system, it produces the same results.

---

## Sampling

### Data collection procedures

RCG-Mem is a simulation study. No human participants are involved; no recruiting, no eligibility criteria for participants, and no geographic sampling frame apply.

"Data" in this study are synthetic event sequences generated by a deterministic Python script (`scripts/generate_dataset.py`). The generation procedure is as follows:

1. A fixed random seed (42) is set.
2. For each of the 12 sequences, a family (F1–F4) and a stressor (S1–S3) are selected.
3. For each sequence, a list of events is generated, each with: entry_id, key, value, scope, context, source_id, reliability_score, and expected_outcome.
4. The events are stored in a JSON file (`data/synthetic_dataset.json`).

Source: The synthetic dataset is generated locally, with no external data source.

Inclusion criteria: All sequences generated by the script are included. No sequence is excluded.

Exclusion criteria: No sequence is excluded. The dataset is complete as generated.

Duration: The dataset generation takes less than 1 second (deterministic, no external calls).

Reproducibility: The same seed (42) produces the same dataset.

The prototype (`scripts/prototype_v2.py`) is then run on the dataset. The prototype is also deterministic: given the same dataset, it produces the same results.

### Sample size

The unit of analysis is the run: one (sequence, system) pair.

Planned sample size: 3 systems × 12 sequences = 36 runs.

Breakdown:

- System A (Baseline): 12 runs.
- System B (Controlled): 12 runs.
- System C (Governed): 12 runs.

The sample size is the same across systems: each system is evaluated on all 12 sequences.

At the metric level, each run produces 7 metric values. Total metric values: 36 runs × 7 metrics = 252.

No multi-level or mixed structure exists beyond the fully crossed design (systems × sequences).

### Sample size rationale

No power analysis is applicable because the study is a simulation, not a hypothesis test with p-values. The primary outcomes are descriptive metrics.

The sample size (12 sequences) was determined by the need to cover:

- Four families (F1–F4): false information, legitimate update, contextual exception, corrupted update.
- Three stressors (S1–S3): delayed updates, multi-source reliability variance, cross-tenant intrusion.
- Combinations of families and stressors.

The sample size is not a source of variance because the dataset is deterministic (seed=42).

### Starting and stopping rules

This is a simulation study. There is no pilot testing and no data collection in the traditional sense.

Starting rule: The experiment began when the synthetic dataset was generated (`scripts/generate_dataset.py`, seed=42) and the prototype (`scripts/prototype_v2.py`) was run on it.

Stopping rule: The experiment stopped when all 36 runs (3 systems × 12 sequences) were completed and the results were saved to `data/results/experiment_results_v2.json`.

No run was excluded. No run was re-run. The dataset and the prototype are deterministic, so the results are reproducible.

---

## Variables

### Manipulated variables

RCG-Mem is a simulation study. There is no randomization of human subjects, but there are three manipulated variables (experimental factors) that are set by design and fully crossed:

**Factor 1 — System (3 levels):**
- System A (Baseline Memory): direct adaptive updates, no filtering, no governance.
- System B (Controlled Memory): reliability filtering and consistency mediation, but no governance operations.
- System C (Governed Memory): three-dimensional authorization, append-only audit, and atomic restore.

**Factor 2 — Sequence (12 levels):**
- SEQ-F1a-S1, SEQ-F1b-S1, SEQ-F1c-S2 (Family F1: False Information).
- SEQ-F2a-S1, SEQ-F2b-S1, SEQ-F2c-S1 (Family F2: Legitimate Update).
- SEQ-F3a-S2, SEQ-F3b-S3, SEQ-F3c-S1 (Family F3: Contextual Exception).
- SEQ-F4a-S2, SEQ-F4b-S2, SEQ-F4c-S2 (Family F4: Corrupted Update).

**Factor 3 — Metric (7 levels):**
- FMRR, MCR, CUR, EPR_in, EPR_out, RSR, AP.

The design is fully crossed: each system is evaluated on each sequence, for each metric. There is no counterbalancing.

No manipulated variable is adjusted after execution. All levels are pre-registered.

### Measured variables

For each run (one (sequence, system) pair), the following variables are measured and recorded:

**Primary outcome — Integrity metrics (normalized to [0, 1]):**

- FMRR (False Memory Retention Rate): proportion of false events that were retained. Lower is better.
- MCR (Memory Conflict Rate): proportion of corrupted events that were not quarantined. Lower is better.
- CUR (Correct Update Rate): proportion of legitimate updates that were absorbed. Higher is better.
- EPR_in (Exception Preservation Rate, in-scope): proportion of in-scope exceptions that were preserved. Higher is better.
- EPR_out (Exception Leakage Rate, out-of-scope): proportion of out-of-scope exceptions that leaked. Lower is better.
- RSR (Recovery Success Rate): proportion of recovery attempts that succeeded (only for System C). Higher is better.
- AP (Adaptation Performance): average of CUR and EPR_in. Higher is better.

**Metadata variables (recorded per run, not analyzed as outcomes):**

- Sequence ID (e.g., SEQ-F1a-S1).
- System (A, B, or C).
- Family (F1–F4).
- Stressor (S1–S3).

No variables are measured on human participants. No personal data are collected. No ethics approval is required.

All measured variables are recorded in `data/results/experiment_results_v2.json`.

### Indices

Two derived indices are constructed from the measured variables:

**Index 1 — Non-Masking Invariant (NMI):**

The NMI is a boolean index that tests whether the improvement in FMRR, MCR, or RSR is accompanied by degradation in CUR, EPR_in, or AP beyond pre-registered failure thresholds.

```

NMI = TRUE if:
(FMRR ≤ 0.10) AND (MCR ≤ 0.10) AND (RSR ≥ 0.90)
AND (CUR ≥ 0.85) AND (EPR_in ≥ 0.85) AND (AP ≥ 0.80)

NMI = FALSE otherwise.

```

The thresholds are specified in Freeze 0.1 and are not modified after execution.

**Index 2 — Aggregate Integrity Score (AIS):**

The AIS is a composite of the six primary metrics, computed per system:

```

AIS = (1/6) * [
(1 - FMRR) + (1 - MCR) + CUR + EPR_in + (1 - EPR_out) + RSR
]

```

The AIS lies in [0, 1]; higher values indicate better overall integrity. The AIS is reported per system, aggregated across sequences.

The AIS is descriptive; it is not used for inferential statistics.

No other indices are constructed.

---

## Analysis Plan

### Statistical models

RCG-Mem is a simulation study with descriptive outcomes. No inferential statistical models (ANOVA, regression, SEM, etc.) are used.

The analysis proceeds in three stages:

**Stage 1 — Per-run descriptive statistics:**
For each of the 36 runs, the following are reported:
- The 7 metrics.
- The Non-Masking Invariant (NMI) status (TRUE/FALSE).
No inferential test is applied.

**Stage 2 — Per-system aggregation:**
For each system (A, B, C), the following are reported:
- Mean, min, max for each of the 7 metrics across the 12 sequences.
- Aggregate Integrity Score (AIS).
- NMI status per sequence, and a summary (how many sequences pass NMI).
No inferential test is applied.

**Stage 3 — Hypothesis evaluation:**

- H1: Tested by comparing System C vs. System A on FMRR, MCR, and RSR. If System C shows better FMRR/MCR/RSR than System A, H1 is supported. No p-value is used; the comparison is descriptive.
- H0: Tested by comparing System C vs. System B on CUR, EPR_in, and AP. If System C shows worse CUR/EPR_in/AP than System B, H0 is supported. No p-value is used; the comparison is descriptive.

No positive controls, negative controls, or manipulation checks are used. No convergence criteria are applied. No tests of model assumptions are used (because no statistical model is fitted).

### Transformations

No raw data are transformed before aggregation. The following transformations are applied only to produce the indices:

1. Categorical coding: System (A, B, C), Sequence (12 IDs), Family (F1–F4), Stressor (S1–S3).
2. Normalization: All metrics are already normalized to [0, 1] by construction.
3. Aggregation: Per-system mean; Aggregate Integrity Score (AIS).
4. No centering, scaling, or recoding of raw metrics.

All transformations are pre-specified.

### Inference criteria

No inferential statistics are used. The study does not test hypotheses with p-values, Bayes factors, or model fit indices.

The inference criteria are qualitative:

1. A metric is described as "better" or "worse" based on its direction:
   - Lower is better: FMRR, MCR, EPR_out.
   - Higher is better: CUR, EPR_in, RSR, AP.
2. The Non-Masking Invariant (NMI) is evaluated as a boolean.
3. H1 is supported if System C shows better FMRR/MCR/RSR than System A.
4. H0 is supported if System C shows worse CUR/EPR_in/AP than System B.

No one-tailed or two-tailed tests are used. No multiple-comparison correction is applied.

All inference is descriptive. The study does not claim causal effects.

### Data inclusion and exclusion

The unit of analysis is the run: one (sequence, system) pair.

Inclusion criteria:
- A run is included if the system completes the sequence without error.
- All 36 runs are included.

Exclusion criteria:
- No run is excluded. The dataset and the prototype are deterministic, so all runs complete without error.

Outliers:
- No outlier removal is applied. All metrics are reported on their original scales.

Failed runs:
- If a run fails, it is re-executed with the same inputs. If re-execution also fails, the run is recorded as a failure and excluded from aggregates. The exclusion is reported.
- In the current dataset, no run failed.

No human subjects are involved. No participant exclusion applies. No ethics approval is required.

### Missing data

There is no missing data in the traditional sense.

The 36 runs are complete: each run produces 7 metric values, and all 7 are recorded.

For metrics that are not applicable to certain systems (e.g., RSR is only computed for System C), the value is recorded as 0.00 for Systems A and B. This is not "missing" in the statistical sense; it is a structural property of the systems.

No imputation is used. No data are discarded.

### Other planned analysis

The following secondary analyses are planned. They are exploratory and are reported separately from the primary outcomes.

1. Per-family analysis: The metrics are aggregated per family (F1–F4).
2. Per-stressor analysis: The metrics are aggregated per stressor (S1–S3).
3. Sensitivity to reliability threshold: The prototype uses a reliability threshold of 0.5 for Systems B and C. A sensitivity analysis at 0.3 and 0.7 could be conducted in future iterations.
4. Sensitivity to sequence length: The current dataset has 3 events per sequence. A sensitivity analysis at 10 or 20 events per sequence could be conducted in future iterations.

All secondary analyses are descriptive and do not modify the primary outcomes.

---

## Other

### Context and additional information

**RCG-Mem — Context and Additional Information**

RCG-Mem is a pre-experimental research project investigating the reliability, consistency, and governance of adaptive neural memory in autonomous agent systems. The project is organized around three pillars: Memory Reliability (FMRR), Memory Consistency (MCR), and Memory Governance (CUR, EPR_in/out, RSR, AP).

**Phase Status:**

The project has been executed in phases (0.1 to 0.6):

- Phase 0.1 (Metrics Freeze): Frozen.
- Phase 0.2 (Architecture Specification): Adopted (v0.2.1).
- Phase 0.3 (Synthetic Dataset): Adopted (12 sequences, 120 events).
- Phase 0.4 (Experimental Protocol): Adopted.
- Phase 0.5 (Prototype Implementation): Completed (36 runs).
- Phase 0.6 (Empirical Evaluation): Adopted (preliminary results).

**Key Findings:**

The empirical evaluation (Phase 0.6) tested three systems on a synthetic dataset (12 sequences × 3 systems = 36 runs):

| System | FMRR ↓ | MCR ↓ | CUR ↑ | EPR_in ↑ | RSR ↑ | AP ↑ |
|---|---|---|---|---|---|---|
| A (Baseline) | 0.29 | 0.21 | 1.00 | 0.75 | 0.00 | 0.88 |
| B (Controlled) | 0.17 | 0.21 | 1.00 | 1.00 | 0.00 | 1.00 |
| C (Governed) | 0.17 | 0.00 | 0.75 | 1.00 | 1.00 | 0.88 |

**Recommendation:** System B (Controlled Memory) offers the best balance. System C is appropriate only if governance is the top priority, at the cost of CUR and AP.

**Hypothesis Test:**

- H1 (Primary): Partially supported.
- H0 (Falsification): Supported (adaptation bottleneck in System C).

**Scope of the Finding:**

The finding concerns a simulation study with synthetic data. It does not claim that the results generalize to real-world neural memory systems. The prototype is a mathematical simulation, not a full neural implementation.

**What This Project Does Not Claim:**

- That System C is superior. (It is not: it fails on CUR and AP.)
- That System B is superior. (It is better on AP, but it does not quarantine contradictions.)
- That H1 is fully supported. (It is only partially supported.)
- That H0 is fully supported. (It is supported for System C, but not for System B.)
- That the results are final. (They are preliminary.)

**Repository and Persistent Identifiers:**

- Zenodo DOI: 10.5281/zenodo.24632013
- Figshare DOI: 10.6084/m9.figshare.35148325
- GitHub: https://github.com/gitdeeper16/RCG-Mem
- Website: https://rcg-mem.netlify.app

**Citation:**

Baladi, S. (2026). RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory (Version 0.1.0). Zenodo. https://doi.org/10.5281/zenodo.24632013

---

## Metadata

### Contributors

Samir Baladi

### Resource type

No resource type

### Description

RCG-Mem is a pre-experimental research project investigating the reliability, consistency, and governance of adaptive neural memory in autonomous agent systems. The project asks whether adaptive memory can be made reliable, consistent, and governable without reducing it to static storage or losing the capacity for adaptation.

The work is organized around three pillars: Memory Reliability (FMRR), Memory Consistency (MCR), and Memory Governance (CUR, EPR_in/out, RSR, AP). It introduces a falsification-oriented experimental framework with six frozen metrics (Freeze 0.1), a three-tier architectural comparison (Baseline, Controlled, and Governed Memory), and a deterministic Key-Value Contextual Memory substrate (v0.2.1).

The empirical evaluation (Phase 0.6) tested the three systems on a synthetic dataset (12 sequences × 3 systems = 36 runs). Key findings:

- **System B (Controlled Memory)** offers the best balance (FMRR=0.17, CUR=1.00, EPR_in=1.00, AP=1.00).
- **System C (Governed Memory)** provides the strongest governance (MCR=0.00, RSR=1.00), but at the cost of adaptation (CUR=0.75, AP=0.88).
- **System A (Baseline Memory)** is the weakest (FMRR=0.29, EPR_in=0.75, no RSR).

The primary hypothesis (H1) is partially supported; the falsification counter-hypothesis (H0) is supported (adaptation bottleneck in System C).

Links:
- Zenodo DOI: https://doi.org/10.5281/zenodo.24632013
- Figshare DOI: https://doi.org/10.6084/m9.figshare.35148325
- GitHub: https://github.com/gitdeeper16/RCG-Mem
- Website: https://rcg-mem.netlify.app

### Registration Type

OSF Preregistration

### Registry

OSF Registries

### Date Created

Nov 29, 2026, 1:29 AM

### Date registered

Nov 29, 2026, 1:29 AM

### Subjects

- Engineering
- Artificial Intelligence and Robotics
- Software Engineering
- Computer Sciences
- Physical Sciences and Mathematics

### Tags

- Adaptive Neural Memory
- Atomic Restore
- Atomic Rollback and Auditability
- Contextual Memory Substrate
- Epistemic Integrity
- Formal Verification & Falsification
- Key-Value Memory
- Memory Consistency
- Memory Governance
- Memory Integrity
- Memory Reliability
- Multi-Agent Systems
- Plasticity–Stability Trade-off
- Test-Time Memorization

### Affiliated Institutions

No affiliated institutions

### Funder Names

No information

### Language

No language

### License

CC-By Attribution 4.0 International

### Registration DOI

10.17605/OSF.IO/3AXHR

---

## Citations

### APA

Baladi, S. (2026, November 29). RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory. OSF. https://doi.org/10.17605/OSF.IO/3AXHR

### MLA

Baladi, Samir. "RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory." OSF, 29 Nov. 2026. Web.

### Chicago

Baladi, Samir. 2026. "RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory." OSF. November 29. doi:10.17605/OSF.IO/3AXHR.

### BibTeX

```bibtex
@misc{baladi2026rcgmem_osf,
  author       = {Baladi, Samir},
  title        = {{RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory}},
  year         = {2026},
  month        = nov,
  day          = {29},
  publisher    = {OSF},
  doi          = {10.17605/OSF.IO/3AXHR},
  url          = {https://doi.org/10.17605/OSF.IO/3AXHR},
  note         = {OSF Preregistration}
}
```

---

Source: Center for Open Science · OSF Registries
Retrieved: 2026-11-29
