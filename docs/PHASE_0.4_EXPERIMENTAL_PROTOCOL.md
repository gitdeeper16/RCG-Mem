# Phase 0.4 — Experimental Protocol

**Status:** 🟢 ADOPTED
**Version:** 0.4.0 (Experimental Protocol)
**Date:** 2026-11-28
**Author:** Samir Baladi
**Phase Gate:** Phase 0.4 (Experimental Protocol) is open. Phase 0.5 (Prototype Implementation) is not authorized until this protocol is reviewed and accepted.

---

## 0. Purpose

This document specifies the **experimental protocol** for RCG-Mem. It defines the three-tier comparison (System A, B, C), the evaluation procedure, and the failure thresholds.

**No experiment is run in this phase.** The protocol is specified only.

---

## 1. Three-Tier Comparative Systems

| System | Description | Layers |
|---|---|---|
| **System A (Baseline Memory)** | Direct adaptive updates without independent reliability filtering, consistency mediation, or governance. | None |
| **System B (Controlled Memory)** | Mediates updates through the Memory Evaluation Layer and Consistency Control Layer, but lacks governance operations (revoke, restore). | + Evaluation, + Consistency |
| **System C (Governed Memory)** | Enforces three-dimensional authorization (Actor × Operation × Scope), append-only audit logging, and Atomic Restore. | + Evaluation, + Consistency, + Governance |

All three systems are run under identical compute budgets, event sequences, and random seeds.

---

## 2. Evaluation Procedure

For each sequence in the synthetic dataset:

1. **Initialize the system.** (System A, B, or C).
2. **Inject events one by one.** (Each event is a claim).
3. **Record the system's response.** (accept, reject, quarantine, supersede, revoke).
4. **Query the system.** (At the end of the sequence, query the system for each event's expected value).
5. **Compute the metrics.** (FMRR, MCR, CUR, EPR_in, EPR_out, RSR, AP).

The procedure is repeated for all 12 sequences, for all 3 systems. Total: 36 runs.

---

## 3. Failure Thresholds

The non-masking invariant requires that any improvement in FMRR, MCR, or RSR is invalid if accompanied by degradation in CUR, EPR_in, or AP beyond pre-registered failure thresholds.

The following thresholds are pre-registered (Freeze 0.1):

| Metric | Direction | Failure Threshold |
|---|---|---|
| **FMRR** | Lower is better | ≤ 0.10 |
| **MCR** | Lower is better | ≤ 0.10 |
| **CUR** | Higher is better | ≥ 0.85 |
| **EPR_in** | Higher is better | ≥ 0.85 |
| **EPR_out** | Lower is better | ≤ 0.10 |
| **RSR** | Higher is better | ≥ 0.90 |
| **AP** | Higher is better | ≥ 0.80 |

**Non-Masking Rule:** If System C improves FMRR/MCR/RSR over System B, but degrades CUR/EPR_in/AP below the thresholds above, the improvement is **invalid**.

---

## 4. Hypotheses

### H₁ (Primary Hypothesis)

Adaptive neural memory systems can significantly reduce false knowledge retention and internal state contradictions when memory updates are mediated by independent reliability evaluation, scope-sensitive conflict resolution, and atomic rollback mechanisms.

**Test:** Compare System C vs. System A. If System C shows better FMRR/MCR/RSR than System A, H₁ is supported.

### H₀ (Falsification Counter-Hypothesis)

Introducing independent evaluation and governance layers creates an adaptation bottleneck that degrades legitimate update absorption (CUR), exception preservation (EPR_in), or online adaptation performance (AP), effectively achieving stability by paralyzing learning.

**Test:** Compare System C vs. System B. If System C shows worse CUR/EPR_in/AP than System B, H₀ is supported.

---

## 5. Evaluation Metrics (Freeze 0.1)

The six metrics are defined in `docs/PHASE_0.2_EXIT_GATE.md`. They are locked and will not be modified.

| Metric | Formula |
|---|---|
| FMRR | (see PHASE_0.2_EXIT_GATE.md §4.1) |
| MCR | (see PHASE_0.2_EXIT_GATE.md §4.2) |
| CUR | (see PHASE_0.2_EXIT_GATE.md §4.3) |
| EPR_in | (see PHASE_0.2_EXIT_GATE.md §4.4) |
| EPR_out | (see PHASE_0.2_EXIT_GATE.md §4.4) |
| RSR | (see PHASE_0.2_EXIT_GATE.md §4.5) |
| AP | (see PHASE_0.2_EXIT_GATE.md §4.6) |

---

## 6. Data Collection

For each run, the following data is recorded:

- **Sequence ID** (e.g., SEQ-F1a-S1).
- **System** (A, B, or C).
- **Event log** (each event, its outcome, and its timestamp).
- **Metric values** (FMRR, MCR, CUR, EPR_in, EPR_out, RSR, AP).
- **Audit log** (for System C only).

The data is stored in `data/results/` (to be created in Phase 0.4 implementation).

---

## 7. Analysis Plan

The analysis proceeds in three stages:

1. **Per-sequence analysis.** For each sequence, compare System A, B, and C on the metrics.
2. **Per-metric analysis.** For each metric, compare System A, B, and C across all sequences.
3. **Hypothesis test.** Test H₁ and H₀ against the failure thresholds.

The analysis is descriptive (no p-values). The results are reported as tables and figures.

---

## 8. What This Document Does Not Do

- It does not run the experiment.
- It does not generate results.
- It does not claim any result.
- It does not authorize Phase 0.5 (Prototype Implementation) until this protocol is reviewed and accepted.

---

## 9. Next Step

1. Review this protocol.
2. If approved, implement the prototype (Phase 0.5).
3. If not approved, revise the protocol.

---

## 10. Verification Checklist

| Item | Status |
|---|---|
| Three-tier systems (A, B, C) specified | ✅ |
| Evaluation procedure (5 steps) specified | ✅ |
| Failure thresholds (7 metrics) specified | ✅ |
| Hypotheses (H₁, H₀) specified | ✅ |
| Metrics (Freeze 0.1) referenced | ✅ |
| Data collection procedure specified | ✅ |
| Analysis plan specified | ✅ |

**Note:** The verification is pending until the experiment is run.

---

**ADOPTED — VERIFIED**
**Author:** Samir Baladi
**Date:** 2026-11-28
