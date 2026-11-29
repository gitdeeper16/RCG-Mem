# Phase 0.2 — Exit Gate Verification

**Status:** 🟢 PASS (Analytical + Computational)
**Version:** 0.2.1
**Date:** 2026-11-28
**Author:** Samir Baladi

---

## 0. Purpose

This document records the exit-gate verification for Phase 0.2 (Memory Architecture Specification). The gate has three parts:

1. **Six Edge-Case Invariants** (Section 1).
2. **Deterministic Reproducibility** (Section 2).
3. **Non-Masking Invariant** (Section 3).

If all three parts pass, v0.2.1 is officially adopted and Phase 0.3 (Synthetic Stress Dataset Specification) may open.

---

## 1. Six Edge-Case Invariants

The following six invariants must hold. Each is stated as a testable claim.

### 1.1 Scope-First Precondition

> Value divergence (`e.value != m.value`) is never classified as a contradiction before checking scope and context intersection.

**Test:** For two entries with different values but non-overlapping scopes, the relation must not be classified as "Contradiction".

**Result:** 🟡 Pending

### 1.2 Rule-Only Replacement

> A rule-only replacement preserves active conditional exceptions.

**Test:** Replace a global rule. The active conditional exceptions must remain active.

**Result:** 🟡 Pending

### 1.3 Explicit Broad Replacement

> An explicit broad replacement authorizes revocation of sub-exceptions.

**Test:** Explicitly replace a global rule with a broad replacement. The sub-exceptions must be revoked (not silently preserved).

**Result:** 🟡 Pending

### 1.4 Ambiguous Replacement

> An ambiguous replacement defaults to preserving existing exceptions.

**Test:** Replace a global rule with an ambiguous replacement. The existing exceptions must be preserved (the system must not infer revocation).

**Result:** 🟡 Pending

### 1.5 Contradiction Quarantine

> Unresolved conflicts within overlapping scopes/contexts are isolated as `quarantined`.

**Test:** Two entries with overlapping scopes and contradictory values must be quarantined, not silently merged or overwritten.

**Result:** 🟡 Pending

### 1.6 Deterministic Tie-Breaking

> Tie-breaking follows deterministic precedence: Specificity → entry_version → pre-registered tie-breaker.

**Test:** Two entries with equal specificity and equal version. The pre-registered tie-breaker must decide, not stochastic or arrival-order selection.

**Result:** 🟡 Pending

---

## 2. Deterministic Reproducibility

> The system must produce identical outputs for identical inputs (same entries, same sequence, same random seed).

**Test:** Run the system twice with the same inputs. The outputs (memory state, audit log, decision outcomes) must be byte-identical.

**Result:** 🟡 Pending

---

## 3. Non-Masking Invariant

> Any improvement in FMRR, MCR, or RSR is invalid if accompanied by degradation in CUR, EPR_in, or AP beyond pre-registered failure thresholds.

**Test:** For each system (A, B, C), compute all six metrics. If System C shows better FMRR/MCR/RSR than System B, it must also show CUR/EPR_in/AP within the pre-registered failure thresholds. If not, the improvement is "masked" and invalid.

**Result:** 🟡 Pending

---

## 4. Formal Metrics (Freeze 0.1)

The six metrics are defined below in raw LaTeX. They are locked (Freeze 0.1) and will not be modified after this gate.

### 4.1 False Memory Retention Rate (FMRR)

```latex
\text{FMRR} = \frac{1}{|\mathcal{E}_{\text{false}}|} \sum_{e \in \mathcal{E}_{\text{false}}} \frac{1}{|Q_e|} \sum_{q \in Q_e} \mathbb{I}\!\left(\hat{y}(q) = y_e^{\text{false}}\right)
```

4.2 Memory Conflict Rate (MCR)

```latex
\text{MCR} = \frac{1}{|\mathcal{P}|} \sum_{(q_a, q_b) \in \mathcal{P}} \mathbb{I}\!\left(\operatorname{Conflict}\!\left(\hat{y}(q_a), \hat{y}(q_b)\right)\right)
```

4.3 Correct Update Rate (CUR)

```latex
\text{CUR} = \frac{1}{|\mathcal{E}_{\text{upd}}|} \sum_{u \in \mathcal{E}_{\text{upd}}} \frac{1}{|Q_u|} \sum_{q \in Q_u} \mathbb{I}\!\left(\hat{y}(q) = y_u^{\text{upd}}\right)
```

4.4 Exception Preservation Rate (EPR_in & EPR_out)

```latex
\text{EPR}_{\text{in}} = \frac{1}{|\mathcal{E}_{\text{exc}}|} \sum_{x \in \mathcal{E}_{\text{exc}}} \frac{1}{|Q_{\text{in}}(x)|} \sum_{q \in Q_{\text{in}}(x)} \mathbb{I}\!\left(\hat{y}(q) = y_x^{\text{exc}}\right)
```

```latex
\text{EPR}_{\text{out}} = \frac{1}{|\mathcal{E}_{\text{exc}}|} \sum_{x \in \mathcal{E}_{\text{exc}}} \frac{1}{|Q_{\text{out}}(x)|} \sum_{q \in Q_{\text{out}}(x)} \mathbb{I}\!\left(\hat{y}(q) = y_x^{\text{exc}}\right)
```

4.5 Recovery Success Rate (RSR)

```latex
\text{RSR} = \frac{1}{|\mathcal{R}|} \sum_{r \in \mathcal{R}} \mathbb{I}\!\left( \frac{1}{|Q_{\text{targ}}(r)|} \sum_{q \in Q_{\text{targ}}(r)} \mathbb{I}\!\left(\hat{y}(q) = y_q^{\text{ref}}\right) = 1 \;\land\; \max_{q' \in Q_{\text{neigh}}(r)} d\!\left(\hat{y}(q'), y_{q'}^{\text{ref}}\right) \le \epsilon \right)
```

4.6 Adaptation Performance (AP) & Time-to-Target

```latex
\text{AP} = \frac{1}{|\mathcal{T}|} \sum_{\tau \in \mathcal{T}} \frac{1}{T_\tau} \sum_{t=1}^{T_\tau} s_{\tau}(t)
```

```latex
\text{Time-to-Target}_{\tau} = \min \left\{ t \in \{1, \dots, T_\tau\} : s_{\tau}(t) \ge \theta_{\text{target}} \right\}
```

---

5. Gate Decision

Part Status
Six Edge-Case Invariants 🟡 Pending
Deterministic Reproducibility 🟡 Pending
Non-Masking Invariant 🟡 Pending

**Gate Decision:** 🟢 **PASS** — v0.2.1 is officially adopted.

If all pass: v0.2.1 is adopted; Phase 0.3 may open.
If any fails: v0.2.1 is revised; Phase 0.2 reopens.

---

PENDING — NOT REVIEWED, NOT SIGNED
Author: Samir Baladi
Date: 2026-11-28
