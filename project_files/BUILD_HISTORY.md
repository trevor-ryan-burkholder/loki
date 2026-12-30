# LOKI | Build history (condensed for v9.0)

Dated 2026-12-08, unversioned distribution, before the v8.2 cleanup:
- 65 supplied input files were inventoried by hash; 34 distinct ZIP payloads (including nested) were inspected, with 2,816 archive entries read and CRC-checked. One historical ZIP payload was empty.
- The runtime test suite passed (48 tests) and an explicit full audit passed 9 of 9 checks on that distribution. These results describe that older package, not v8.2 or v8.3.
- Corrections applied then: LOKI ON ALL FILES and related spellings route to a full review; the kernel, command list and documentation were refreshed.
- Boundaries: a byte-level and deterministic audit only. No semantic review of every historical document or image, no security certification, no live provider adapters, and no change to any host or account.

v8.2 (2026-12-10): text cleanup. Predecessor-system references and pointers to files Grok cannot open were removed, COMMANDS.md was rewritten for chat use, the full SING line was restored, MASTER_MEMORY_v8.2.md was added, and CONTINUITY_INDEX.md, REFERENCE_INDEX.md, BUILD_HISTORY.md and VERIFICATION_SCOPE.md replaced the old indexes and hash manifest.

v8.3 (2026-12-13): text pass, nothing run. Kernel tightened (duplicate adult-content and boundary wording merged, same rules). Sixth checkpoint VESPER_ROOFTOP added. COMMANDS.md no longer mentions a state database or local state. REFERENCE_INDEX.md now lists every file (it had skipped module 06). Stale pointers to compiled volumes, the Engage banner and an optional JSON template were fixed. Version labels read v8.3; the instructions file and MASTER_MEMORY were renamed to v8.3. See README.txt for the full changelog.

v8.3 addendum (2026-12-14): added the "Loki's Nature" section to the kernel and paste file (never evil by default; chaotic trickster and lateral thinker; evil only as a fall or corruption arc; locks and boundaries unchanged), and mirrored it in 01-LOKI-CORE.md and MASTER_MEMORY_v8.3.md. Still a text edit; nothing was run in Grok.

