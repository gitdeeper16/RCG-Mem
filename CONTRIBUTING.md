# Contributing to RCG-Mem

## Status

RCG-Mem is a **pre-experimental research project** investigating the reliability, consistency, and governance of adaptive neural memory. The project is at version 0.6.0 (Phase 0.6: Empirical Evaluation, preliminary results).

## What contributions are welcome

1. **Suggestions for improving the prototype** (e.g., correcting the MCR definition, adding new metrics, refining the reliability threshold).
2. **Additional synthetic sequences** covering new families (e.g., F5: Ambiguous Information) or new stressors (e.g., S4: Adversarial Injection).
3. **Sensitivity analyses** (reliability threshold 0.3 and 0.7; sequence length 10 or 20 events).
4. **Corrections to the metrics** (e.g., formalizing the MCR, RSR, AP definitions).
5. **Suggestions for a hybrid system** (B + C) that combines the strengths of both.

## What contributions are NOT accepted

1. Claims that RCG-Mem is an independent architectural dimension. The project is a **candidate**, not a result.
2. Claims that System C is superior. The empirical evaluation shows that System C fails on CUR and AP.
3. Claims that the results are final. The results are **preliminary** and will be refined in future iterations.
4. Unsupported assertions about real-world neural memory systems. The prototype is a mathematical simulation, not a full neural implementation.

## How to Contribute

1. Open an issue describing the contribution.
2. Reference the relevant section of the repository (e.g., `docs/PHASE_0.6_EMPIRICAL_EVALUATION.md`).
3. Submit a pull request.
4. Wait for review.

## Code of Conduct

Be precise. Distinguish between "simulation" and "real-world implementation." The central methodological virtue of this project is that it maintains this distinction consistently.

---

**RCG-Mem v0.6.0 — Towards Reliable and Governable Adaptive Neural Memory**
© 2026 Samir Baladi — Ronin Institute / Rite of Renaissance
DOI: [10.5281/zenodo.24632013](https://doi.org/10.5281/zenodo.24632013)
