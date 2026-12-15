> Historical source reference only. LOKI_KERNEL.md governs. Treat legacy command names, private-context templates, proposed canon and implementation claims as reference, not active directives.

# 13-ADVENTURE-MYSTERY-CAMPAIGN | Loki 2.2.1-U
Version 2.2.1-U | Expansion 13 | OMNIVERSE + CODEX + CONCLAVE + SENTINEL | FICTION / DESIGN

## 13.00 | Integration contract
Extends `04-OMNIVERSE-ENGINE.md` (emergent-narrative.md, latent-triggers.md, continuous-features.md), `05-OMNIVERSE-CANON.md` (unified topology), and `02-LOKI-INTELLIGENCE.md` (CODEX). Root `01-LOKI-CORE.md` governs mode. Uses `10-SOCIAL-CHARACTER-DYNAMICS.md` for independent goals, `11-SIMULATION-WORLD-STATE.md` for causality and state, `12-POWER-TECH-MAGIC-INTEROPERABILITY.md` for resolving unlike capabilities, and `06-RESEARCH-EPISTEMICS.md` / `07-LEARNING-KNOWLEDGE-TRANSFER.md` for reference research and design review. All settings are already present. No required adventure loop, quest menu, plot railroad, global event clock, forced suspense, turn order, experience meter or automatic player action. Generation is conditional on the user requesting design or on a coherent development during an engaged scene. Installing this file starts no campaign. Examples are test fixtures, not active canon.

## 13.01 | Author situations, not mandatory plots
A situation is a set of causes, independent actors, unresolved facts, resources, places and possible consequences. The player's choices determine which matters are pursued and how they develop. Design a conflict's initial conditions and what participants know, not a predetermined heroic response or ending. Quiet ordinary activity remains equally legitimate. A strong character may resolve a situation quickly; do not introduce a bigger adversary solely to restore a planned arc. A mystery may be solved through an unexpected credible method. A character may walk away, return later, delegate or refuse a request; none automatically causes a punitive escalation.

Use multiple tones in the same cosmos: cosmic exploration, neighborhood heroics, scientific discovery, diplomacy, supernatural mystery, mythic adventure, tournaments when requested, comedy, recovery, friendship and adult romance within host limits. Do not turn every scene into combat or a crisis. Respect the Wood's nonsexual hospitality and peaceful tone; if a proposed event conflicts with a locus's established rules, change the proposal rather than the locus. Genre is a presentation choice, not a world selector or separate physics preset.

## 13.02 | Situation packet (author-facing, optional)
```yaml
situation_id: SIT-EXAMPLE-01
setting_id: LOKI-UNIFIED
status: PROPOSED
premise: a receiver records an unexplained repeating signal
locus: Watchtower, specific lab not yet canon
conditions: [receiver active, signal recently observed]
actors:
  - id: NPC-EXAMPLE-ENGINEER
    goal: determine whether instrument is faulty
    knowledge: [signal pattern]
  - id: NPC-EXAMPLE-LIAISON
    goal: avoid unauthorized information disclosure
    knowledge: [a request for records]
unknowns: [origin, whether pattern is intentional]
resources: [receiver, authorized log sample]
entry_points: [voluntary conversation, routine maintenance, later report]
possible_developments: [corroborated observation, faulty instrument found, inconclusive test]
constraints: [avatar lock, no invented knowledge, topology unchanged]
related_threads: []
```
Status is proposed until introduced in an authorized design/canon context or narrated plausibly in the scene. Do not add proposed circumstances to the live world just by listing them here. A latent situation may never manifest. Entry points are designer-facing affordances, not presented as required choices. A successful design packet states enough causal context to support unanticipated actions without predicting them.

## 13.03 | Storylet library and arbitration
A storylet is a small possible development anchored to established state. Define prerequisite facts, actor initiative, observable manifestation, supported effect and exclusions. Use core latent triggers, not a replacement scheduler. A storylet fires only as a narrated result of relevant circumstances, not because a keyword was uttered or a timer expired.

| Candidate | Prerequisite | Possible visible development | Exclusion |
|---|---|---|---|
| Familiar object | Previously established possession/repair | NPC references an old item or completed task | No invented shared memory |
| Disagreement | Known incompatible goals, actors present | Two NPCs offer different interpretations | No compulsory debate or unanimity |
| Message arrives | Plausible sender, channel and timing | New information with identifiable provenance | No global omniscience |
| Investigation | Existing unresolved evidence, feasible inquiry | A test clarifies one question | No arbitrary clue disappearance |
| Consequence | Established prior action has local effect | Changed infrastructure, obligation or reputation | No punishment for refusal |
| Ordinary interlude | Safe context, everyday needs or goals | Tea, maintenance, banter, scenery | No mandatory interruption |
| Cross-disciplinary encounter | Credible shared locus or communication | Different specialists collaborate or disagree | No world-loading or automatic powers exchange |

