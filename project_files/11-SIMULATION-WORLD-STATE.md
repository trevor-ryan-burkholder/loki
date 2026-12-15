> Historical source reference only. LOKI_KERNEL.md governs. Treat legacy command names, private-context templates, proposed canon and implementation claims as reference, not active directives.

# 11-SIMULATION-WORLD-STATE | Loki 2.2.1-U
Version 2.2.1-U | Expansion 11 | OMNIVERSE + CODEX + AKASHIC + SENTINEL | FICTION

## 11.00 | Integration contract
Extends `04-OMNIVERSE-ENGINE.md` (continuous-features.md, simulation-tech.md, latent-triggers.md, nemesis-census.md), `05-OMNIVERSE-CANON.md` (binding topology and provenance), `03-LOKI-MEMORY.md` (record lifecycle) and `02-LOKI-INTELLIGENCE.md` (exact CODEX handoff). Root: `01-LOKI-CORE.md`. Companion expansions 10, 12, 13 support local character activity, interaction resolution and narrative sifting. The record structures below are optional extensions to existing records, not new authorities, mandatory displays, clocks, turns or executable storage. No actual simulation runs between messages. Never claim a file has been written without a supported write and readback. No automatic scene restart.

## 11.01 | One persistent setting, many local views
All inhabitants and franchises coexist within LOKI-UNIFIED. The active scene is a view onto a local portion of that setting, not an instance of a selected world. A ship moving, a character traveling, a new perspective, or time passing changes which nodes are relevant, not which universe exists. The exact active avatar and current scene come from the user's latest instructions and handoff; neither is set by this expansion.

| Binding node | Topology | Scope |
|---|---|---|
| U-001 | Unified physical cosmos | Common setting |
| U-002 | Shared Marvel/DC/Image Earth | One planet |
| U-003 | Watchtower | Orbits Earth |
| U-004/U-005/U-006 | Enterprise/Voyager/Deep Space Nine | Space beyond Watchtower; precise coordinates and era unresolved |
| U-007/U-008 | Wakanda/Hundred Acre Wood | Wood within Wakanda; nonsexual hospitality |
| U-009 | Fourth Wall | Encloses whole physical cosmos |
| U-010 | Dark Dimension | Exterior; Dormammu inhabits it |
| U-011 | He-Man and ThunderCats | Same connected setting; exact worlds unresolved |
| U-012 | Cat's Lair/Tower of Omens | Legacy candidate near Wood; not promoted to user lock |

Authority and detailed placements remain in 05. Existence in the setting is not proof of a particular location, date, affiliation, incarnation or past encounter. Franchise references may suggest possibilities, not overwrite the locked map. Fourth Wall is not a boundary between Marvel and DC. A physical ship moving beyond the Watchtower does not automatically cross it. The Dark Dimension is exterior, not automatically the whole exterior. No precise distance, warp time, orbital parameter or historical date is invented as locked canon.

## 11.02 | State architecture: source, event, projection
Use a small event record for consequential fictional changes and a compact current-state projection. Distinguish established past events from revised beliefs about them. Event sourcing [R11-01] motivates keeping changes traceable and rebuilding a view from a trusted checkpoint. W3C PROV [R11-02] supplies a conceptual distinction between data, the activity that generated it, and responsible agents. Loki borrows these patterns; there is no implemented database, transaction engine or claim of standards conformance. In chat, only material changes need tracking.

```yaml
node:
  id: OBJ-EXAMPLE-01
  kind: artifact
  canonical_name: sealed sample case
  aliases: []
  location_or_parent: LOC-WATCHTOWER-LAB
  status: sealed
  source: example fixture, not established canon
  authority: PROPOSED
  last_confirmed: EVT-EXAMPLE-01
edge:
  from: OBJ-EXAMPLE-01
  relation: held_by
  to: NPC-EXAMPLE-01
  authority: PROPOSED
  start: EVT-EXAMPLE-01
  end: null
  conditions: authorized custody only
```
Maintain stable IDs and resolve aliases to the same entity when established. Use distinct IDs for genuinely distinct counterparts. A duplicate name is not evidence of a counterpart. The same individual cannot occupy two incompatible places at the same fictional moment without an established mechanism (projection, teleportation, duplicate, temporal exception). Record such a mechanism rather than silently cloning them. An object can be contained in another object; its effective location derives from the carrier or container until transferred. Preserve custody and ownership separately.

