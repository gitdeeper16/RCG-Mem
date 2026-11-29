# Changelog

All notable changes to this project will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.6.0] — 2026-11-28

### Added

- **Phase 0.6 (Empirical Evaluation)**: Evaluated the three memory systems (A, B, C) on the synthetic dataset (36 runs).
- **Results**: System A: FMRR=0.29, MCR=0.21, CUR=1.00, EPR_in=0.75, RSR=0.00, AP=0.88; System B: FMRR=0.17, MCR=0.21, CUR=1.00, EPR_in=1.00, RSR=0.00, AP=1.00; System C: FMRR=0.17, MCR=0.00, CUR=0.75, EPR_in=1.00, RSR=1.00, AP=0.88.
- **Recommendation**: System B (Controlled Memory) offers the best balance. System C is appropriate only if governance is the top priority.
- **Hypothesis test**: H1 (primary) partially supported; H0 (falsification) supported (adaptation bottleneck in System C).
- **OSF Preregistration** (DOI: `10.17605/OSF.IO/3AXHR`).
- `docs/PHASE_0.6_EMPIRICAL_EVALUATION.md` — full empirical evaluation report.
- `scripts/prototype_v2.py` — corrected prototype (MCR definition, RSR added).
- `data/results/experiment_results_v2.json` — 36 runs (v2).

### Identifiers

- Zenodo DOI: `10.5281/zenodo.24632013`
- Figshare DOI: `10.6084/m9.figshare.35148325`
- OSF DOI: `10.17605/OSF.IO/3AXHR`
- GitHub: https://github.com/gitdeeper16/RCG-Mem

---

## [0.4.0] — 2026-11-28

### Added

- **Phase 0.3 (Synthetic Dataset)**: Adopted. 12 sequences, 120 events.
- **Phase 0.4 (Experimental Protocol)**: Adopted. Three-tier systems (A, B, C), 7 metrics, failure thresholds.
- `docs/PHASE_0.3_DATASET_SPECIFICATION.md`
- `docs/PHASE_0.4_EXPERIMENTAL_PROTOCOL.md`
- `scripts/generate_dataset.py` — synthetic dataset generator (seed=42).

---

## [0.2.1] — 2026-11-28

### Added

- **Phase 0.2 (Architecture Specification)**: Adopted (v0.2.1).
- `docs/PHASE_0.2_EXIT_GATE.md` — six edge-case invariants + determinism + non-masking invariant.
- `docs/PHASE_0.2_ANALYTICAL_VERIFICATION.md` — analytical verification (all pass).
- `scripts/verify_phase_0_2.py` — computational verification (all pass).

---

## [0.1.0] — 2026-11-28

### Added

- Initial project initialization: `README.md`, `STATUS.md`, `NAMING_DECISION.md`, `LICENSE`.
- `BOUNDARY_INVESTIGATION.md` — boundary investigation (pre-Phase 0).
- `docs/PHASE_0.5_RESULTS_ANALYSIS.md` (later superseded by Phase 0.6).
- Zenodo DOI: `10.5281/zenodo.24632013`.
- Figshare DOI: `10.6084/m9.figshare.35148325`.

---

## [Unreleased]

### Planned

- Phase 0.7: Hybrid system (B + C) that combines the strengths of both.
- Larger dataset (20–50 events per sequence).
- Sensitivity analysis (reliability threshold 0.3 and 0.7).
- Independent review (Phase 2).

---

[0.6.0]: https://doi.org/10.5281/zenodo.24632013
[0.4.0]: https://doi.org/10.5281/zenodo.24632013
[0.2.1]: https://doi.org/10.5281/zenodo.24632013
[0.1.0]: https://doi.org/10.5281/zenodo.24632013
