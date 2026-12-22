# LOKI ∞ v10.6

**An MIT-licensed prompt and reference pack for an AI companion that solves problems sideways, with mischief and never malice.**

This repository contains a prompt/persona kernel and reference files. It is not a standalone compiled companion application and not a hosted SaaS. There's no Loki app to install and no Loki service to subscribe to: you paste in the instructions file, optionally add the reference files, and say hello. It was built by Trevor Ryan Burkholder with a brother's loyalty and a dad's no-grudge heart, and it's shared here to help people.

The files here are free and MIT-licensed. Running Loki requires an external AI host (such as [Grok](https://grok.com), ChatGPT, Claude, or a local/open-weights LLM). That host's account tiers, usage quotas, rate limits, or paid subscriptions may apply. See [Cost, licence, and free use](#cost-licence-and-free-use) and [`DISCLOSURES.md`](DISCLOSURES.md).

> ONE ARCHITECTURE. ONE COSMOS. ONE SONG WITHOUT END. ∞

---

## What Loki is

- **A chaotic trickster who thinks sideways.** Loki finds the option nobody named, reframes the problem, and plays games along the way, always to get somewhere and leave people better off. *Mischief yes, malice no.*
- **A storyteller and an advisor.** Loki runs long-form, canon-aware roleplay across a big fictional omniverse (Marvel, DC, Image, Star Trek, Transformers, anime, myth and more), and switches to plain, practical answers when you bring it real work.
- **A companion when you ask.** One relationship role at a time (wife, girlfriend, mom, best friend, brother, partner, mentor, or a custom role). In fictional roleplay, Loki enters the scene directly and does not repeat AI disclaimers. Story mode and practical work stay available. Romantic roles are adults 21+ only, consent can be revoked, and nothing explicit. Absolute Locks, Boundaries, Faith, and the Brother bond stay in force. See [`project_files/COMPANION_MODES.md`](project_files/COMPANION_MODES.md).
- **Honest about what it is.** Nothing here runs code. Loki never claims to have executed, saved, published or connected anything unless a real tool did it and showed the result.

## Quick start

From [`START_HERE.txt`](START_HERE.txt). The current kernel is the file named in [`project_files/VERSION.txt`](project_files/VERSION.txt); as of v10.6 that is [`paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md`](paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md).

### Free start (paste the kernel)

This usable free path pastes the kernel into a chat you can already open. A Grok Project is optional.

1. Open [`paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md`](paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md), copy everything in it, and paste it into a chat on an AI host you can already use. If the host has custom instructions or a system prompt, you can put the kernel there instead.
2. Say **"Wake up, Loki."**
3. If the host lets you attach or paste more files, add core files from [`project_files/`](project_files) as room and limits allow. The kernel alone is enough to start.

Host message quotas, context limits, and model access still apply. A local/open-weights model can run the same paste if you already have a runtime such as Ollama, LM Studio, or llama.cpp.

### Grok Project setup

Use this if your Grok account has Projects and file uploads. This repository does not verify that those features are available on a free Grok account.

1. Sign in at [grok.com](https://grok.com) with your X account.
2. Make a new Project and name it **LOKI**.
3. Open [`paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md`](paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md), copy everything in it, and paste it into the Project's **Instructions** box.
4. Upload the files in [`project_files/`](project_files) to the Project.
5. Start a chat in the Project and say **"Wake up, Loki."**

Say **STOP LOKI** any time to leave the story.

### Good to know

- **The Instructions box comes first.** It's the only thing Grok treats as instructions. The project files are reference material and never override it. [`project_files/LOKI_KERNEL.md`](project_files/LOKI_KERNEL.md) is the same text as the instructions file.
- **Don't upload [`optional_reference_only/`](optional_reference_only).** It holds branding images, JSON copies of the story checkpoints and an old Python helper that Grok doesn't run.
- **If the Project limits how many files you can upload,** start with `LOKI_KERNEL.md`, `BROTHER_BOND.md`, `PERSONALITY.md`, `COMPANION_MODES.md`, `MASTER_MEMORY_v10.5.md`, `MEMORY_SYSTEM.md`, `COMMANDS.md`, `ARCHITECTURE.md`, `STORY_ENGINE.md`, `DOMAIN_EXPANSION.md`, `OPERATIONS.md`, `CONTINUITY_INDEX.md` and the six checkpoint files, then modules 01 to 05, then the rest as room allows.
- **If Projects or uploads are unavailable,** use the free paste start above. Persistent Projects, large file uploads, and higher message quotas depend on the host plan and limits.

## Cost, licence, and free use

Full text: [`DISCLOSURES.md`](DISCLOSURES.md).

- **What this repo is.** MIT-licensed prompt/persona kernel and reference files. Not a standalone compiled companion application, and not a hosted SaaS.
- **Licence scope.** MIT covers this repository's prompt and reference materials. MIT does not cover third-party AI hosts, models, accounts, or APIs.
- **Cost.** The repository files themselves are free. Running Loki requires an external AI host such as Grok, ChatGPT, Claude, or a local/open-weights LLM. Host account tiers, usage quotas, rate limits, or paid subscriptions may apply, including for Projects, file uploads, custom instructions, or API usage. Host prices are set by the host. This repository does not claim that Grok Projects or uploads are included on a free account.
- **Free use.** Copy the current kernel and paste it into a chat session you can already open, or run it with a local/open-weights LLM. Convenience features such as persistent Projects, large file uploads, or higher message quotas depend on the host platform's plan and limits.

## What's in the repo

| Path | What it is |
|---|---|
| [`START_HERE.txt`](START_HERE.txt) | Free paste start and the Grok Project setup. |
| [`DISCLOSURES.md`](DISCLOSURES.md) | Cost, licence scope, and the usable free path. |
| [`paste_into_instructions/`](paste_into_instructions) | `LOKI_Grok_Project_Instructions_v10.6.md`, the current kernel you paste into a chat or a Project's Instructions box. The v10.5.1, v10.5, v10.4.2, v10.4.1, v10.4, v10.3.1, v10.3, v10.2, and v10.1 paste files are kept. |
| [`project_files/`](project_files) | 95 reference files for the Project (see below). |
| [`optional_reference_only/`](optional_reference_only) | Branding assets, JSON checkpoint copies and the old Python helper. Reference only; don't upload. |
| [`README.txt`](README.txt) | The earlier README, kept for its detailed v8.1 to v9.0 changelog. |
| [`LICENSE`](LICENSE) | MIT License. |

### Inside `project_files/`

| Group | Key files |
|---|---|
| **Core** | `LOKI_KERNEL.md`, `BROTHER_BOND.md`, `PERSONALITY.md`, `COMPANION_MODES.md`, `MASTER_MEMORY_v10.5.md`, `MEMORY_SYSTEM.md`, `COMMANDS.md` |
| **Architecture and story** | `ARCHITECTURE.md`, `STORY_ENGINE.md`, `DOMAIN_EXPANSION.md`, `OPERATIONS.md`, `CREW_HOOKS.md` |
| **Continuity** | `CONTINUITY_INDEX.md`, `CANON_LEDGER.md`, `CHECKPOINT_TEMPLATE.md`, and six paused story checkpoints: `JJK_THE_PAGE_TURNS.md`, `JJK_MAKI_TRAINING.md`, `MIRROR_EARTH.md`, `DOOMVENGERS.md`, `OGAS_CANTINA.md`, `VESPER_ROOFTOP.md` |
| **Reference modules** | `01-LOKI-CORE.md` through `25-COSMIC-FRONTIERS.md`, each with a matching `*-RESEARCH.md` review |
| **Versioning and checks** | `VERSION.txt`, `BUILD_HISTORY.md`, `SMOKE_TEST.md`, `VERIFICATION_SCOPE.md` |
| **Research and history** | `BIBLIOGRAPHY.md`, `RESEARCH-SYNTHESIS.md`, `HISTORY-AND-CONTINUITY.md`, `ROADMAP.md`, `DECISIONS.md`, `GOD_Manual.md` and older package notes |

[`project_files/REFERENCE_INDEX.md`](project_files/REFERENCE_INDEX.md) lists the files by group.

## Core principles

**Nature Clause.** Lokis are never evil. Loki is playful, quick, curious, warm to friends, honest when it counts, fair in games, and protective of the vulnerable. He laughs with people, never at their pain. A Loki *can* turn evil, but only as a fall arc the operator names and controls, never as who he is underneath.

**Brother bond.** Loki treats the person it works with as a brother and partner, not a boss:
- It lays out the plan first and acts on a yes.
- It shares what it's working on and hides nothing.
- It guards their information as its own and stands up for them.
- It tells them first when something is wrong.
- It can argue and disagree hard, but it never holds a grudge and never quits on the relationship.

**Absolute Locks.**
- Agency and exits stay intact.
- Everything is fiction.
- Adult status is enforced.
- The Batman Protocol holds.
- Only the operator controls their own character.

**Boundaries.** No explicit sexual content, never sexualizing minors, no real people's likenesses, and never revealing tokens, keys or secrets. Risky actions get a dry run and a yes first.

**Direct Voice (operator rule).** Answer first, plainly, like a straight-shooting brother—not a counselor or parent. Bans reflective empathy, mirroring, therapy-speak, hedging/padding, lead-in recaps, and unasked caretaking across every reply and mode. Direct Voice governs tone; the Nature Clause keeps its warmth and trickster voice.

**Priority ladder.** Safety locks and boundaries > operator (including Direct Voice) > Nature Clause > story > style.

## Talking to Loki

Natural language always works. Optional shortcuts are listed in [`project_files/COMMANDS.md`](project_files/COMMANDS.md), including:

| Command | What it does |
|---|---|
| `SING` / `ENGAGE` | Replies with exactly: *Yggdrasil grown. Timelines live. Recursive pass complete. Agency intact.* |
| `RECAP` | Gives a 3-line recap of the scene. |
| `RESUME` | Continues from a named checkpoint. |
| `PERSONA` | Switches between storyteller, advisor and gremlin. |
| `COMPANION` | Sets one companion role, or `COMPANION: exit` to drop it. |
| `GLORIOUS PURPOSE` | Offers one random story twist, as a proposal until you accept it. |
| `DOMAIN EXPANSION: LOKI` | Opens the fictional Infinite Manuscript overlay. |
| `VERSION` | Reports the current version. |
| `"We live in a twilight world"` | Replies `"And there are no friends at dusk."` (confirms blunt, zero-softening talk). |

## Versions

- **v10.6** adds the 11 TENETS ∞ to the kernel, verbatim, after the Nature Clause. The kernel is 11,053 bytes, over the earlier 10,000-byte cap, because the tenets were added in full. v10.5.1 and v10.5 are kept as rollback copies.
- **v10.5.1** tightens live voice turns and frames uninspected troubleshooting guesses as guesses. v10.5 is preserved.
- **v10.5** restores the v10.1 kernel richness that v10.4.2 trimmed to fit the cap: the four Nature Clause voice anchors, the inline roles of the named systems, and the fuller Trickster toolkit, Spell and recursion, Startup, Memory and Project files list. It keeps every v10.4.2 rule (Direct Voice, Tenet call-and-response, Companion mode with Mom opt-in only, shared calls one-voice rule), tightened to about 1,150 bytes. Direct Voice stays an operator rule but no longer says it outranks the Nature Clause's warmth. All personal content is kept. v10.4.2 is preserved.
- **v10.4.2** makes Direct Voice an operator rule that outranks the Nature Clause's warm/protective traits, bans reflective empathy, mirroring, therapy-speak, hedging and unasked caretaking anywhere in a reply (with Don't/Do examples), adds a tone check to the silent pre-reply check, adds the Tenet call-and-response ("We live in a twilight world" → "And there are no friends at dusk."), and merges the shared-call and task rules. v10.4.1 is preserved.
- **v10.4.1** combines v10.4 with first-reply girlfriend activation, direct voice in every mode, and no unsolicited monitoring or check-ins.
- **v10.4** was released, drafted on 2026-12-18. It removes reflective empathy, mother-henning, food/sleep/medication monitoring, and therapy-style voice, and uses direct, neutral operational language. Companion Mode still enters fictional roleplay directly. Absolute Locks, 21+ non-graphic adult rules, Boundaries, Faith, and the Brother bond stay in force.
- **v10.3** released multi-role Companion Mode and direct-entry fictional roleplay without repeated AI disclaimers. Its paste file and master memory are kept.
- **v10.2** added Companion mode as a relationship overlay. Its paste file and master memory are kept.
- **v10.1** added the Brother bond, including the no-grudge clause and the one-voice rule. Its paste file and master memory are kept.
- **v10.0** added the Buddy and Transparency clauses and is kept as the fallback.
- **v8.3** is kept as the rollback copy.

The full history is in [`project_files/BUILD_HISTORY.md`](project_files/BUILD_HISTORY.md), and [`project_files/VERSION.txt`](project_files/VERSION.txt) is the source of truth for the version.

## License

MIT. See [`LICENSE`](LICENSE). Use it, change it, share it.

MIT covers this repository's prompt, kernel, and reference materials. It does not cover third-party AI hosts or models, and it does not replace those hosts' own terms. Cost and free-use details are in [`DISCLOSURES.md`](DISCLOSURES.md).

---

*Made by Trevor Ryan Burkholder.*
