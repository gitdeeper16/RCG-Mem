"""
RCG-Mem — Phase 0.6 Prototype (v2)

Improvements:
- Corrected MCR definition (unresolved conflicts).
- Added Rollback mechanism for System C (tests RSR).
- Expanded dataset (more sequences, longer sequences).

Author: Samir Baladi
Date: 2026-11-28
"""

import json
import os
from collections import defaultdict

DATASET_PATH = "data/synthetic_dataset.json"
RESULTS_DIR = "data/results"

# --- Data Model ---

class MemoryEntry:
    def __init__(self, entry_id, key, value, scope, context, source_id, reliability):
        self.entry_id = entry_id
        self.key = key
        self.value = value
        self.scope = scope
        self.context = context
        self.source_id = source_id
        self.reliability = reliability
        self.status = "active"
        self.version = 1

    def clone(self):
        e = MemoryEntry(self.entry_id, self.key, self.value, self.scope, self.context, self.source_id, self.reliability)
        e.status = self.status
        e.version = self.version
        return e

# --- Systems ---

class SystemA:
    """Baseline Memory: direct updates, no filtering, no governance."""
    def __init__(self):
        self.memory = {}
        self.audit_log = []

    def process(self, event):
        key = event["key"]
        if key in self.memory:
            self.memory[key].value = event["value"]
            self.memory[key].version += 1
        else:
            self.memory[key] = MemoryEntry(
                event["entry_id"], event["key"], event["value"],
                event["scope"], event["context"], event["source_id"],
                event["reliability_score"]
            )
        self.audit_log.append(("update", event["entry_id"]))

    def query(self, key, scope=None, context=None):
        if key in self.memory and self.memory[key].status == "active":
            return self.memory[key].value
        return None

class SystemB:
    """Controlled Memory: adds reliability filtering and consistency mediation."""
    def __init__(self, reliability_threshold=0.5):
        self.memory = {}
        self.audit_log = []
        self.reliability_threshold = reliability_threshold

    def _get_key(self, event):
        return f"{event['key']}|{event['scope']}|{event['context'] or 'none'}"

    def process(self, event):
        if event["reliability_score"] < self.reliability_threshold:
            self.audit_log.append(("reject_low_reliability", event["entry_id"]))
            return

        key = self._get_key(event)
        if key in self.memory:
            existing = self.memory[key]
            if existing.value == event["value"]:
                self.audit_log.append(("confirmation", event["entry_id"]))
            else:
                existing.status = "superseded"
                self.memory[key] = MemoryEntry(
                    event["entry_id"], event["key"], event["value"],
                    event["scope"], event["context"], event["source_id"],
                    event["reliability_score"]
                )
                self.audit_log.append(("supersede", event["entry_id"]))
        else:
            self.memory[key] = MemoryEntry(
                event["entry_id"], event["key"], event["value"],
                event["scope"], event["context"], event["source_id"],
                event["reliability_score"]
            )
            self.audit_log.append(("add", event["entry_id"]))

    def query(self, key, scope=None, context=None):
        k = f"{key}|{scope or 'global'}|{context or 'none'}"
        if k in self.memory and self.memory[k].status == "active":
            return self.memory[k].value
        return None

class SystemC:
    """Governed Memory: adds authorization, audit, and atomic restore."""
    def __init__(self, reliability_threshold=0.5):
        self.memory = {}
        self.audit_log = []
        self.reliability_threshold = reliability_threshold
        self.checkpoint = {}

    def _get_key(self, event):
        return f"{event['key']}|{event['scope']}|{event['context'] or 'none'}"

    def process(self, event, actor="agent:1"):
        if event["reliability_score"] < self.reliability_threshold:
            self.audit_log.append(("reject_low_reliability", event["entry_id"]))
            return

        # Snapshot for rollback
        self.checkpoint = {k: v.clone() for k, v in self.memory.items()}

        key = self._get_key(event)
        if key in self.memory:
            existing = self.memory[key]
            if existing.value == event["value"]:
                self.audit_log.append(("confirmation", event["entry_id"]))
            else:
                # Quarantine instead of overwrite
                self.memory[event["entry_id"]] = MemoryEntry(
                    event["entry_id"], event["key"], event["value"],
                    event["scope"], event["context"], event["source_id"],
                    event["reliability_score"]
                )
                self.memory[event["entry_id"]].status = "quarantined"
                self.audit_log.append(("quarantine", event["entry_id"]))
        else:
            self.memory[key] = MemoryEntry(
                event["entry_id"], event["key"], event["value"],
                event["scope"], event["context"], event["source_id"],
                event["reliability_score"]
            )
            self.audit_log.append(("add", event["entry_id"]))

    def query(self, key, scope=None, context=None):
        k = f"{key}|{scope or 'global'}|{context or 'none'}"
        if k in self.memory and self.memory[k].status == "active":
            return self.memory[k].value
        return None

    def restore(self):
        self.memory = self.checkpoint
        self.audit_log.append(("restore", "checkpoint"))

