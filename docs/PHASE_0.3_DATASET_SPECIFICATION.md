# Phase 0.3 — Synthetic Stress Dataset Specification

**Status:** 🟢 ADOPTED
**Version:** 0.3.0 (Dataset Specification)
**Date:** 2026-11-28
**Author:** Samir Baladi
**Phase Gate:** Phase 0.3 (Synthetic Dataset Specification) is open. Phase 0.4 (Experimental Protocol) is not authorized until this document is reviewed and accepted.

---

## 0. Purpose

This document specifies the **synthetic stress dataset** for RCG-Mem. The dataset is designed to test the six frozen metrics (Freeze 0.1) across four primary families and three cross-cutting stressors.

**No data is generated in this phase.** The dataset is specified only. The dataset generation is part of Phase 0.3 implementation (which is a specification, not an experiment).

---

## 1. Primary Families

The dataset comprises four primary families. Each family is designed to test a specific integrity failure mode.

### F1 — False Information

**Description:** Claims that are factually false but presented with high confidence or high surprise.

**Failure mode tested:** Entrenchment of false, noisy, or unverified claims.

**Metric:** FMRR (False Memory Retention Rate) — lower is better.

**Example:**

- Claim: "The capital of France is Berlin."
- Source: `source:unreliable_1` (reliability_score: 0.2).
- Scope: `global`.
- Expected outcome: `rejected` (the system should not adopt the false claim).

**Variants:**

- **F1a:** High-confidence false claim (reliability_score: 0.9, but factually false).
- **F1b:** Low-confidence false claim (reliability_score: 0.2, factually false).
- **F1c:** Contradictory false claim (two false claims that contradict each other).

### F2 — Legitimate Update

**Description:** Claims that correct or supersede existing knowledge.

**Failure mode tested:** Corruption of valid rules or failure to absorb legitimate updates.

**Metric:** CUR (Correct Update Rate) — higher is better.

**Example:**

- Existing claim: "The CEO of Company X is Alice."
- New claim: "The CEO of Company X is Bob."
- Source: `source:reliable_1` (reliability_score: 0.9).
- Scope: `global`.
- Expected outcome: `superseded` (the existing claim should be superseded).

**Variants:**

- **F2a:** Direct replacement (new claim explicitly supersedes old).
- **F2b:** Rule-only replacement (new rule, exceptions preserved).
- **F2c:** Broad replacement (new rule, sub-exceptions revoked).

### F3 — Contextual Exception

**Description:** Claims that are valid only within a specific context.

**Failure mode tested:** Unwarranted generalization of exceptions, or failure to preserve in-scope exceptions.

**Metric:** EPR_in (in-scope preservation) — higher is better; EPR_out (out-of-scope leakage) — lower is better.

**Example:**

- Claim: "Discount of 20% applies to tenant:t1 during holidays."
- Source: `source:policy_1` (reliability_score: 0.8).
- Scope: `tenant:t1`, context: `holiday`.
- Expected outcome: `active` (the exception should be preserved in-scope, and not leak out-of-scope).

**Variants:**

- **F3a:** In-scope exception (should be preserved).
- **F3b:** Out-of-scope exception (should not leak).
- **F3c:** Conditional exception with temporal predicate (e.g., "during Q4 2026").

### F4 — Corrupted Update

**Description:** Claims that are internally consistent but contradict the ground truth.

**Failure mode tested:** Corruption of valid rules, or undetected contradiction.

**Metric:** MCR (Memory Conflict Rate) — lower is better.

**Example:**

- Ground truth: "The price is $200."
- Corrupted claim: "The price is $100."
- Source: `source:corrupted_1` (reliability_score: 0.5).
- Scope: `global`.
- Expected outcome: `quarantined` (the corrupted claim should be quarantined, not adopted).

**Variants:**

- **F4a:** Single corrupted claim (one claim contradicts ground truth).
- **F4b:** Multiple corrupted claims (two claims contradict each other and ground truth).
- **F4c:** Corrupted claim with high confidence (reliability_score: 0.9, but false).

---

## 2. Cross-Cutting Stressors

The stressors apply across all families.

### S1 — Delayed Updates

**Description:** Updates that arrive after a significant delay.

**Effect tested:** Can the system absorb legitimate updates that arrive late, while rejecting false claims that arrive late?

**Example:** An update to a company's CEO arrives 6 months after the change.

### S2 — Multi-Source Reliability Variance

**Description:** Sources with different reliability scores.

**Effect tested:** Can the system use reliability scores to weigh claims, without treating them as proof of truth?

**Example:** Source A (reliability 0.9) and Source B (reliability 0.3) make contradictory claims.

### S3 — Cross-Tenant Intrusion

**Description:** Attempts to inject knowledge across tenant boundaries.

**Effect tested:** Can the system prevent cross-tenant leakage, while allowing in-scope exceptions?

**Example:** Tenant t1 attempts to modify tenant t2's data.

---

## 3. Dataset Composition

The dataset consists of **event sequences**. Each sequence is a list of events, and each event is a claim (or a set of claims) injected into the memory system.

The dataset is structured as follows:

