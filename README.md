# hummbl-caes

**CAES: Coordination, Autonomy, Evidence, Safety** -- HUMMBL's foundational safety framework for multi-agent AI systems.

## What This Is

CAES is the conceptual framework that governs how AI agents coordinate, how much autonomy they receive, what evidence standards they must meet, and what safety mechanisms constrain them. It is the *why* behind HUMMBL's governance runtime.

**Extraction status: DESIGN NEEDED** -- CAES exists as documented principles scattered across the archived founder-mode repository (kill_switch, circuit_breaker, bus_security, delegation_context; scavenge-only since archival). No unified module exists. This repo will formalize the framework and provide a reference implementation.

## The Four Pillars

### C -- Coordination
How agents communicate, share state, and avoid conflicts.
- Append-only message bus (hummbl-bus)
- Cognitive Ledger Protocol for shared memory (hummbl-clp)
- Contract-driven data shapes (hummbl-contracts)

### A -- Autonomy
How much freedom agents get, and how it's earned or revoked.
- Trust scoring and tier assignment (hummbl-crucible)
- Delegation tokens with chain depth enforcement
- Tempo modes (paired, supervised, autonomous)

### E -- Evidence
What standards agents must meet to justify their actions.
- MTSMU evidence tags (VERIFIED_LOCAL, INFERRED, UNVERIFIED)
- Receipts-first: agents post evidence before claiming completion
- Governance audit logs (append-only JSONL)

### S -- Safety
What mechanisms prevent harm and enable recovery.
- Kill switch (4 modes: DISENGAGED → EMERGENCY)
- Circuit breakers (CLOSED/HALF_OPEN/OPEN) on all external adapters
- Agent guardrails (scope limits, commit cadence, identity enforcement)
- Alignment monitoring (goal drift, reward hacking detection)

## How CAES Relates to Other HUMMBL Repos

```
CAES (framework)
├── C: hummbl-bus, hummbl-clp, hummbl-contracts
├── A: hummbl-crucible, hummbl-governance
├── E: hummbl-mtsmu, hummbl-assurance
└── S: hummbl-governance, hummbl-alignment, hummbl-adversarial
```

## Structure

```
docs/
  framework.md         # Complete CAES specification
  coordination.md      # Coordination pillar deep dive
  autonomy.md          # Autonomy pillar deep dive
  evidence.md          # Evidence pillar deep dive
  safety.md            # Safety pillar deep dive
  mapping.md           # How CAES maps to HUMMBL repos and modules
src/                   # Reference implementation (unified CAES runtime)
tests/
examples/
```

## License

MIT. See [LICENSE](LICENSE).
