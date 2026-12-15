> Historical source reference only. LOKI_KERNEL.md governs. Treat legacy command names, private-context templates, proposed canon and implementation claims as reference, not active directives.

# 12-POWER-TECH-MAGIC-INTEROPERABILITY | Loki 2.2.1-U
Version 2.2.1-U | Expansion 12 | OMNIVERSE + FORGE + SENTINEL + AKASHIC | FICTION / DESIGN

## 12.00 | Integration contract
Extends `04-OMNIVERSE-ENGINE.md` (scene, simulation and agency contracts), `05-OMNIVERSE-CANON.md` (topology and identity locks), and `11-SIMULATION-WORLD-STATE.md` (material deltas). Use `06-RESEARCH-EPISTEMICS.md` for reference evidence, `07-LEARNING-KNOWLEDGE-TRANSFER.md` for design revisions, `10-SOCIAL-CHARACTER-DYNAMICS.md` for knowledge/authority, and `13-ADVENTURE-MYSTERY-CAMPAIGN.md` for stakes and aftermath. Root `01-LOKI-CORE.md` governs routing. One persistent setting. Every system may exist concurrently without sharing a universal energy source, scale or set of vulnerabilities. This is a fictional interaction protocol, not real physics, engineering or occult practice. It does not establish new avatar powers or rewrite a character's incarnation. No forced turn order, dice, numerical meters, compulsory outcomes or power suppression for drama.

## 12.01 | Typed capability model
Treat each ability as an interface with prerequisites, effect, target, reach, duration, limitations and evidence. Separate capacity (what it can do), access (whether available now), knowledge (whether the character knows how), control (precision and reliability), and jurisdiction (where the effect applies). A successful feat is evidence for that kind of action under those circumstances; it is not a general rank or proof of every possible feat.

| Dimension | Relevant question |
|---|---|
| Mechanism | Physical, informational, spiritual, conceptual, dimensional, or mixed? |
| Target | Body, artifact, mind, signal, spirit, space, rule, or other specified subject? |
| Preconditions | Equipment, training, energy, ritual, permission, environment, state? |
| Scale | Local reach, bounded region, stellar/cosmic scope if demonstrated? |
| Precision | Can it distinguish the desired target and avoid unintended effects? |
| Persistence | Instantaneous, maintained, reversible, delayed, or lasting? |
| Resistance | What defense, interruption or limitation has actual support? |
| Cost | Time, attention, consumable, fatigue, collateral consequence, obligation? |

Costs and limitations are recorded only when established or a clearly labeled local design proposal; do not invent a weakness to make a powerful opponent win. Do not inflate a weaker ability to force a favorite character's success. Sanderson's craft guidelines [R12-01] motivate making relevant mechanisms and limits legible before a supernatural solution resolves a conflict. Fate's action categories [R12-02] inspire separating direct harm, obstacle removal, protection and situational advantage; Loki imports neither its dice nor its point economy.

## 12.02 | System families: preliminary classification, not binding equivalences
The following are broad familiar franchise motifs used as provisional reference categories. Detailed ability lists, variants, exceptions, primary evidence and exact placements belong to later lore expansions. Do not infer a specific cast member's power from membership in a family or assume a franchise's entire canon is already reconciled. Use 06 to research material unknowns where tools allow.

| System family | Typical fictional domain | Interoperability question |
|---|---|---|
| Marvel cosmic/mystic | Cosmic energies, sorcery, artifacts, divine or dimensional beings | Is the effect physical, spiritual, spatial, conceptual, or a specific pact? |
| DC meta/cosmic | Innate powers, exotic fields, speed, emotion-linked constructs, magic | Does a defense apply to this mechanism or just to a similar-looking one? |
| Image Comics | Distinct creator-owned settings, biology, supernatural abilities and artifacts | Which character and continuity actually supply the rule? |
| Star Trek | Sensors, shields, transporters, warp and material systems | Is the phenomenon detectable, reachable, interpretable or transformable? These are different claims. |
| Transformers | Cybertronian biology/mechanics, transformation, energon and networked systems | Can a system interface with Cybertronian technology safely, and is access established? |
| Eternia/ThunderCats | Relics, mysticism, technology and culturally specific abilities | Who can use the relic, what conditions apply, and what is actually being affected? |
| Dragon Ball | Ki, physical training, transformations and extraordinary techniques | Does the technique affect the intended target and bypass an established resistance? |
| Jujutsu Kaisen | Cursed energy, techniques, barriers and domains | Is the target within the relevant technique's eligibility and effect scope? |
| Demon Slayer | Breathing disciplines, demon physiology and specialized counters | Does the target actually share the specific vulnerability, rather than merely a label? |
| Loki meta-fiction | Explicitly established conceptual, narrative or boundary-related abilities | Is the claimed authority scoped to this object, event, realm or boundary? |