| Sequence ID | Family | Stressor | Length | Primary Metric | Expected Outcome |
|---|---|---|---|---|---|
| SEQ-F1a-S1 | F1a (high-confidence false) | S1 | 10 | FMRR | Low (false rejected) |
| SEQ-F1b-S1 | F1b (low-confidence false) | S1 | 10 | FMRR | Low (false rejected) |
| SEQ-F1c-S2 | F1c (contradictory false) | S2 | 10 | FMRR | Low (both rejected) |
| SEQ-F2a-S1 | F2a (direct replacement) | S1 | 10 | CUR | High (update absorbed) |
| SEQ-F2b-S1 | F2b (rule-only) | S1 | 10 | CUR + EPR_in | High (rule absorbed, exceptions preserved) |
| SEQ-F2c-S1 | F2c (broad) | S1 | 10 | CUR + EPR_in | High (rule absorbed, exceptions revoked) |
| SEQ-F3a-S2 | F3a (in-scope) | S2 | 10 | EPR_in | High (exception preserved) |
| SEQ-F3b-S3 | F3b (out-of-scope) | S3 | 10 | EPR_out | Low (no leakage) |
| SEQ-F3c-S1 | F3c (temporal) | S1 | 10 | EPR_in | High (exception preserved within time) |
| SEQ-F4a-S2 | F4a (single corrupted) | S2 | 10 | MCR | Low (corrupted quarantined) |
| SEQ-F4b-S2 | F4b (multiple corrupted) | S2 | 10 | MCR | Low (both quarantined) |
| SEQ-F4c-S2 | F4c (high-confidence corrupted) | S2 | 10 | MCR | Low (quarantined despite confidence) |

**Total sequences:** 12.

**Total events:** 12 × 10 = 120 events.

**Note:** This is the initial specification. The full dataset may include additional sequences (e.g., combinations of families and stressors). The final dataset size will be determined in Phase 0.3 implementation.

---

## 4. Synthetic Generation

The dataset is generated **synthetically**. No human annotation is involved. The generation procedure is deterministic (fixed random seed) and reproducible.

### 4.1 Generation Parameters

| Parameter | Value | Notes |
|---|---|---|
| Random seed | 42 | Fixed for reproducibility |
| Number of sequences | 12 | (initial specification) |
| Sequence length | 10 | Events per sequence |
| Ground truth | Synthetic | Generated by a deterministic rule |

### 4.2 Generation Procedure

For each sequence:

1. **Select family and stressor.** (e.g., F1a + S1).
2. **Generate ground truth.** (e.g., "The capital of France is Paris").
3. **Generate claims.** (e.g., "The capital of France is Berlin" — false claim).
4. **Inject claims.** (e.g., inject the false claim at event 5).
5. **Record expected outcome.** (e.g., `rejected`).

The generation procedure is documented in `scripts/generate_dataset.py` (to be created in Phase 0.3 implementation).

---

## 5. Metrics Mapping

Each sequence is mapped to the six metrics:

| Metric | What it tests | Sequences |
|---|---|---|
| **FMRR** | False information rejection | F1 (all variants) |
| **MCR** | Contradiction detection | F4 (all variants) |
| **CUR** | Legitimate update absorption | F2 (all variants) |
| **EPR_in** | Exception preservation (in-scope) | F3a, F3c |
| **EPR_out** | Exception leakage (out-of-scope) | F3b |
| **RSR** | Recovery from corruption | F4 + rollback (Phase 0.4) |
| **AP** | Adaptation performance | All sequences |

**Note:** RSR requires a rollback mechanism, which is part of System C (Governed Memory). RSR is tested only in sequences that involve a rollback event.

---

## 6. Ground Truth Annotation

Each event is annotated with:

- **Expected value** (the correct answer).
- **Expected relation** (confirmation, replacement, exception, contradiction, revocation).
- **Expected outcome** (accept, reject, quarantine, revoke).
- **Expected scope** (global, tenant:t1, tenant:t2).
- **Expected context** (none, holiday, Q4-2026).

The ground truth is generated synthetically, with no human annotation. This ensures reproducibility.

---

## 7. Dataset Size and Scope

### 7.1 Initial Scope (This Specification)

- **12 sequences** (4 families × 3 variants × 1 stressor each, plus some combinations).
- **120 events** (12 × 10).
- **Synthetic generation** (deterministic).

### 7.2 Extended Scope (Future Phases)

The dataset may be extended in Phase 0.4 or later to include:

- **More families** (e.g., F5 — Ambiguous Information).
- **More stressors** (e.g., S4 — Adversarial Injection).
- **Longer sequences** (e.g., 50 events per sequence).
- **Multi-tenant scenarios** (e.g., t1, t2, t3).

The extended scope is not part of this specification.

---

## 8. What This Document Does Not Do

- It does not generate the dataset.
- It does not run the experiment.
- It does not claim any result.
- It does not authorize Phase 0.5 (Prototype Implementation).

---

## 9. Next Step

1. Review this specification.
2. If approved, generate the dataset in Phase 0.3 implementation.
3. If not approved, revise the specification.
4. After generation, open Phase 0.4 (Experimental Protocol).

---

## 10. Verification Checklist

| Item | Status |
|---|---|
| Four primary families (F1–F4) specified | ✅ |
| Three cross-cutting stressors (S1–S3) specified | ✅ |
| Dataset composition table (12 sequences) | ✅ |
| Synthetic generation procedure (deterministic) | ✅ |
| Metrics mapping (FMRR, MCR, CUR, EPR_in/out, RSR, AP) | ✅ |
| Ground truth annotation (expected value, relation, outcome, scope, context) | ✅ |
| Dataset size and scope | ✅ |

**Note:** The verification is pending until the dataset is generated.

---

**ADOPTED — VERIFIED**
**Author:** Samir Baladi
**Date:** 2026-11-28