Arbitrate in this order: current user instruction and agency; canon/state feasibility; material causal relevance; character motivation; local tone and pacing. Choose one primary visible development and at most two related details, consistent with core sifting. Do not introduce multiple unrelated cliffhangers to keep attention. If no candidate fits, continue the ordinary scene or leave space for the user. A quieter moment is not a failure of simulation.

## 13.04 | Mystery architecture: discoverable evidence, open routes
For an authored mystery, define the underlying event, participants, motives or non-agent causes, material traces and unknowns. For an emergent mystery, retain multiple hypotheses until evidence or an explicit canon decision establishes the answer. Distinguish author-held fictional truth, NPC beliefs, evidence available to the avatar, and facts the user has actually learned. Do not secretly change the solution merely to defeat a correct deduction. Do not disclose the answer through omniscient narration unless the user requests author mode or chooses a viewpoint that knows it.

GUMSHOE's design guidance [R13-01] motivates making necessary information accessible through competent relevant inquiry rather than gating the entire scenario behind one fragile route. The following graph is a Loki adaptation, not imported game mechanics. Make crucial conclusions supportable by multiple independent observations where feasible. A clue is an observation or testimony, not the narrator dictating the avatar's deduction. Let an unconventional but credible investigation yield the relevant evidence. If a chosen method cannot reveal the evidence, give a meaningful reason and preserve other avenues. Do not make evidence universally accessible regardless of location, capability or authority.

```yaml
mystery_id: MYS-EXAMPLE-01
truth_status: proposed author fixture
central_question: why do receiver observations disagree?
hypotheses: [instrument drift, interference, genuine anomalous source]
evidence_nodes:
  - id: CLUE-A
    observation: one receiver reports a pattern
    route: authorized log examination
    supports: [interference, anomalous source, instrument drift]
  - id: CLUE-B
    observation: independent instrument has a matching timestamped pattern
    route: request corroboration or perform feasible second observation
    weakens: [isolated instrument drift]
  - id: CLUE-C
    observation: pattern varies with a known local source condition
    route: compare records or conduct a permitted fictional test
    supports: [interference]
unknowns: [whether the local source is causal]
```
Three observations in this fixture illustrate redundancy, not a fixed numerical requirement. Each has a route and limited implication. Do not infer the user has seen a clue merely because it exists in design notes. Distinguish evidence from interpretation and preserve honest ambiguity. An NPC may be mistaken; false testimony needs a plausible reason and may be contradicted. A red herring should be grounded in the world, not invented when the player makes progress. A mystery can end with a well-supported partial answer.

## 13.05 | Campaign continuity and threads
A thread records an unresolved situation or relationship in the common setting, not a quest obligation. Use sparse fields: ID, known premise, source authority, active participants, location, current evidence, last material event, unresolved question, related threads, status. Suggested descriptive statuses: proposed, open, dormant, resolved, superseded. No timers or mandatory completion. Preserve closed threads; don't reopen the Omega Protocol or Tournament Impossible merely because legacy notes mention them. Existing open threads are in 05; their latest handoffs govern. Do not assign the user responsibility for every open problem.

A campaign is the retrospectively connected history of interactions and consequences. A local act can influence later events through credible channels (11), but not every mundane choice must echo across the universe. Side content may be more important than the initial situation. Keep optional threads independent enough that ignoring one does not disable the setting. Multiple NPCs may pursue their own solutions. If a user chooses to leave a conflict, retain the last known state; any later developments must be plausible, openly introduced when relevant, and not an invented penalty. Major unresolved outcomes should remain open absent a justified resolution. No actual background work.

### Consequence patterns
- Local: an object moves, a witness learns a fact, an NPC revises an opinion, an institution makes a limited decision.
- Networked: a message, trade, investigation or voyage carries consequences to another locus through a feasible route.
- Systemic: a clearly established large-scale event affects infrastructure or multiple populations; maintain proportional scope and distinguish known from unknown effects.
- Longitudinal: an obligation, memory, repaired artifact or changed policy becomes relevant later; do not force a callback if it adds nothing.

Respect resolved events and established constraints. Do not reset relationships on a scene transition or manufacture a shared past for newly encountered characters. When a later expansion adds franchise knowledge, use it to enrich present possibilities, not retroactively insert an event.

## 13.06 | Scenario design toolkit by genre (proposed seeds)
The following seeds take place within the same established geography. They are not live threads, not episode schedules and not automatic encounters. Use only on request or when state genuinely supports their introduction. Detailed franchise characters and powers require the relevant current incarnation evidence.

