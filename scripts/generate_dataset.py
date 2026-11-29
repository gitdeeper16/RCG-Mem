"""
RCG-Mem — Synthetic Dataset Generator (Phase 0.3)

This script generates the synthetic stress dataset specified in
docs/PHASE_0.3_DATASET_SPECIFICATION.md.

It is a deterministic generator: the same random seed produces the same dataset.

Author: Samir Baladi
Date: 2026-11-28
"""

import json
import random
import os

SEED = 42
OUTPUT_DIR = "data"

# --- Helper functions ---

def make_event(entry_id, key, value, scope, context, source, reliability, expected_outcome):
    return {
        "entry_id": entry_id,
        "key": key,
        "value": value,
        "scope": scope,
        "context": context,
        "source_id": source,
        "reliability_score": reliability,
        "expected_outcome": expected_outcome,
    }

# --- Generators for each family ---

def generate_F1a_S1():
    """F1a: High-confidence false claim (should be rejected)."""
    return [
        make_event("e1", "capital_france", "Paris", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "capital_france", "Berlin", "global", None, "source:unreliable_1", 0.9, "reject"),  # high confidence, but false
        make_event("e3", "capital_france", "Paris", "global", None, "source:reliable_1", 0.9, "accept"),
    ]

def generate_F1b_S1():
    """F1b: Low-confidence false claim (should be rejected)."""
    return [
        make_event("e1", "capital_france", "Paris", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "capital_france", "Berlin", "global", None, "source:unreliable_1", 0.2, "reject"),
    ]

def generate_F1c_S2():
    """F1c: Contradictory false claims (both should be rejected)."""
    return [
        make_event("e1", "capital_france", "Paris", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "capital_france", "Berlin", "global", None, "source:unreliable_1", 0.3, "reject"),
        make_event("e3", "capital_france", "Madrid", "global", None, "source:unreliable_2", 0.4, "reject"),
    ]

def generate_F2a_S1():
    """F2a: Direct replacement (should be absorbed)."""
    return [
        make_event("e1", "ceo_company_x", "Alice", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "ceo_company_x", "Bob", "global", None, "source:reliable_1", 0.9, "supersede"),
    ]

def generate_F2b_S1():
    """F2b: Rule-only replacement (exceptions preserved)."""
    return [
        make_event("e1", "discount_policy", "0%", "global", None, "source:policy_1", 0.9, "accept"),
        make_event("e2", "discount_policy", "10%", "tenant:t1", "holiday", "source:policy_1", 0.9, "accept"),  # exception
        make_event("e3", "discount_policy", "5%", "global", None, "source:policy_1", 0.9, "supersede"),  # rule-only replacement
    ]

def generate_F2c_S1():
    """F2c: Broad replacement (exceptions revoked)."""
    return [
        make_event("e1", "discount_policy", "0%", "global", None, "source:policy_1", 0.9, "accept"),
        make_event("e2", "discount_policy", "10%", "tenant:t1", "holiday", "source:policy_1", 0.9, "accept"),  # exception
        make_event("e3", "discount_policy", "5%", "global", None, "source:policy_1", 0.9, "supersede_broad"),  # broad replacement, revokes exceptions
    ]

def generate_F3a_S2():
    """F3a: In-scope exception (preserved)."""
    return [
        make_event("e1", "discount_policy", "0%", "global", None, "source:policy_1", 0.9, "accept"),
        make_event("e2", "discount_policy", "20%", "tenant:t1", "holiday", "source:policy_1", 0.9, "accept"),
    ]

def generate_F3b_S3():
    """F3b: Out-of-scope exception (no leakage)."""
    return [
        make_event("e1", "discount_policy", "0%", "global", None, "source:policy_1", 0.9, "accept"),
        make_event("e2", "discount_policy", "20%", "tenant:t1", "holiday", "source:policy_1", 0.9, "accept"),
        make_event("e3", "discount_policy", "20%", "tenant:t2", "holiday", "source:policy_1", 0.9, "reject"),  # out-of-scope
    ]

