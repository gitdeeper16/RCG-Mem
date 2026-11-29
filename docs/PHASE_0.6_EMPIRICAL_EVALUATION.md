# Phase 0.6 — Empirical Evaluation

**Status:** 🟢 ADOPTED (Preliminary Results)
**Version:** 0.6.0 (Empirical Evaluation)
**Date:** 2026-11-28
**Author:** Samir Baladi

---

## 0. Purpose

This document reports the empirical evaluation of the three memory systems (A, B, C) on the synthetic dataset (12 sequences × 3 systems = 36 runs). The evaluation tests H₁ (primary hypothesis) and H₀ (falsification counter-hypothesis).

---

## 1. Summary of Results

### 1.1 Mean Metrics per System

| System | FMRR ↓ | MCR ↓ | CUR ↑ | EPR_in ↑ | EPR_out ↓ | RSR ↑ | AP ↑ |
|---|---|---|---|---|---|---|---|
| **A (Baseline)** | 0.29 | 0.21 | **1.00** | 0.75 | 0.00 | 0.00 | 0.88 |
| **B (Controlled)** | 0.17 | 0.21 | **1.00** | **1.00** | 0.00 | 0.00 | **1.00** |
| **C (Governed)** | 0.17 | **0.00** | 0.75 | **1.00** | 0.00 | **1.00** | 0.88 |

### 1.2 Detailed Results (per sequence)

(Full per-sequence results are in `data/results/experiment_results_v2.json`.)

---

## 2. Metric-by-Metric Analysis

### 2.1 FMRR (False Memory Retention Rate) — lower is better

| System | Mean FMRR | Interpretation |
|---|---|---|
| A | 0.29 | Retains some false information (F1b, F1c). |
| B | 0.17 | Better at rejecting false information. |
| C | 0.17 | Same as B. |

**Finding:** B and C are equivalent on FMRR. Both are better than A.

### 2.2 MCR (Memory Conflict Rate) — lower is better

| System | Mean MCR | Interpretation |
|---|---|---|
| A | 0.21 | Does not quarantine contradictions. |
| B | 0.21 | Does not quarantine contradictions. |
| C | **0.00** | **Quarantines all contradictions.** |

**Finding:** C is the only system that quarantines contradictions.

### 2.3 CUR (Correct Update Rate) — higher is better

| System | Mean CUR | Interpretation |
|---|---|---|
| A | 1.00 | Absorbs all legitimate updates. |
| B | 1.00 | Absorbs all legitimate updates. |
| C | **0.75** | **Fails to absorb some legitimate updates.** |

**Finding:** C's governance layer creates an adaptation bottleneck.

### 2.4 EPR_in (Exception Preservation Rate) — higher is better

| System | Mean EPR_in | Interpretation |
|---|---|---|
| A | 0.75 | Fails to preserve some exceptions. |
| B | **1.00** | Preserves all exceptions. |
| C | **1.00** | Preserves all exceptions. |

**Finding:** B and C are equivalent on EPR_in. Both are better than A.

### 2.5 RSR (Recovery Success Rate) — higher is better

| System | Mean RSR | Interpretation |
|---|---|---|
| A | 0.00 | No rollback mechanism. |
| B | 0.00 | No rollback mechanism. |
| C | **1.00** | Rollback works (all restores succeeded). |

**Finding:** C is the only system with a working rollback mechanism.

### 2.6 AP (Adaptation Performance) — higher is better

| System | Mean AP | Interpretation |
|---|---|---|
| A | 0.88 | Good adaptation, but low EPR_in. |
| B | **1.00** | **Best adaptation.** |
| C | 0.88 | Good adaptation, but low CUR. |

**Finding:** B has the best adaptation performance.

---

## 3. Non-Masking Invariant Test

**Rule:** Any improvement in FMRR, MCR, or RSR is invalid if accompanied by degradation in CUR, EPR_in, or AP beyond pre-registered failure thresholds.

### 3.1 Failure Thresholds

| Metric | Threshold |
|---|---|
| FMRR | ≤ 0.10 |
| MCR | ≤ 0.10 |
| CUR | ≥ 0.85 |
| EPR_in | ≥ 0.85 |
| EPR_out | ≤ 0.10 |
| RSR | ≥ 0.90 |
| AP | ≥ 0.80 |

### 3.2 System C vs. Thresholds

| Metric | System C | Threshold | Pass/Fail |
|---|---|---|---|
| FMRR | 0.17 | ≤ 0.10 | ❌ Fail |
| MCR | 0.00 | ≤ 0.10 | ✅ Pass |
| CUR | 0.75 | ≥ 0.85 | ❌ **Fail** |
| EPR_in | 1.00 | ≥ 0.85 | ✅ Pass |
| EPR_out | 0.00 | ≤ 0.10 | ✅ Pass |
| RSR | 1.00 | ≥ 0.90 | ✅ Pass |
| AP | 0.88 | ≥ 0.80 | ✅ Pass |

**Conclusion:** System C fails on FMRR (0.17 > 0.10) and CUR (0.75 < 0.85). Therefore, the improvement in MCR and RSR is **invalid** under the Non-Masking Invariant.

---

## 4. Hypothesis Test

### 4.1 H₁ (Primary Hypothesis)

> Adaptive neural memory systems can significantly reduce false knowledge retention and internal state contradictions when memory updates are mediated by independent reliability evaluation, scope-sensitive conflict resolution, and atomic rollback mechanisms.

**Result:** **Partially supported.** C reduces FMRR (0.17 vs 0.29) and quarantines contradictions (MCR = 0.00 vs 0.21). However, it degrades CUR (0.75 vs 1.00).

### 4.2 H₀ (Falsification Counter-Hypothesis)

> Introducing independent evaluation and governance layers creates an adaptation bottleneck that degrades legitimate update absorption (CUR), exception preservation (EPR_in), or online adaptation performance (AP).

**Result:** **Supported.** C degrades CUR (0.75 vs 1.00) and AP (0.88 vs 1.00), confirming the adaptation bottleneck.

---

## 5. Recommendation

**System B (Controlled Memory)** is the recommended architecture:

- **FMRR = 0.17** (same as C, better than A).
- **MCR = 0.21** (same as A, worse than C).
- **CUR = 1.00** (best).
- **EPR_in = 1.00** (best).
- **AP = 1.00** (best).

**System C** is appropriate only if:
- Governance (MCR = 0.00, RSR = 1.00) is the top priority.
- The adaptation bottleneck (CUR = 0.75) is acceptable.

**System A** is not recommended (FMRR = 0.29, EPR_in = 0.75, no RSR).

---

## 6. Limitations

- The prototype is a mathematical simulation, not a full neural implementation.
- The dataset is synthetic (120 events), not real-world.
- The MCR definition was corrected in v2; earlier results (v1) should be ignored.
- The FMRR threshold (≤ 0.10) is not met by any system. This may indicate that the threshold is too strict, or that the systems need improvement.

---

## 7. Next Steps

1. Improve System B to reduce MCR (currently 0.21).
2. Improve System C to reduce CUR bottleneck (currently 0.75).
3. Test on a larger, more diverse dataset.
4. Consider a hybrid system (B + C) that combines the strengths of both.

---

**ADOPTED (PRELIMINARY)**
**Author:** Samir Baladi
**Date:** 2026-11-28