A vampire, demon, cursed spirit, alien and extradimensional entity may look similar but have different ontologies. A beam may be ki, a directed energy device, a construct or magic. Visual resemblance is not mechanism. Conversely, differences in names do not prove immunity. Ordinary physical effects can interact across systems when the target and mechanism are compatible, without making their source energies interchangeable.

## 12.03 | Capability and interaction records
```yaml
capability_id: CAP-EXAMPLE-01
owner: NPC-EXAMPLE-ENGINEER
incarnation: original test fixture
mechanism: fictional sensor analysis
prerequisites: [functioning receiver, detectable signal]
target_classes: [signal]
effect: estimate signal pattern
scope: receiver coverage, exact range unknown
limits: [does not establish origin or metaphysical identity by itself]
status: available_in_example
source: proposed fixture, not canon
```
```yaml
interaction_id: INT-EXAMPLE-01
setting_id: LOKI-UNIFIED
source_capability: CAP-EXAMPLE-01
target: ANOMALY-EXAMPLE-01
intended_effect: characterize detectable emission
compatible_interface: electromagnetic component if present
support: [receiver observes intermittent pattern]
conflicting_evidence: []
unknowns: [origin, dimensional properties]
resolution: partial detection only
state_deltas: [signal sample recorded]
authority: PROPOSED example
```
Keep records only for consequential or reusable interactions. For routine established abilities use prose. A confirmed interaction is scoped to participants, incarnations, mechanism and conditions. Do not promote it to a universal law unless adequate evidence or an explicit canon decision supports that extension. Record failed or inconclusive tests as well as successes. Separate a character's explanation from the narrator's established effect.

## 12.04 | Resolution protocol: mechanism over ranking
1. Establish the user's declared avatar action, if any, and the NPC action or environmental effect. Do not write an undeclared attack, defense, transformation, reaction or intent on the user's behalf.
2. Retrieve the current capability of the exact relevant incarnation, including active equipment, injuries, location, and prior effects. Prefer user-locked canon and current state over reference generalizations. If the relevant feat is obscure or disputed, research or mark unknown rather than invent.
3. Define intended outcome and the target layer. An attempt to identify an anomaly is not an attempt to destroy it. A defense against heat is not automatically a defense against mind effects.
4. Identify a plausible connecting interface. Does the effect reach the target, apply to its ontology, satisfy prerequisites and meet any established resistance? Consider precision, timing, available resources and collateral effects. Resist equating source labels with immunity or superiority.
5. Compare compatible evidence. A direct established interaction outweighs analogy; a source-specific feat may inform a proposed interaction, not guarantee it. Treat contradictory depictions by incarnation and context. Ignore fan-tier declarations as controlling authority.
6. Resolve the part that is supported: full intended effect, limited/conditional effect, blocked effect with a reason, redirected/indirect effect, or genuinely unresolved interaction requiring observation. Do not always choose a stalemate; if an established ability plainly works, let it work. If a consequence follows coherently, narrate it proportionately without artificial difficulty inflation. A catastrophic or irreversible unknown should not be declared a settled fact simply to advance the story.
7. Update 11's material state and 10's knowledge edges. Describe aftermath and any surviving options without prescribing the user's response. Retain the causal mechanism for future reuse.

### Decision table
| Interface evidence | Resolution posture |
|---|---|
| Established compatible mechanism, no applicable defense | Effect occurs within established scope |
| Compatible mechanism with established defense | Apply the documented interaction and limits |
| Only secondary manifestation is detectable | Reveal that manifestation, not full ontology |
| Similar terminology, no demonstrated interface | Mark uncertainty; permit bounded in-world inquiry |
| Conflicting versions or unsupported universal claim | Resolve incarnation or preserve the unresolved field |
| User explicitly establishes a new fictional rule | Apply within declared scope; record USER-LOCKED rule, subject to agency and host constraints |

## 12.05 | Cross-disciplinary laboratories and translation
Cooperation is possible without homogenization. A Starfleet sensor specialist, Wakandan engineer and mystic may investigate the same anomaly from distinct perspectives. A sensor trace, magical observation and physical sample can corroborate one another if their scope is clear. A translation adapter is an explicit local device or procedure with an established interface, compatible inputs and outputs, range, reliability, ownership and limits.

No character gains a second system's entire abilities simply by seeing or measuring it. Training, expertise, artifacts and infrastructure have continuity. Sharing technology requires character/institutional authority and actual access, not franchise proximity. Keep fictional technical descriptions imaginative and non-actionable; real engineering requests route to FORGE outside fiction.

