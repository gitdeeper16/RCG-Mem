# RCG-Mem — Boundary Investigation

**Status:** 🟡 DRAFT — NOT REVIEWED, NOT SIGNED
**Date:** 2026-11-28
**Author:** Samir Baladi (with AI assistance)
**Reviewer:** _(to be assigned)_
**Verdict:** PENDING

---

## 0. Purpose

This document is a **boundary investigation**, not a Phase 0 architectural hypothesis. It asks whether the three pillars of RCG-Mem — **Reliability**, **Consistency**, and **Governance** of adaptive neural memory — are already covered by the existing Aether dimensions.

The investigation is structured around two architectural diagrams:
1. **The Three Systems Comparison** (System A: Baseline, System B: Controlled, System C: Governed).
2. **The RCG-Mem Three-Pillar Architecture** (nine functions across three pillars).

---

## 1. The Three Systems Comparison

The following table summarizes the three architectural systems and their relation to the three pillars.

| System | Description | Reliability | Consistency | Governance |
|---|---|:-:|:-:|:-:|
| **System A** | Baseline Memory (data access, resource allocation, security) | ❌ No | ❌ No | ❌ No |
| **System B** | Controlled Memory (adds Policy Layer) | ✅ Partial | ✅ Partial | 🟡 Partial (policy only) |
| **System C** | Governed Memory (adds Sovereign Governance Layer) | ✅ Full | ✅ Full | ✅ Full |

**Interpretation:**
- **System A** is the baseline: it stores data but does not guarantee reliability, consistency, or governance.
- **System B** adds a policy layer: it can enforce rules, but it does not provide sovereign governance (authority, audit, access control).
- **System C** adds a sovereign governance layer: it provides full governance, but it requires a new architectural primitive (the Sovereign Governance Layer).

**The central question of RCG-Mem:** Can **System C** be reconstructed through the composition of existing Aether dimensions, without introducing a new architectural primitive?

---

## 2. The Nine Functions (3 Pillars × 3 Functions)

The RCG-Mem Three-Pillar Architecture specifies nine functions. We examine each function against the existing Aether dimensions.

### Pillar 1: Reliability

| Function | Description | Existing Aether dimension(s) | Coverage |
|---|---|---|---|
| **Data Validation** | Validate data and connections | AetherProof (verification) | 🟡 Partial |
| **Error Correction** | Validate data and correct errors | AetherProof (verification), AetherFlow (remediation) | 🟡 Partial |
| **Robust Ingestion** | Robust ingestion and embed ingestion | AetherGit (storage), AetherFlow (integration) | 🟡 Partial |

**Preliminary finding for Reliability:** No single dimension covers reliability. The composition (Proof + Flow + Git) may cover it, but the mechanism is not explicitly documented.

### Pillar 2: Consistency

| Function | Description | Existing Aether dimension(s) | Coverage |
|---|---|---|---|
| **Semantic Synchronization** | Synchronize semantics across memory units | AetherMesh (state synchronization) | 🟡 Partial |
| **Transaction Logic** | Ensure transaction logic | AetherPolicy (rules), AetherGovern (authority) | 🟡 Partial |
| **Data Coherence** | Ensure data coherence and connections | AetherMesh (consistency), AetherAudit (evidence) | 🟡 Partial |

**Preliminary finding for Consistency:** AetherMesh covers state consistency, but not semantic consistency. The composition (Mesh + Policy + Audit) may cover it, but the mechanism is not explicitly documented.

### Pillar 3: Governance

| Function | Description | Existing Aether dimension(s) | Coverage |
|---|---|---|---|
| **Policy Enforcement** | Enforce policies and segment controls | AetherPolicy (policy lifecycle), AetherGovern (authority) | ✅ Full (policy) |
| **Audit Trails** | Record audit trails for background policy | AetherAudit (evidence, accountability) | ✅ Full |
| **Access Control** | Control access to memory units | AetherGovern (authority), AetherIdentity (identity) | ✅ Full |

**Preliminary finding for Governance:** AetherGovern + AetherPolicy + AetherAudit cover governance. However, they do not cover **memory-specific governance** (e.g., when a memory unit should be invalidated, revised, or forgotten).

---

## 3. The Atomic Restore Flow

The atomic restore flow is the mechanism that ensures **Reliability** across sessions. It consists of three steps:

| Step | Function | Existing Aether dimension(s) | Coverage |
|---|---|---|---|
| **1. Capture Snapshot** | Capture the current memory state | AetherGit (storage) | ✅ Full |
| **2. Rollback/Replay** | Roll back or replay to a known-good state | AetherFlow (remediation), AetherMesh (state) | 🟡 Partial |
| **3. Verify State** | Verify that the restored state is correct | AetherProof (verification), AetherAudit (evidence) | 🟡 Partial |

**Preliminary finding for Atomic Restore:** AetherGit covers snapshot capture. AetherFlow covers rollback/replay. AetherProof covers verification. But the **atomicity** of the three steps (i.e., the guarantee that the state is consistent during the restore) is not explicitly documented.

---

## 4. The Remainder Candidate

Based on the analysis of the nine functions and the atomic restore flow, the following **memory-specific responsibilities** are not explicitly covered by the existing dimensions:

| Responsibility | Covered by | Gap |
|---|---|---|
| **Memory reliability** (validity across sessions) | AetherGit (storage), AetherFlow (remediation), AetherProof (verification) | No dimension specifies how knowledge validity is maintained over time. |
| **Memory consistency** (semantic contradictions) | AetherMesh (state), AetherPolicy (rules), AetherAudit (evidence) | No dimension specifies how semantic contradictions between memory units are detected and resolved. |
| **Memory governance** (authorized mutation) | AetherGovern (authority), AetherPolicy (rules), AetherAudit (audit) | No dimension specifies the memory-specific rules for update, deletion, revision, and forgetting. |
| **Atomic restore** (consistency during restore) | AetherGit (snapshot), AetherFlow (rollback), AetherProof (verify) | No dimension specifies how the three steps are coordinated atomically. |

**This is a remainder candidate, not a confirmed remainder.** The existing dimensions may cover these responsibilities when composed. The boundary investigation must test the composition.

---

## 5. The Central Question of the Boundary Investigation

> Can the three pillars of RCG-Mem (Reliability, Consistency, Governance) — as specified by the nine functions and the atomic restore flow — be reconstructed through the combined operation of the existing Aether dimensions, without introducing an additional architectural primitive?

This question has four parts:

1. **Reliability:** Can the existing dimensions ensure that stored knowledge remains valid across sessions?
2. **Consistency:** Can the existing dimensions detect and resolve semantic contradictions between memory units?
3. **Governance:** Can the existing dimensions enforce memory-specific rules for update, deletion, revision, and forgetting?
4. **Atomicity:** Can the existing dimensions coordinate the three restore steps atomically?

If the answer to any part is "no", the remainder is real, and RCG-Mem may proceed to Phase 0.

---

## 6. What This Document Does Not Claim

- That RCG-Mem is independent.
- That the existing Aether dimensions are insufficient.
- That the boundary map is final.
- That Phase 0 should begin.
- That implementation should begin.

---

## 7. Next Step

1. Search the Aether texts for explicit statements about memory validity, semantic consistency, memory-specific governance, and atomic restore.
2. If none are found, record `Insufficient Evidence` and proceed to a compositional test.
3. If some are found, update the analysis and re-evaluate.

---

**PENDING — NOT REVIEWED, NOT SIGNED**
**Author:** Samir Baladi (with AI assistance)
**Date:** 2026-11-28