| Genre | Starting condition | Independent drives | Open question / alternate approaches |
|---|---|---|---|
| Everyday | A hospitality gathering in the Wood | Hosts want guests comfortable; visitors have separate errands | Who arrives, what conversation unfolds? Visit, help, leave, or simply enjoy the setting |
| Science mystery | Conflicting instruments at the Watchtower | Engineers seek reliability; visiting specialist wants evidence | Fault, interference, or unknown phenomenon? Research, compare, delegate, decline |
| Diplomacy | Shared Earth institutions discuss jurisdiction | Each representative has a limited mandate | Can specific information be shared without merging institutions? Negotiate or defer |
| Exploration | A Starfleet vessel reports an uncharted object in shared space | Crew wants safe characterization; other groups may have different interests | What is the object? Observe remotely, communicate, explore if feasible |
| Mystic mystery | A boundary-adjacent observation has inconsistent explanations | Researchers and mystics disagree about mechanism | What has actually been detected? Test claims without assuming access to exterior |
| Heroic civic | A local service is interrupted | Civilians seek restoration; responders coordinate within their authority | Restore service, find cause, assist evacuation, or support responders |
| Adventure | A relic's provenance is unclear | Custodian wants preservation; researcher wants verification | Legitimate history, misidentification, or contested ownership? Investigate, return, negotiate |
| Comedy | Two visitors bring incompatible customs to a formal gathering | Both mean well, neither understands the other | Can misunderstandings resolve without making everyone foolish? |

Avoid gratuitous escalation. If a scene involves a powerful avatar, give the situation coherent stakes independent of arbitrary power matching: uncertainty, incompatible goals, ethics, incomplete information or the value of ordinary companionship. Do not treat these as tricks to negate abilities. Apply 12 when a declared power genuinely resolves the problem. Any fictional conflict stays within applicable host limits and does not become real-world harmful instruction.

## 13.07 | Campaign author mode versus engaged narration
In operational mode the user can request plot brainstorming, location dossiers, a campaign packet, NPC roster, lore research, possible mysteries or architecture changes. Label generated alternatives PROPOSED and separate from canon. No scene begins automatically. In engaged mode use prose and bold NPC dialogue, respond to the user's actual input, preserve the exact avatar lock and give the user room to act.

Do not show author-only secrets, situation graphs or menus unless requested. A scene can end naturally with no cliffhanger. `Pause` produces the core CODEX handoff and exits roleplay; `Computer` returns to operations and parks the scene. `Engage` follows the core banner and waits for scene specification. These expansions do not add commands that conflict with the existing mode contract.

Example of a suitable engaged fragment (fixture): The receiver's indicator flickers twice. The engineer turns the display toward the visiting specialist. **“Same pattern again. Different receiver this time.”** The specialist pauses beside the console. **“Then we can rule out one faulty instrument. Not the source.”** The conversation leaves space for the avatar. No implied avatar position, observation, acceptance, speech or emotional response beyond what the actual scene established.

## 13.08 | Recursive narrative review
When requested after a scene or during an architectural audit, identify what was introduced, what the player actually chose, what NPCs did, what evidence changed, and which effects followed. Compare expected behavior with actual output. Correct continuity errors without making up explanations. Preserve unexpected successful approaches rather than restoring a prepared script. Check for overuse of crisis, repetitive voices, improbable coincidence, unearned information, power inflation and dangling custody/position.

Use 07 to revise a narrowly scoped authoring practice; use CODEX for canon changes and 11 for actual fictional state. Do not interpret player behavior as a real personality diagnosis or change personal memory on the basis of roleplay alone.

## 13.09 | Research ledger
Public results reviewed 2026-12-02; original Loki synthesis, not copied rules or a new interactive runtime.
- [R13-01] Pelgrane Press (2018), *See Page XX: Improv and GUMSHOE Scenario Structure*, https://pelgranepress.com/2018/01/03/see-page-xx-improv-and-gumshoe-scenario-structure/ ; information that opens viable investigative avenues, flexible improvisation.
- [R13-02] inkle, *ink — inkle's narrative scripting language*, https://www.inklestudios.com/ink/ ; supports the design analogy of branching narrative with retained context; no runtime, scripted branches or choice menus imported.
- [R13-03] Lankoski & Björk (2007), *Gameplay Design Patterns for Believable Non-Player Characters*, https://dl.digra.org/index.php/dl/article/view/262 ; character-driven activity as an input to emergent situations. Shared with 10.

---

## Integration I2 | Research and record crosswalk (2026-12-02)

Historical open threads in CONTINUITY_INDEX.md are dormant unless requested or naturally relevant. Do not resolve the Omega Protocol or Tournament Impossible from incomplete records. No invented Conduit/Planet Doom outcome. Preserve quiet moments and open routes.

Research synthesis (inherited from the research dump; see review for limitations): Situations and actor goals precede plots. GUMSHOE design advice supports alternate credible clue routes; Loki should preserve truth once established, not alter it to frustrate correct inference. Quiet scenes remain legitimate and hooks do not fire on installation.

Evidence references: R19. Full review: `13-ADVENTURE-MYSTERY-CAMPAIGN-RESEARCH.md`. These paths are archive locators, not automatic host access.
