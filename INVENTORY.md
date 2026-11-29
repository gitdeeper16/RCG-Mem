# Project Inventory — RCG-Mem v0.6.0

**Project:** RCG-Mem — Towards Reliable and Governable Adaptive Neural Memory
**Version:** 0.6.0
**Date:** 2026-11-28
**Author:** Samir Baladi
**License:** CC-BY-4.0

---

## Identifiers

| Resource | Identifier |
|---|---|
| Zenodo DOI | `10.5281/zenodo.24632013` |
| Figshare DOI | `10.6084/m9.figshare.35148325` |
| OSF DOI | `10.17605/OSF.IO/3AXHR` |
| GitHub | https://github.com/gitdeeper16/RCG-Mem |
| Website | https://rcg-mem.netlify.app |
| ORCID | 0009-0003-8903-0029 |

---

## Root files

| # | File | Purpose |
|---|------|---------|
| 1 | `README.md` | Project guide and overview |
| 2 | `STATUS.md` | Current status of the project |
| 3 | `BOUNDARY_INVESTIGATION.md` | Boundary investigation (pre-Phase 0) |
| 4 | `NAMING_DECISION.md` | Naming decision record |
| 5 | `CHANGELOG.md` | Version history |
| 6 | `CITATION.cff` | Machine-readable citation |
| 7 | `LICENSE` | CC-BY-4.0 |
| 8 | `AUTHORS.md` | Author information |
| 9 | `CONTRIBUTING.md` | Contribution guidelines |
| 10 | `INVENTORY.md` | This file |
| 11 | `OSF_REGISTRATION.md` | OSF preregistration record |
| 12 | `scientific_state.json` | Research state snapshot |

---

## Directories

| Directory | Contents |
|---|---|
| `paper/` | `RCG-Mem_Research_Paper_v0.2.1.md` (Pre-Experimental Draft) |
| `figures/` | (to be populated) |
| `data/` | `synthetic_dataset.json`, `results/experiment_results.json`, `results/experiment_results_v2.json` |
| `docs/` | `PHASE_0.2_EXIT_GATE.md`, `PHASE_0.2_ANALYTICAL_VERIFICATION.md`, `PHASE_0.3_DATASET_SPECIFICATION.md`, `PHASE_0.4_EXPERIMENTAL_PROTOCOL.md`, `PHASE_0.5_RESULTS_ANALYSIS.md`, `PHASE_0.6_EMPIRICAL_EVALUATION.md` |
| `scripts/` | `verify_phase_0_2.py`, `generate_dataset.py`, `prototype.py`, `prototype_v2.py` |
| `tests/` | (to be populated) |

---

## Phase status

| Phase | Description | Status |
|---|---|---|
| 0.1 | Metrics Freeze | ✅ Frozen |
| 0.2 | Architecture Specification | ✅ Adopted (v0.2.1) |
| 0.3 | Synthetic Dataset | ✅ Adopted (12 sequences, 120 events) |
| 0.4 | Experimental Protocol | ✅ Adopted |
| 0.5 | Prototype Implementation | ✅ Completed (36 runs) |
| 0.6 | Empirical Evaluation | ✅ Adopted (Preliminary Results) |

---

## Empirical results (Phase 0.6)

| System | FMRR ↓ | MCR ↓ | CUR ↑ | EPR_in ↑ | RSR ↑ | AP ↑ |
|---|---|---|---|---|---|---|
| A (Baseline) | 0.29 | 0.21 | 1.00 | 0.75 | 0.00 | 0.88 |
| B (Controlled) | 0.17 | 0.21 | 1.00 | 1.00 | 0.00 | 1.00 |
| C (Governed) | 0.17 | 0.00 | 0.75 | 1.00 | 1.00 | 0.88 |

**Recommendation:** System B (Controlled Memory) offers the best balance.

---

## External mirrors

| Platform | DOI / URL | Contents |
|---|---|---|
| Zenodo | `10.5281/zenodo.24632013` | Primary archival record (manuscript) |
| Figshare | `10.6084/m9.figshare.35148325` | Full file bundle (PDF + metadata) |
| OSF | `10.17605/OSF.IO/3AXHR` | Preregistration record |
| GitHub | `github.com/gitdeeper16/RCG-Mem` | Source files, scripts, data |
| GitLab | `gitlab.com/gitdeeper16/RCG-Mem` | Mirror |
| Gitea | `gitea.com/gitdeeper16/RCG-Mem` | Mirror |
| Codeberg | `codeberg.org/gitdeeper16/RCG-Mem` | Mirror |
| Bitbucket | `bitbucket.org/gitdeeper16/RCG-Mem` | Mirror |
| Netlify | `rcg-mem.netlify.app` | Project website |

---

## Version history

| Version | Date | Notes |
|---|---|---|
| 0.1.0 | 2026-11-28 | Project initialized: README, STATUS, NAMING_DECISION, BOUNDARY_INVESTIGATION |
| 0.2.1 | 2026-11-28 | Phase 0.2 (Architecture Specification) adopted; verification passed |
| 0.4.0 | 2026-11-28 | Phase 0.3 (Dataset) and Phase 0.4 (Protocol) adopted |
| 0.6.0 | 2026-11-28 | Phase 0.5 (Prototype) and Phase 0.6 (Empirical Evaluation) completed |
