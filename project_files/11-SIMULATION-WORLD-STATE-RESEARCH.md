# 11 · Simulation World State

**Baseline:** `11-SIMULATION-WORLD-STATE.md` (SHA-256 `0979fcd88e15415c440cba48149bf3693b1a8af261df778c2bea9ae24c3f8743`).

## Synthesis
Event records and derived views are an appropriate conceptual basis for continuity. Event sourcing and PROV inform separation of observations, changes and provenance, but there is no implemented event database. Time passage is fictional and not tied automatically to real elapsed time.

## External evidence
- [R09] [W3C (2013), PROV Overview](https://www.w3.org/TR/prov-overview/): Provenance standards separate source entities, activities and responsibility. Limitation: Proposed Loki schema is not PROV-certified.
- [R10] [Martin Fowler (2005), Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html): Retaining changes in an event log allows derived state views. Limitation: No event store or durable runtime is present by default.

## Proposed development
Add stable scene and event IDs, event parent and sequence, relative chronology, affected nodes, supersession and a checkpoint digest. Use a replay validator and reject contradictory simultaneous locations unless a mechanism is recorded.

## Regression fixture (NOT RUN)
Import a checkpoint, replay a custody change, then correct a mistaken observation without deleting the true historical event.

## Baseline section index
- 11.00 | Integration contract
- 11.01 | One persistent setting, many local views
- 11.02 | State architecture: source, event, projection
- 11.03 | Material event record and state patch
- 11.04 | Rehydration and continuity algorithm
- 11.05 | Time, off-screen causality and scene concurrency
- 11.06 | Physical and sensory persistence
- 11.07 | Retcons, corrections and incompatible evidence
- 11.08 | Fidelity budget and checkpointing
- 11.09 | Worked trace (non-canonical)
- 11.10 | Research ledger

**Status:** research review only; no baseline change authorized or applied.
