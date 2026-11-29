# RCG-Mem — Status

**Version:** 0.6.0 (Empirical Evaluation)
**Phase:** 0.6 (Empirical Evaluation — Adopted, Preliminary Results)
**Decision:** Phase 0.6 completed. Results preliminary.
**DOI:** [10.5281/zenodo.24632013](https://doi.org/10.5281/zenodo.24632013)
**Figshare DOI:** [10.6084/m9.figshare.35148325](https://doi.org/10.6084/m9.figshare.35148325)
**Implementation:** Prototype completed (mathematical simulation, not full neural implementation)

---

## Current Status

| Element | Status |
|---|---|
| Project initialization | ✅ Complete |
| Phase 0.1 (Metrics Freeze) | ✅ Frozen |
| Phase 0.2 (Architecture Specification) | ✅ Adopted (v0.2.1) |
| Phase 0.3 (Synthetic Dataset) | ✅ Adopted (12 sequences, 120 events) |
| Phase 0.4 (Experimental Protocol) | ✅ Adopted |
| Phase 0.5 (Prototype Implementation) | ✅ Completed (36 runs) |
| Phase 0.6 (Empirical Evaluation) | ✅ **Adopted** (Preliminary Results) |

---

## Phase 0.6 — Key Findings

| System | FMRR ↓ | MCR ↓ | CUR ↑ | EPR_in ↑ | RSR ↑ | AP ↑ |
|---|---|---|---|---|---|---|
| **A (Baseline)** | 0.29 | 0.21 | 1.00 | 0.75 | 0.00 | 0.88 |
| **B (Controlled)** | 0.17 | 0.21 | 1.00 | 1.00 | 0.00 | 1.00 |
| **C (Governed)** | 0.17 | **0.00** | 0.75 | 1.00 | **1.00** | 0.88 |

**Recommendation:** System B (Controlled Memory) offers the best balance. System C is appropriate only if governance is the top priority, at the cost of CUR and AP.

**Hypothesis Test:**
- H₁ (Primary): **Partially supported.**
- H₀ (Falsification): **Supported** (adaptation bottleneck in System C).

---

## Next Step

The project is ready for public release (v0.6.0). Future work: improve System B (reduce MCR), improve System C (reduce CUR bottleneck), test on larger datasets.

---

**RCG-Mem is a candidate, not a result.**

**DOI:** [10.5281/zenodo.24632013](https://doi.org/10.5281/zenodo.24632013)
**Figshare DOI:** [10.6084/m9.figshare.35148325](https://doi.org/10.6084/m9.figshare.35148325)
**Date:** 2026-11-28