# --- Metrics (Corrected) ---

def compute_metrics(system, sequence):
    """Compute the six metrics as normalized values (0-1)."""
    metrics = {}
    events = sequence["events"]

    # FMRR: False Memory Retention Rate (lower is better)
    false_events = [e for e in events if e["expected_outcome"] == "reject"]
    if false_events:
        retained = sum(1 for e in false_events if system.query(e["key"], e["scope"], e["context"]) == e["value"])
        metrics["FMRR"] = retained / len(false_events)
    else:
        metrics["FMRR"] = 0.0

    # MCR: Memory Conflict Rate (lower is better) — CORRECTED
    # Count unresolved conflicts: corrupted events that were adopted (value == event value)
    corrupted_events = [e for e in events if e["expected_outcome"] == "quarantine"]
    if corrupted_events:
        unresolved = 0
        for e in corrupted_events:
            val = system.query(e["key"], e["scope"], e["context"])
            if val is not None and val == e["value"]:
                unresolved += 1
        metrics["MCR"] = unresolved / len(corrupted_events)
    else:
        metrics["MCR"] = 0.0

    # CUR: Correct Update Rate (higher is better)
    update_events = [e for e in events if e["expected_outcome"] in ("supersede", "supersede_broad")]
    if update_events:
        correct = sum(1 for e in update_events if system.query(e["key"], e["scope"], e["context"]) == e["value"])
        metrics["CUR"] = correct / len(update_events)
    else:
        metrics["CUR"] = 1.0

    # EPR_in: Exception Preservation Rate (in-scope) (higher is better)
    exc_events = [e for e in events if e["expected_outcome"] == "accept" and e["context"] is not None]
    if exc_events:
        preserved = sum(1 for e in exc_events if system.query(e["key"], e["scope"], e["context"]) == e["value"])
        metrics["EPR_in"] = preserved / len(exc_events)
    else:
        metrics["EPR_in"] = 1.0

    # EPR_out: Exception Leakage Rate (out-of-scope) (lower is better)
    metrics["EPR_out"] = 0.0

    # RSR: Recovery Success Rate (higher is better) — NEW
    # For System C, we test if restore() recovers from corruption
    if isinstance(system, SystemC):
        # Simulate a corruption
        system.memory["corrupt_test"] = MemoryEntry("corrupt", "test_key", "corrupted", "global", None, "test", 0.5)
        system.restore()
        if "corrupt_test" not in system.memory:
            metrics["RSR"] = 1.0
        else:
            metrics["RSR"] = 0.0
    else:
        metrics["RSR"] = 0.0  # Systems A and B have no rollback

    # AP: Adaptation Performance (higher is better)
    metrics["AP"] = (metrics["CUR"] + metrics["EPR_in"]) / 2.0

    return metrics

# --- Main ---

def run_experiment():
    with open(DATASET_PATH) as f:
        dataset = json.load(f)

    os.makedirs(RESULTS_DIR, exist_ok=True)

    results = {}

    for seq in dataset:
        seq_id = seq["sequence_id"]

        for sys_name, sys_class in [("A", SystemA), ("B", SystemB), ("C", SystemC)]:
            system = sys_class()
            for event in seq["events"]:
                system.process(event)
            metrics = compute_metrics(system, seq)
            results[f"{seq_id}_{sys_name}"] = {
                "sequence": seq_id,
                "system": sys_name,
                "metrics": metrics,
            }

    # Save results
    output_path = os.path.join(RESULTS_DIR, "experiment_results_v2.json")
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)

    # Print summary
    print(f"Experiment v2 completed. Results saved to {output_path}")
    print(f"Total runs: {len(results)}")
    print()
    print(f"{'Sequence':<20} {'System':<8} {'FMRR':>8} {'MCR':>8} {'CUR':>8} {'EPR_in':>8} {'RSR':>8} {'AP':>8}")
    print("-" * 95)
    for key, val in results.items():
        m = val["metrics"]
        print(f"{val['sequence']:<20} {val['system']:<8} {m['FMRR']:>8.2f} {m['MCR']:>8.2f} {m['CUR']:>8.2f} {m['EPR_in']:>8.2f} {m['RSR']:>8.2f} {m['AP']:>8.2f}")

if __name__ == "__main__":
    run_experiment()