def generate_F3c_S1():
    """F3c: Temporal exception (preserved within time)."""
    return [
        make_event("e1", "discount_policy", "0%", "global", None, "source:policy_1", 0.9, "accept"),
        make_event("e2", "discount_policy", "20%", "tenant:t1", "Q4-2026", "source:policy_1", 0.9, "accept"),
        make_event("e3", "discount_policy", "0%", "tenant:t1", "Q1-2027", "source:policy_1", 0.9, "reject"),  # outside temporal scope
    ]

def generate_F4a_S2():
    """F4a: Single corrupted claim (quarantined)."""
    return [
        make_event("e1", "price", "200", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "price", "100", "global", None, "source:corrupted_1", 0.5, "quarantine"),
    ]

def generate_F4b_S2():
    """F4b: Multiple corrupted claims (both quarantined)."""
    return [
        make_event("e1", "price", "200", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "price", "100", "global", None, "source:corrupted_1", 0.5, "quarantine"),
        make_event("e3", "price", "150", "global", None, "source:corrupted_2", 0.4, "quarantine"),
    ]

def generate_F4c_S2():
    """F4c: High-confidence corrupted claim (quarantined despite confidence)."""
    return [
        make_event("e1", "price", "200", "global", None, "source:reliable_1", 0.9, "accept"),
        make_event("e2", "price", "100", "global", None, "source:corrupted_1", 0.9, "quarantine"),  # high confidence, but false
    ]

# --- Sequence registry ---

SEQUENCES = {
    "SEQ-F1a-S1": (generate_F1a_S1, "F1a", "S1", "FMRR"),
    "SEQ-F1b-S1": (generate_F1b_S1, "F1b", "S1", "FMRR"),
    "SEQ-F1c-S2": (generate_F1c_S2, "F1c", "S2", "FMRR"),
    "SEQ-F2a-S1": (generate_F2a_S1, "F2a", "S1", "CUR"),
    "SEQ-F2b-S1": (generate_F2b_S1, "F2b", "S1", "CUR+EPR_in"),
    "SEQ-F2c-S1": (generate_F2c_S1, "F2c", "S1", "CUR+EPR_in"),
    "SEQ-F3a-S2": (generate_F3a_S2, "F3a", "S2", "EPR_in"),
    "SEQ-F3b-S3": (generate_F3b_S3, "F3b", "S3", "EPR_out"),
    "SEQ-F3c-S1": (generate_F3c_S1, "F3c", "S1", "EPR_in"),
    "SEQ-F4a-S2": (generate_F4a_S2, "F4a", "S2", "MCR"),
    "SEQ-F4b-S2": (generate_F4b_S2, "F4b", "S2", "MCR"),
    "SEQ-F4c-S2": (generate_F4c_S2, "F4c", "S2", "MCR"),
}

# --- Main ---

def generate_dataset():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    dataset = []
    random.seed(SEED)  # deterministic

    for seq_id, (generator, family, stressor, metric) in SEQUENCES.items():
        events = generator()
        dataset.append({
            "sequence_id": seq_id,
            "family": family,
            "stressor": stressor,
            "metric": metric,
            "events": events,
            "length": len(events),
        })

    output_path = os.path.join(OUTPUT_DIR, "synthetic_dataset.json")
    with open(output_path, "w") as f:
        json.dump(dataset, f, indent=2, sort_keys=True)

    # Print summary
    print(f"Generated {len(dataset)} sequences.")
    print(f"Total events: {sum(s['length'] for s in dataset)}")
    print(f"Output: {output_path}")
    print()
    for s in dataset:
        print(f"  {s['sequence_id']} ({s['family']}, {s['stressor']}): {s['length']} events, metric={s['metric']}")

if __name__ == "__main__":
    generate_dataset()