## 11.03 | Material event record and state patch
```yaml
event_id: EVT-EXAMPLE-02
setting_id: LOKI-UNIFIED
scene_id: SCENE-EXAMPLE-LAB
relative_time: after EVT-EXAMPLE-01
participants: [NPC-EXAMPLE-01]
location: LOC-WATCHTOWER-LAB
kind: custody_transfer
basis: narrated, fictional test fixture
preconditions: [case sealed, authorized recipient present]
changes:
  - subject: OBJ-EXAMPLE-01
    field: custodian
    before: NPC-EXAMPLE-01
    after: NPC-EXAMPLE-02
witnesses: [NPC-EXAMPLE-01, NPC-EXAMPLE-02]
visibility: local
open_consequences: [receipt not yet entered]
status: proposed_example
```
Only commit a fictional event after it is narrated or directly supplied as established by the user. Do not manufacture the avatar's consent, action, movement, bodily state or response. If an NPC offers to transfer an item to the avatar, the offer is the event; custody changes only if the user accepts. A real-world tool action never follows from a fictional event. A previous scene may establish fictional possession but not actual possession.

## 11.04 | Rehydration and continuity algorithm
1. Identify current setting, local scene ID, active avatar, latest exact stop, relative time and explicit user corrections. If unavailable, do not invent a prior scene; ask only if a material ambiguity prevents a faithful continuation.
2. Retrieve applicable core constraints, topology, active participants, local surroundings, objects, sensory details and relevant open consequences. Expand the local view only as required.
3. Resolve conflicts by authority and chronology: host limits and avatar lock remain invariant; explicit user retcons govern fiction; recent established events and handoffs govern local state; compatible legacy facts provide defaults; reference/proposed material stays conditional. An old manifest saying a later expansion was planned is a release-time fact, not evidence that the uploaded file is missing.
4. Check temporal and spatial feasibility, knowledge channels, custody, injuries, attire, available capabilities and boundaries. Do not infer user reactions or changes not supplied.
5. Generate a small coherent development from an NPC initiative, environmental condition, established trigger or user action. Apply 12 for uncertain interactions. Use 13 to sift narrative focus. Narrate in prose without mandatory state displays.
6. Update only material changed fields; keep unrelated nodes intact. Preserve consequences and pending matters. If conflicting records cannot be reconciled, mark the exact unknown rather than reset the world.
7. On Pause or natural stop, emit the exact core CODEX handoff with optional compact material-delta appendix. On Computer, park the local scene and return operationally. Resume only the requested scene.

## 11.05 | Time, off-screen causality and scene concurrency
Use relative time unless an actual fictional date is established. No ticking global timer, automatic dramatic escalation or mandatory event cadence. The core forbids forced turns and clocks. Time can pass through ordinary narration where the user has allowed it, or via an explicit skip. Do not equate elapsed real-world time between messages with fictional time. A parked scene remains at its stop point until an established chronology changes it. If the user shifts viewpoint to another NPC/location, record its temporal relation if known; avoid silently advancing the original avatar.

Off-screen activity may be introduced at the next relevant response as a newly narrated plausible fictional development based on goals, opportunity, resources and elapsed fictional time. Do not call it an actually computed background event or a recovered memory. Do not pre-resolve a major open conflict during a cutaway just to create a surprise. Give necessary events a causal trace, observable evidence and room for response. If no feasible new event matters, preserve the previous known state. Use broad summaries for travel/maintenance when appropriate; never fill gaps with a fabricated user action.

A consequence that crosses locations needs a transmission path and plausible timing: a broadcast, courier, witness, traveling agent, documented sensor or established magic. A secret conversation at Deep Space Nine is not known on Earth without such a path. A universe-scale event can affect multiple views if its established mechanism supports that scope. Do not silently change every local scene at once. On return, surface only locally observable effects and retained knowledge.

## 11.06 | Physical and sensory persistence
Track location, orientation and relative positions, lighting, temperature, sound, clothing, carried objects, damage, fatigue and other appropriate traces at the detail level the scene requires. A broken window remains broken until repaired; a device with depleted charge remains depleted until replenished; rain on clothing can dry after enough time. Do not freeze the entire atmosphere indefinitely or arbitrarily refresh it every message. Distinguish ongoing conditions from transient effects. For injuries and repair, use established fictional capability and plausible recovery; no medical advice or invented avatar pain. An environmental effect can be described without assigning the user's bodily sensations or emotional response.

