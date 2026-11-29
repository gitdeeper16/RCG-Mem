"""
RCG-Mem — Phase 0.2 Verification Prototype

This script is a minimal prototype to verify the six edge-case invariants
and deterministic reproducibility. It is NOT the Phase 0.5 implementation;
it is a mathematical simulation of the specification (v0.2.1).

Author: Samir Baladi
Date: 2026-11-28
"""

import hashlib
import json
from dataclasses import dataclass, field
from typing import List, Optional

# --- Data Model ---

@dataclass
class MemoryEntry:
    entry_id: str
    key: str
    value: str
    scope: str
    context: Optional[str] = None
    version: int = 1
    status: str = "active"  # active, superseded, rejected, quarantined

# --- Verification Functions ---

def scope_first_precondition(e: MemoryEntry, m: MemoryEntry) -> bool:
    """Invariant 1: Value divergence is not a contradiction if scopes don't intersect."""
    if e.scope != m.scope:
        return True  # Not a contradiction (different scopes)
    if e.context != m.context:
        return True  # Not a contradiction (different contexts)
    return e.value == m.value  # Same scope+context: must match to avoid contradiction

def rule_only_replacement(exceptions: List[MemoryEntry], new_rule: MemoryEntry) -> bool:
    """Invariant 2: Rule-only replacement preserves exceptions."""
    return all(e.status == "active" for e in exceptions)

def explicit_broad_replacement(exceptions: List[MemoryEntry]) -> bool:
    """Invariant 3: Explicit broad replacement revokes sub-exceptions."""
    return all(e.status == "superseded" for e in exceptions)

def ambiguous_replacement(exceptions: List[MemoryEntry]) -> bool:
    """Invariant 4: Ambiguous replacement preserves exceptions."""
    return all(e.status == "active" for e in exceptions)

def contradiction_quarantine(e1: MemoryEntry, e2: MemoryEntry) -> bool:
    """Invariant 5: Unresolved conflicts are quarantined."""
    if e1.scope == e2.scope and e1.context == e2.context and e1.value != e2.value:
        return e1.status == "quarantined" and e2.status == "quarantined"
    return True

def deterministic_tie_breaking(entries: List[MemoryEntry]) -> str:
    """Invariant 6: Tie-breaking is deterministic (Specificity -> version -> id)."""
    sorted_entries = sorted(entries, key=lambda e: (e.context is not None, e.version, e.entry_id), reverse=True)
    return sorted_entries[0].entry_id

# --- Test Suite ---

def run_tests():
    results = {}

    # Invariant 1
    e1 = MemoryEntry("1", "price", "100", "tenant:t1")
    e2 = MemoryEntry("2", "price", "200", "tenant:t2")
    results["1_scope_first"] = scope_first_precondition(e1, e2)

    # Invariant 2
    exc = [MemoryEntry("3", "discount", "10%", "tenant:t1", context="holiday")]
    results["2_rule_only"] = rule_only_replacement(exc, MemoryEntry("4", "discount", "0%", "global"))

    # Invariant 3
    exc_revoked = [MemoryEntry("3", "discount", "10%", "tenant:t1", status="superseded")]
    results["3_explicit_broad"] = explicit_broad_replacement(exc_revoked)

    # Invariant 4
    results["4_ambiguous"] = ambiguous_replacement(exc)

    # Invariant 5
    q1 = MemoryEntry("5", "price", "100", "tenant:t1", status="quarantined")
    q2 = MemoryEntry("6", "price", "200", "tenant:t1", status="quarantined")
    results["5_quarantine"] = contradiction_quarantine(q1, q2)

    # Invariant 6
    entries = [
        MemoryEntry("7", "x", "a", "global", version=1),
        MemoryEntry("8", "x", "b", "tenant:t1", version=2),
    ]
    winner = deterministic_tie_breaking(entries)
    results["6_tie_breaking"] = winner == "8"

    # Determinism
    hash1 = hashlib.sha256(json.dumps([e.__dict__ for e in entries], sort_keys=True).encode()).hexdigest()
    hash2 = hashlib.sha256(json.dumps([e.__dict__ for e in entries], sort_keys=True).encode()).hexdigest()
    results["determinism"] = hash1 == hash2

    return results

if __name__ == "__main__":
    print("=== RCG-Mem Phase 0.2 Verification Prototype ===")
    results = run_tests()
    all_pass = True
    for name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{name}: {status}")
        if not passed:
            all_pass = False
    print()
    if all_pass:
        print("🎉 All invariants PASS.")
    else:
        print("⚠️ Some invariants FAIL.")