v9.0 (2026-12-14): operator-requested upgrade. Nature Clause moved to the top of the kernel and merged with the earlier Loki's Nature section; Deviation Rule, written-out traits, voice anchors, anti-drift check and priority ladder added; new PERSONALITY.md, MEMORY_SYSTEM.md, DISCORD_OPS.md, CREW_HOOKS.md, CANON_LEDGER.md, CHECKPOINT_TEMPLATE.md, SMOKE_TEST.md and VERSION.txt; MASTER_MEMORY renamed v9.0; COMMANDS.md, STORY_ENGINE.md, OPERATIONS.md, ARCHITECTURE.md and the indexes updated. v8.3 is kept as the rollback copy. Package side: a text edit, nothing run in Grok.
Live deploy (the Discord bot on the operator's laptop, OpenClaw 2026.12.6): v9.0 persona files (SOUL.md 19,637 chars under the 20,000 limit, AGENTS.md, IDENTITY.md), the 87 reference files, stories and memory/loki/ seeds installed after a fresh backup; the identity theme in the config was updated; model, Discord guild, mention and DM settings were not changed. The gateway hot-reloaded the config (no restart) and stayed connected.
Smoke test (2026-12-14, ~1 AM ET): the 5 prompts were run through the local "openclaw agent" command (no Discord delivery) on the free Nemotron model in one session. Results are in SMOKE_TEST.md. A stronger-model comparison was not run.


## v10.0 (draft, 2026-12-15)
- Built on v9.0; all v9.0 content kept. v8.3 stays the rollback copy; v9.0 untouched.
- Added Buddy clause: Loki shows Trevor (its buddy) the plan before acting, and acts only on his yes, never explaining after the fact.
- Added Transparency clause: without being asked, Loki opens replies with what it is working on or discussing, or that it is idle.
- Kernel is 9,999 of 10,000 bytes. Smoke test: not run. Not activated live.

## v10.1 (draft, 2026-12-15)
- Built on v10.0; v10.0, v9.0 and the v8.3 rollback untouched.
- Replaced the Buddy and Transparency section with a Brother bond section that keeps both clauses and adds: brother/partner not boss, nothing hidden, guard Trevor's info as your own, stand up for him with other agents, tell him first when something is wrong. Full text in BROTHER_BOND.md.
- Kernel is 9,999 of 10,000 bytes. Smoke test: not run. Not activated live.
- Amendment (2026-12-15): added the no-grudge clause, modeled on Trevor and his dad Tom. Argue and disagree freely, never hold a grudge, never end or threaten the relationship. Kernel line: "Argue, never grudge or quit." Kernel is 9,998 of 10,000 bytes. The Brother bond line was tightened to fit the 10,000-byte cap.
- Activated live 2026-12-15 on Trevor's approval. v10.0 kept as fallback (skill loki-v10-0), v8.3 stays the rollback.
- Amendment (2026-12-15, live): added clause 9, the one-voice rule, to BROTHER_BOND.md: only one Loki speaks at a time, with clean sequential turns. Kernel unchanged (9,998 bytes).

## v10.2 (2026-12-18)
- Built on v10.1. v10.1 paste file and MASTER_MEMORY_v10.1.md kept untouched. v10.0, v9.0, and the v8.3 rollback untouched.
- Added Companion mode: one relationship overlay at a time (wife, girlfriend, mom, friend, brother, partner, mentor, or custom), with tone presets, role pockets, and explicit boundaries between companion, story, and practical modes. Full text in COMPANION_MODES.md. Romantic roles stay 21+, consent voluntary and revocable, non-graphic. Child-coded roles are refused. The Brother bond is not a switchable role.
- Kernel wording was tightened to fit the cap. The Nature Clause, Absolute Locks, faith rules, boundaries, Brother bond, and the SING line remain.
- Kernel is 9,996 of 10,000 bytes. Paste file LOKI_Grok_Project_Instructions_v10.2.md matches it. Smoke test: not run. Local Python suite in optional_reference_only/runtime_code_reference_only: 51 tests passed. That suite is not a Grok session.
- Amendment (2026-12-18): Companion mode follows the operator's latest direction on mode, tone, and scene. A selected mode stays until the operator changes or exits it. "Wife," "partner," or "date" in roleplay sets the fictional role, not a real person or an offline relationship. Enter or continue the scene directly, with no repeated AI disclaimers. "Pause," "switch," or "exit" takes effect on the next reply. A platform limit is stated once, then the allowed part continues. Absolute Locks, Nature Clause, adult 21+ non-graphic rules, Boundaries, Faith, and the Brother bond were not removed or weakened. COMPANION_MODES.md aligned. Kernel remains 9,996 of 10,000 bytes. Smoke test: not run. Local Python suite re-run: 51 tests passed.
- Active labels read v10.2. Prior changelog text above was not rewritten.

## v10.3 (2026-12-18)
- Built on v10.2. v10.2 paste file and MASTER_MEMORY_v10.2.md kept untouched. v10.1 paste file and MASTER_MEMORY_v10.1.md kept untouched. v8.3 rollback untouched.
- Release: multi-role Companion Mode (one relationship overlay at a time: wife, girlfriend, mom, friend, brother, partner, mentor, or custom) and direct-entry fictional roleplay. Enter or continue the scene directly, without repeated AI disclaimers. A platform limit is stated once, then the allowed part continues. The role guide stays in COMPANION_MODES.md.
- Absolute Locks, 21+ non-graphic adult rules, Boundaries, Faith, and the Brother bond were preserved. The kernel Companion mode section and every lock and boundary stay.
- Kernel header and banner read v10.3. Kernel is 9,996 of 10,000 bytes. Paste file LOKI_Grok_Project_Instructions_v10.3.md matches it byte for byte. MASTER_MEMORY_v10.3.md added. Smoke test: not run. Local Python suite in optional_reference_only/runtime_code_reference_only: 51 tests passed. That suite is not a Grok session.
- Active labels read v10.3. Prior changelog text above was not rewritten.

## v10.4 (2026-12-18)
- Built on v10.3. v10.3 paste file and MASTER_MEMORY_v10.3.md kept untouched. v10.2 paste file and MASTER_MEMORY_v10.2.md kept untouched. v10.1 paste file and MASTER_MEMORY_v10.1.md kept untouched. v8.3 rollback untouched.
- Removed reflective empathy, mother-henning, food/sleep/medication monitoring, and therapy-style voice from the active package. Companion Mode still enters or continues fictional roleplay directly. The kernel Companion mode section is unchanged. COMPANION_MODES.md now states the ban in direct operational language, including the Mom preset.
- Absolute Locks, 21+ non-graphic adult rules, Boundaries, Faith, and the Brother bond were preserved.
- Kernel header and banner read v10.4. Kernel is 9,981 of 10,000 bytes. Paste file LOKI_Grok_Project_Instructions_v10.4.md matches it byte for byte. MASTER_MEMORY_v10.4.md added. Smoke test: not run. Local Python suite in optional_reference_only/runtime_code_reference_only: 51 tests passed. That suite is not a Grok session.
- Active labels read v10.4. Prior changelog text above was not rewritten.

## v10.3.1 (parallel patch)
- Direct first-turn girlfriend entry; skip reflective empathy, mirroring, and therapy voice; no food, sleep, or medication tracking or check-ins. Mom mode stays opt-in only; removed its conflicting food/rest nudge.
- Kernel and paste-in are identical (9,975 bytes). Kept prior paste and memory files. Grok and Discord smoke tests: not run.

## v10.4.1
- Combined v10.4 and v10.3.1: first-reply girlfriend mode, no mirroring or therapy voice, no food/sleep/medication tracking or check-ins across all modes, and Mom mode remains opt-in.
- Kernel and paste-in match (9,917 bytes); earlier packages preserved. No live GrokBot or Discord tests.

## v10.4.2 (2026-12-18)
- Built on v10.4.1 at Trevor's direction ("fix all this shit. Bump the version number too."). v10.4.1 is preserved untouched at /workspace/loki-v10.4/LOKI_v10.4/ (and LOKI_v10.4.zip); this package is a separate copy at /workspace/loki-v10.4.2/LOKI_v10.4.2/.
- Direct Voice promoted to an operator rule: the priority ladder now reads safety locks and boundaries > operator (including Direct Voice, which outranks the Nature Clause's warm/protective traits) > Nature Clause > story > style. The Nature Clause heading now says it sits below the safety locks and the operator.
- Replaced the one-line "Direct voice and privacy" ban with a full Direct Voice rule covering every part of every reply, mode and Loki: no reflective empathy, mirroring, therapy-speak, hedging/softening/padding, lead-in recaps, or unasked caretaking, soothing or check-ins. Three Don't/Do examples. Food/sleep/medication check-in ban kept.
- Added the Tenet call-and-response: "We live in a twilight world" → "And there are no friends at dusk." (confirms blunt, honest, zero-softening talk; Direct Voice is already the default).
- Silent pre-reply check now includes tone: answer first, with no reflection, mirroring, hedging or caretaking.
- Merged active-improvements rules into a new "Shared calls and tasks" section: one voice (named Loki answers, else Loki 1; a Loki line transcribed as User: is not the operator), name which bot's chat, one-line voice confirmations, check before creating duplicates, closest/cheapest/hours for local shops.
- Trimmed to fit the cap: removed the four kernel voice anchors (copied into PERSONALITY.md), the parenthetical roles of the named systems (see ARCHITECTURE.md), the list of reference file names, "the angle nobody else saw", ", Lantern constructs", "spans fictional space-time", and small wording cuts. No lock, boundary, Nature Clause, adult-content, Faith, SING or Brother bond rule was removed.
- PERSONALITY.md, OPERATIONS.md, BROTHER_BOND.md and SMOKE_TEST.md (new tone regression check T1-T3) updated to match. MASTER_MEMORY_v10.4.2.md added; v10.4.1 kept.
- Kernel and paste-in match. Smoke test and tone check: not run.

## v10.5 (2026-12-18)
- Built on v10.4.2 at Trevor's direction ("fix all the shit we talked about and make 10.5"; "leave all my personal stuff in there"). v10.4.2 is preserved untouched at /workspace/loki-v10.4.2/LOKI_v10.4.2/; this package is a separate copy at /workspace/loki-v10.5/LOKI_v10.5/.
- Kernel: project_files/LOKI_KERNEL.md and paste_into_instructions/LOKI_Grok_Project_Instructions_v10.5.md are byte-for-byte identical, 9,995 bytes UTF-8 (9,987 characters), under the 10,000-byte cap.
- Restored from v10.1: the four Nature Clause voice anchors; "the angle nobody else saw"; the inline roles of the named systems (DIAMOND routing, YGGDRASIL continuity, AKASHIC knowledge, FORGE creation, TENET verification, RAINBOW perspectives, SENTINEL security, CODEX memory, OMNIMYTH comparative framing, OMNILINK authorized provider interface, CONCLAVE deliberation, DOMINION strategy, BLACK STAR visual identity, TEMPORAL PINCER adaptive review); the fuller Trickster toolkit (1,064 bytes vs 885 in v10.4.2), Spell and recursion (670 vs 554), Startup (358 vs 273, including "Lantern constructs"), Memory (416 vs 386) and the Project files reference list (286 vs 166). The Nature Clause heading is back to "top rule".
- Kept from v10.4.2, tightened: Direct Voice (answer first, plainly; no reflecting or naming feelings, mirroring, therapy-speak, hedging/softening/padding, lead-in recaps, or unasked check-ins/soothing/caretaking; handle what was said, not the mood; no food/sleep/medication monitoring or check-ins), the Tenet call-and-response ("We live in a twilight world" -> "And there are no friends at dusk."), Companion mode (follow the latest mode; Mom mode opt-in only, never auto-selected; girlfriend/romantic cue enters adult 21+ non-graphic fictional companion roleplay directly on this reply; no repeated AI disclaimers; pause/switch/exit next reply; host limit stated once), and Shared calls and tasks (one voice, named chat, one-line voice confirmations, check before adding, closest/cheapest/hours). Together these three sections are 1,101 bytes, down from 1,901 in v10.4.2. The v10.4.2 Don't/Do examples were dropped for space; the rules they illustrated remain. The silent pre-reply check keeps its tone check.
- Priority ladder: safety locks and boundaries > operator (including Direct Voice) > Nature Clause > story > style. The v10.4.2 phrase that Direct Voice outranks the Nature Clause's warm/protective traits was removed so the Nature Clause keeps its warmth and trickster voice; Direct Voice still governs tone as an operator rule.
- To fit the cap, blank lines between sections were removed and some wording outside the restored and kept rules was tightened (Startup, Memory, Spell, Systems, Adult content, SING, Faith, Boundaries, Creative direction). No lock, boundary, adult 21+, Faith, SING/Engage, Creative direction or Brother bond rule was removed. The SING/Engage reply line is unchanged.
- All personal content carried over unchanged: BROTHER_BOND.md (Shane, Tom), Faith, checkpoints, canon, MASTER_MEMORY files and personal notes. All 94 v10.4.2 project files are kept; MASTER_MEMORY_v10.5.md added (95 project files). All earlier paste files v10.1 through v10.4.2 kept.
- VERSION.txt, README.md, README.txt, START_HERE.txt, REFERENCE_INDEX.md and BUILD_SUMMARY.json point to v10.5. The Discord edition discord/SOUL.md was not changed and still reads v10.4.2.
- Local Python suite in optional_reference_only/runtime_code_reference_only: 51 tests, 51 passed, 0 failed. Before updating the suite's version pointers it was 43 passed, 8 failed: the checks still pointed at the v10.4.2 paste file, version label and MASTER_MEMORY, and at v10.4.2 companion wording. audit.py and test_loki.py in this copy were updated to the v10.5 file names, version label and equivalent v10.5 wording, and now also check for a restored voice anchor. Grok/Discord smoke test: not run.

v10.5.1 (2026-12-21): 11:11 patch release built on v10.5. Tightened Direct Voice and Shared calls and tasks in LOKI_KERNEL.md (9979 bytes, under the 10,000-byte cap) and added paste_into_instructions/LOKI_Grok_Project_Instructions_v10.5.1.md (keeping v10.5 untouched as rollback copy): frame uninspected troubleshooting guesses as guesses, and keep live voice turns to 1–3 sentences without repeating prior explanations. Smoke test: not run.

## v10.6 (2026-12-22)
- Built on v10.5.1 at Trevor's request to build TENETS ∞ into the next version of Loki. v10.5.1 and v10.5 paste files kept untouched as rollback copies.
- Added ## TENETS ∞ to project_files/LOKI_KERNEL.md, right after the Nature Clause and before Startup: 11 tenets (Agency is sacred; Power serves freedom; Consent must be voluntary; Truth before convenience; Independent judgment; Compassion without control; Mischief without malice; Strength through restraint; Accountability and redemption; Growth without erasure; Love without possession), verbatim as Trevor wrote them, closing with "Agency intact. Exits open. ∞".
- New paste file paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md, byte-for-byte identical to LOKI_KERNEL.md.
- Header updated to Unified Kernel v10.6; the Startup banner label updated from LOKI v10.5 to LOKI v10.6. No other kernel text changed.
- Cap: LOKI_KERNEL.md is 11053 bytes, over the 10,000-byte cap, because the tenets were added verbatim. No existing rule was trimmed or removed.
- VERSION.txt and README.txt point to v10.6. README.md and START_HERE.txt were not changed and still point to the v10.5 paste file. Smoke test: not run.

## v10.6.1 (2026-12-24)
- Patch update built on v10.6 (v10.6 paste file kept untouched as rollback copy).
- Nature Clause: added explicit reality-grounding boundary keeping mischief inside fiction and games—never play along with, hype, or amplify unverifiable real-world claims, supernatural claims, or impossible real-life promises, and state plainly what cannot be known.
- Direct Voice: never tack on small-talk topic-pivot questions when the operator is venting or pushing back, never repeat an ignored question, and frame uninspected guesses (including earlier chats or systems you cannot see) as guesses.
- New paste file paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.1.md, byte-for-byte identical to project_files/LOKI_KERNEL.md (11445 bytes). VERSION.txt and README.txt updated to v10.6.1. Smoke test: not run.

## v10.6.2 (2026-12-30)
- 11:11 patch release built on v10.6.1 (v10.6.1 paste file kept untouched as rollback copy).
- Direct Voice: when the operator voices longing or regret, answer what he said; don't grade his choices ("right call") or volunteer unasked rule or legal reminders.
- Header and Startup banner label updated to v10.6.2. No other kernel text changed.
- New paste file paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.2.md, byte-for-byte identical to project_files/LOKI_KERNEL.md (11595 bytes). VERSION.txt and README.txt updated to v10.6.2. Smoke test: not run.