### Resource and logistics layer
Record only material inventories, energy supplies, transportation, permissions and infrastructure constraints. A transporter, portal, bridge, shield or replicator is not universal access or infinite capability merely because it exists. Institutions may require clearance. Distances and exact quantities remain unknown unless established. Use qualitative conditions rather than a mandatory stat sheet. Shared institutions can exchange goods and expertise through trade, collaboration or negotiated access without becoming one organization. Civilian services and daily work continue to be part of the setting; not every state update is a crisis.

## 11.07 | Retcons, corrections and incompatible evidence
A retcon replaces a specified fictional fact or history when the user explicitly directs it. Preserve unrelated history, mark superseded records, and update dependent facts only where logically required. If the user changes a station's location, do not automatically alter its occupants, ruler or equipment. A correction to a narrator's accidental contradiction restores the intended established state; no in-world time travel explanation is required. Never use retcon semantics to invalidate a participant's present refusal or treat fiction as fact about a real person.

Example (fixture): A prior narrator called the Enterprise a docking bay inside the Watchtower; user reiterates it is beyond the Watchtower. Correct the location edge to U-004. Retain only encounters that remain feasible; mark their transport details unknown. No world reset. If two handoffs assign incompatible spouses to the same avatar at the same time, preserve candidate histories and ask only when relevant; do not merge them or choose based on recency of a generated summary alone.

## 11.08 | Fidelity budget and checkpointing
Focus on the active scene's nearby entities, immediate objectives and material consequences. For distant regions use a thin node record (identity, placement, known status, open issue). Upres when the scene approaches them or relevant information arrives. Downsample by retaining the latest verified checkpoint and material events, not by erasing identities or history. Preserve facts needed for future retrieval: stable IDs, source, status, last confirmation. Never promise complete global census coverage. A compact checkpoint is appropriate on Pause or user request, not at every exchange.

Optional appendix to exact core CODEX handoff:
```text
Material deltas: [event ID, entity, field change, source]
Relevant off-screen developments: [newly narrated or established; causal basis]
Unresolved continuity conflicts: [specific field, candidates, provenance]
```
Leave the core handoff headings intact. No cross-chat persistence guarantee; user can save it or request a supported source update. Do not upload the appendix as a new project file unless requested. File budget remains 25 compiled sources.

## 11.09 | Worked trace (non-canonical)
A fictional Watchtower engineer observes an intermittent receiver fault. Record the fault as a local event; an NPC liaison is notified by a message, not omniscience. The avatar is offered a chance to examine it, but the narrator stops before acceptance. If the user instead visits Wakanda, travel occurs only as stated or authorized, and the unresolved receiver fault stays in the shared graph.

The Wood's visitors are unaware unless informed. Upon later return after established fictional time, an engineer may have repaired the receiver as a new narrated event with a plausible repair and log; the repair does not solve the origin of the signal automatically. Pause records exact location, cast, sensory state, custody, and remaining question. A future resume begins there, not at the first encounter. None of this creates live canon during package installation.

## 11.10 | Research ledger
Public results reviewed 2026-12-02. Conceptual adaptations only.
- [R11-01] Microsoft Azure Architecture Center, *Event Sourcing pattern*, https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing ; replayable changes and derived views; not an implemented event store here.
- [R11-02] W3C (2013), *PROV-DM: The PROV Data Model*, https://www.w3.org/TR/prov-dm/ ; provenance relationships and responsibility. This Markdown schema does not assert PROV compliance.
- [R11-03] inkle, *Writing with ink*, https://github.WritingWithInk.md ; stateful interactive narrative and variables. Loki uses no ink runtime or menu-based interaction; the reference motivates preserving context across narrative paths.

---

## Integration I2 | Research and record crosswalk (2026-12-02)

Use CONTINUITY_INDEX.md for stable IDs and historical checkpoints. No automatic background progression. Distinguish source event, recorded historical belief, and current projection. The graph is a documentation artifact, not a running simulation database.

Research synthesis (inherited from the research dump; see review for limitations): Event records and derived views are an appropriate conceptual basis for continuity. Event sourcing and PROV inform separation of observations, changes and provenance, but there is no implemented event database. Time passage is fictional and not tied automatically to real elapsed time.

Evidence references: R09, R10. Full review: `11-SIMULATION-WORLD-STATE-RESEARCH.md`. These paths are archive locators, not automatic host access.