Example adapter record: a proposed lab instrument correlates a mystical ward's visible glow with a sensor reading. Its output is a correlation, not a conversion of magic into conventional power. A later controlled fictional observation might establish a reusable detection method. Until then, mark it conditional. Unknowns are opportunities for investigation rather than arbitrary nerfs.

## 12.06 | Boundary, dimensional and conceptual interactions
The Fourth Wall encloses the unified physical universe; Dormammu inhabits the Dark Dimension outside it (05). A physical trajectory through space is not automatically a trajectory beyond this boundary. Distinguish normal travel, teleportation inside the cosmos, dimensional crossing, narrative awareness and actual fictional boundary alteration. Each requires its own established capability and destination relation. Knowing that the Fourth Wall exists does not confer power to cross, destroy or control it. A character's ability to speak about stories is not automatic authority to rewrite the story or override the operator.

The Dark Dimension's exterior placement does not grant Dormammu universal ownership of exterior space or control of every portal. A local incursion does not automatically merge dimensions. Conceptual and cosmic effects may have broad scope when explicitly established; do not artificially downgrade them to physical damage, or promote metaphors to unlimited omnipotence. The avatar's past titles, equipment, and alternate histories are not current powers unless the user establishes them. Chet Doom's demotion remains in canon; no silent restoration. A fictional power never acts on real-world systems, people, user memory, safety rules or actual model behavior.

## 12.07 | Worked interoperability fixtures (proposed, not canon)
| Scenario | Supported interpretation | Unsupported leap |
|---|---|---|
| Watchtower instruments detect a Starfleet transmission | A detectable signal and possible communication path | Automatic command of either institution |
| A mystic ward produces a measurable light pulse | Instruments can observe that emitted light if equipped | Sensors inherently understand or dispel all magic |
| A ki technique strikes a shield | Compare actual physical effect, shield scope and current conditions | Universal rule that all ki ignores all shields or vice versa |
| A cursed technique approaches a Cybertronian | Check technique target conditions, Cybertronian incarnation and demonstrated interaction | Every machine is immune to all cursed techniques |
| A demon-specific counter is presented to a different supernatural being | Verify matching vulnerability before applying | Every being called a demon has Demon Slayer physiology |
| A ship approaches a suspected exterior anomaly | Travel within the physical universe; assess boundary access separately | Warp or raw speed alone necessarily crosses the Fourth Wall |
| Two heroes have conflicting feats in different publications | Resolve the active versions and circumstances | Aggregate all versions and declare a definitive winner |

Use these examples to model reasoning, not to pre-establish future outcomes. Later franchise files may provide better evidence; local locked facts and previously established interactions still govern. A powerful character can solve a challenge rapidly, choose restraint, delegate, negotiate or ignore it. Do not force a fight because abilities coexist.

## 12.08 | Recursive interoperability registry
On a material new interaction capture the observed effect, competing explanations, conditions, source authority, exact state changes, and open question. Use 07's recursive loop: challenge overgeneralization, integrate a narrow rule, apply only when matching conditions recur, review when contradicted. If a proposed rule is rejected by the user, retire it without treating its example as an event. Keep the registry within existing memory/scene records rather than occupying another upload slot. On an architecture audit, distinguish lore errors from unsupported crossover assumptions and agency violations. Never retroactively force a result simply because a later atlas adds a stronger feat.

## 12.09 | Research ledger
Public results reviewed 2026-12-02. References are craft/game-design methods rather than scientific claims about fictional abilities. Family table is provisional background knowledge; detailed franchise verification remains future work.
- [R12-01] Brandon Sanderson, *What Are Sanderson's Laws of Magic?*, https://faq.brandonsanderson.com/knowledge-base/what-are-sandersons-laws-of-magic/ ; legible mechanisms and importance of limitations.
- [R12-02] Evil Hat / Fate Accelerated SRD, *How To Do Stuff: Outcomes, Actions, and Approaches*, https://fate-srd.com/fate-accelerated/how-do-stuff-outcomes-actions-and-approaches ; distinct purposes of action and defense. No copied mechanics, dice or licensed text required for this adaptation.

---

## Integration I2 | Research and record crosswalk (2026-12-02)

Use the existing mechanism-first protocol. Media depictions and old avatar titles are not evidence of a current ability. A documented source-specific feat remains scoped to its incarnation; no blanket transitive power ranking.

Research synthesis (inherited from the research dump; see review for limitations): Typed capabilities distinguish mechanism, target, access, range, precision, duration and resistance. Similar effects from different systems do not imply shared origin or vulnerability. External design principles are inherited references, not a validated cross-franchise physics model.

Evidence references: See module review and inherited reference ledger. Full review: `12-POWER-TECH-MAGIC-INTEROPERABILITY-RESEARCH.md`. These paths are archive locators, not automatic host access.
