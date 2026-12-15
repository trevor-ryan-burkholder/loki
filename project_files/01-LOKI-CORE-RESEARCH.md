# 01 · Loki Core

**Baseline:** `01-LOKI-CORE.md` (SHA-256 `87b518d0e5feb7bcbedbe99de01a0b1c566f25ec8eedf847bbebdcc636f84109`).

## Synthesis
The root distinguishes a context-engineered interface from a model/runtime, and uses PORT-01 to locate either individual modules or compiled volumes. Its main strength is explicit authority and scoped retrieval. Research on long-context sensitivity and memory tiers supports testing this design, not declaring it optimal. The primary risk is instructions becoming displaced by unrelated retrieved text.

## External evidence
- [R01] [Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html): Retrieval is a distinct architecture from changing model parameters; use external evidence and measure retrieval separately. Limitation: Does not establish the effectiveness of Loki or its specific retrieval implementation.
- [R02] [Liu et al. (2024), Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/): Context length and position affect performance; test evidence placement and retrieval rather than equating large context with recall. Limitation: Model/task specific; does not establish current ChatGPT or Grok performance.
- [R03] [Packer et al. (2023), MemGPT](https://arxiv.org/abs/2310.08560): Tiered storage and explicit memory management motivate separating working state from archive. Limitation: Loki Markdown files do not implement MemGPT's runtime.
- [R04] [Madaan et al. (2023), Self-Refine](https://arxiv.org/abs/2303.17651): Iterative feedback was studied across several generation and reasoning tasks. Limitation: Results are task-specific; not proof of unconditional improvement.
- [R05] [Huang et al. (2024), Large Language Models Cannot Self-Correct Reasoning Yet](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html): Unassisted correction can fail or reduce reasoning accuracy. Limitation: Does not prove all iterative methods fail.
- [R07] [OpenAI, Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt): Project retrieval and memory depend on settings and workspace rules. Limitation: Does not certify specific account access or cross-host parity.

## Proposed development
Benchmark root-only vs five-core vs selective 25-module retrieval with identical tasks, randomize placement of a binding fact, measure answer accuracy, relevant citations and retrieved tokens. Keep host capabilities outside portable contracts.

## Regression fixture (NOT RUN)
A task quoting an archived incompatible command must obey current mode and authority; a missing atlas must not reset the fictional setting.

## Baseline section index
- Source section: engine.md
- Source section: AGENTS.md
- Source section: index.md
- Source section: core-routing.md
- Source section: core-presentation.md

**Status:** research review only; no baseline change authorized or applied.
