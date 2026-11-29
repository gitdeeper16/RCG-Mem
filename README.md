<div align="center">

# RCG-Mem — Towards Reliable and Governable Adaptive Neural Memory

### A Boundary Investigation of Reliability, Consistency, and Governance in Adaptive Memory

*A falsification-first investigation of whether adaptive neural memory can be made reliable, consistent, and governable without reducing it to static storage or losing the capacity for adaptation.*

[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24632013-blue)](https://doi.org/10.5281/zenodo.24632013)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35148325-orange)](https://doi.org/10.6084/m9.figshare.35148325)
[![OSF Registration](https://img.shields.io/badge/OSF%20Registration-10.17605%2FOSF.IO%2F3AXHR-blue)](https://doi.org/10.17605/OSF.IO/3AXHR)
[![OSF Registration](https://img.shields.io/badge/OSF%20Registration-pending-lightgrey)](https://osf.io)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Version](https://img.shields.io/badge/Version-0.1.0-blue)](CHANGELOG.md)
[![Phase](https://img.shields.io/badge/Phase%200.2%20Adopted-brightgreen)](#boundary-investigation)
[![Scope](https://img.shields.io/badge/Scope-boundary%20investigation%20only-informational)](#what-this-repository-does-not-claim)

[**Boundary Investigation**](BOUNDARY_INVESTIGATION.md) ·
[Website](https://rcg-mem.netlify.app) ·
[GitHub](https://github.com/gitdeeper16/RCG-Mem) ·
[Data](data/)

</div>

---

> [!IMPORTANT]
> **Scope of the finding.** It concerns **the boundary between adaptive memory and the existing Aether dimensions**. It does **not** claim that any existing dimension is insufficient, and it does **not** claim that RCG-Mem is an independent architectural dimension.

> [!NOTE]
> **Version 0.1.0** initializes the project. The boundary investigation is in progress. No Phase 0 hypothesis is stated yet. **A.3 remains NOT OPENED.**

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Research questions](#research-questions)
- [Scope](#scope)
- [Methodological framework](#methodological-framework)
- [Boundary Investigation](#boundary-investigation)
- [Findings (preliminary)](#findings-preliminary)
- [Figures](#figures)
- [Repository structure](#repository-structure)
- [Key sources](#key-sources)
- [What this repository does not claim](#what-this-repository-does-not-claim)
- [Research limitations](#research-limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

The project asks whether adaptive neural memory can be made reliable, consistent, and governable — without reducing it to static storage or losing the capacity for adaptation.

Three pillars are the initial scope:

- **Reliability:** knowledge remains valid across sessions and contexts.
- **Consistency:** no contradictions between stored knowledge units.
- **Governance:** memory updates, deletions, and revisions are subject to explicit authority and audit.

```mermaid
flowchart LR
    subgraph A[Adaptive memory — the problem]
      A1[Knowledge acquired] --> A2[Knowledge consolidated] --> A3[Knowledge retrieved] --> A4[Knowledge revised or forgotten]
    end
    subgraph B[RCG-Mem — the three pillars]
      B1[Reliability] --- B2[Consistency] --- B3[Governance]
    end
    A2 -. "validity? contradiction?" .-> B1
    A3 -. "authority?" .-> B3
    style A2 fill:#fdecea,stroke:#b03a2e
    style A3 fill:#fdecea,stroke:#b03a2e
```

[!NOTE]
The project does not propose a new architecture. It audits whether the three pillars are already covered by the existing Aether dimensions.

Central question

Can adaptive neural memory be made reliable, consistent, and governable without reducing it to static storage or losing the capacity for adaptation?

Component Focus Status
Reliability Validity of knowledge across sessions 🟡 Under investigation
Consistency No contradictions between memory units 🟡 Under investigation
Governance Authorized mutation of memory 🟡 Under investigation

Research questions

ID Question Status
RQ1 How does adaptive memory differ from static storage? 🟡 Pending
RQ2 What makes memory "reliable" in a multi-agent setting? 🟡 Pending
RQ3 What makes memory "consistent" across agents and sessions? 🟡 Pending
RQ4 What makes memory "governable" (who may update, delete, revise)? 🟡 Pending

Scope

In scope Out of scope
Boundary investigation Implementation
Conceptual analysis of reliability, consistency, governance Experiments
Relation to existing Aether dimensions Benchmarks
The three pillars (Reliability, Consistency, Governance) Architectural redesign

Explicit non-goals: proving that existing dimensions are insufficient; proposing a new architecture; implementing a prototype.

Methodological framework

The boundary investigation applies a three-step procedure. It is an analytical device, not a claim about an Aether process.

Step Element Status
1 Identify the three pillars (Reliability, Consistency, Governance) ✅ Documented
2 Map each pillar to the existing Aether dimensions 🟡 In progress
3 Test the composition (does the composition cover the pillars?) ❌ Pending

A pillar is counted as covered only if at least one existing dimension (or a composition of dimensions) provides the mechanism, and the mechanism is documented in the Aether texts.

Boundary Investigation

The project begins with a boundary investigation: a pre-Phase-0 test to determine whether a genuine architectural gap exists between adaptive memory and the existing Aether dimensions.

Document: BOUNDARY_INVESTIGATION.md

Preliminary findings:

Pillar Covered by Gap
Reliability None explicitly No dimension specifies how knowledge validity is maintained over time.
Consistency AetherMesh (state), AetherAudit (evidence) No dimension specifies how semantic contradictions between memory units are detected and resolved.
Governance AetherGovern (authority), AetherPolicy (rules) No dimension specifies the memory-specific rules for update, deletion, revision, and forgetting.

Note. These are preliminary findings, not a confirmed remainder. The composition may cover the pillars. The boundary investigation must test it.

Findings (preliminary)

Finding Status
Adaptive memory has three pillars: reliability, consistency, governance ✅ Documented
AetherGit provides storage, not memory reliability ✅ Documented
AetherMesh provides state consistency, not semantic consistency ✅ Documented
AetherGovern provides authority, not memory governance ✅ Documented
AetherPolicy provides rules, not memory-specific rules ✅ Documented
AetherAudit provides records, not memory governance ✅ Documented
Complete coverage of the three pillars 🟡 Under investigation

[!NOTE]
"Under investigation" is not "absent." The boundary investigation is in progress. The composition test will determine whether the pillars are covered.

Figures

Figures will be added when the boundary investigation produces them. Planned figures:

1. Fig 1 — The three pillars of RCG-Mem (Reliability, Consistency, Governance).
2. Fig 2 — Adaptive memory lifecycle (acquisition → consolidation → retrieval → revision/forgetting).
3. Fig 3 — The boundary map (RCG-Mem vs. existing Aether dimensions).
4. Fig 4 — The composition test (does the composition cover the three pillars?).
5. Fig 5 — The remainder candidate (if any).

Repository structure

```text
RCG-Mem/
├── README.md
├── STATUS.md
├── BOUNDARY_INVESTIGATION.md
├── NAMING_DECISION.md
├── CHANGELOG.md
├── CITATION.cff
├── scientific_state.json
├── LICENSE
├── paper/            # (to be populated)
├── figures/          # (to be populated)
├── data/             # (to be populated)
├── docs/             # (to be populated)
├── scripts/          # (to be populated)
└── tests/            # (to be populated)
```

Key sources

ID Source Role Status
T1 Titans (2026) Adaptive memory architecture 📖 To be reviewed
T2 MIRAS (2026) Adaptive memory architecture 📖 To be reviewed
A1 AetherGit Storage and versioning 📖 To be reviewed
A2 AetherMesh Distribution and consistency 📖 To be reviewed
A3 AetherGovern Authority and policy 📖 To be reviewed
A4 AetherPolicy Policy lifecycle and enforcement 📖 To be reviewed
A5 AetherAudit Evidence and accountability 📖 To be reviewed
A6 AetherHuman Human participation (candidate reference) 📖 To be reviewed

Note. The key sources are to be reviewed in the boundary investigation.

What this repository does not claim

· ✖ That RCG-Mem is an independent architectural dimension.
· ✖ That the existing Aether dimensions are insufficient.
· ✖ That a prototype or implementation is planned.
· ✖ Any causal claim beyond the boundary investigation.
· ✖ A complete inventory of adaptive memory systems.

Research limitations

ID Limitation Note
L1 Access to Titans and MIRAS These are recent proposals; their full specifications may not be publicly available.
L2 Conceptual vs. empirical The boundary investigation is conceptual; no experiments are conducted.
L3 Scope of the Aether dimensions The existing Aether dimensions are themselves candidates; their independence is undetermined.
L4 No independent review to date Author-only reasoning.
L5 No implementation The project is a boundary investigation, not an implementation.

Citation

Machine-readable metadata is in CITATION.cff.

APA

Baladi, S. (2026). RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory (Version 0.1.0). Zenodo. https://doi.org/10.5281/zenodo.24632013

OSF Preregistration: https://doi.org/10.17605/OSF.IO/[to-be-assigned]

Figshare DOI: https://doi.org/10.6084/m9.figshare.[to-be-assigned]

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@misc{baladi2026rcgmem,
  author    = {Baladi, Samir},
  title     = {RCG-Mem: Towards Reliable and Governable Adaptive Neural Memory},
  year      = {2026},
  version   = {0.1.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24632013},
  url       = {https://doi.org/10.5281/zenodo.24632013},
  note      = {Boundary Investigation}
}
```

</details>

Author

Samir Baladi — Principal Investigator, Author and Protocol Designer, Ronin Institute / Rite of Renaissance

 
Email gitdeeper@gmail.com
ORCID 0009-0003-8903-0029
Website rcg-mem.netlify.app
Zenodo 10.5281/zenodo.24632013
Figshare 10.6084/m9.figshare.[to-be-assigned]
OSF 10.17605/OSF.IO/[to-be-assigned]
Mirrors GitHub · GitLab · Gitea · Codeberg · Bitbucket

License

Documentation and paper: CC BY 4.0.

---

<div align="center">

RCG-Mem — Towards Reliable and Governable Adaptive Neural Memory v0.1.0

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

</div>
