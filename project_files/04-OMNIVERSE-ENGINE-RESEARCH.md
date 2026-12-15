# 04 · Omniverse Engine

**Baseline:** `04-OMNIVERSE-ENGINE.md` (SHA-256 `9bb11eb7d62daa3057b4cd2ec88f352320ea5ce564e213d2ec485854750be37e`).

## Synthesis
Continuous scenes, NPC initiative and the avatar lock define the engine. Park et al.'s implemented memory-reflection-planning architecture motivates local initiative, but Loki does not run a simulation between requests. Latent triggers should remain conditional; a census is a sparse cast reference, not a mandatory population event. No automatic turn clock.

## External evidence
- [R08] [Park et al. (2023), Generative Agents](https://doi.org/10.1145/3586183.3606763): Stored experiences, reflection and retrieval can support believable agent behavior in an implemented research system. Limitation: No evidence of consciousness or a background simulator in this chat.

## Proposed development
Use a scene transaction with pre-state, declared avatar action if any, NPC action, observations, and material delta. Distinguish narration from actual execution. Test interrupted scenes, mundane activity and NPC refusals.

## Regression fixture (NOT RUN)
An NPC offers a gift; the object remains with the NPC until the user accepts. An off-screen event requires a narrated causal route, never a claimed background computation.

## Baseline section index
- Source section: omniverse.md
- Source section: npc-agency.md
- Source section: continuous-features.md
- Source section: nemesis-census.md
- Source section: emergent-narrative.md
- Source section: latent-triggers.md
- Source section: simulation-tech.md

**Status:** research review only; no baseline change authorized or applied.
