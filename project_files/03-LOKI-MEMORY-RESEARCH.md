# 03 · Loki Memory

**Baseline:** `03-LOKI-MEMORY.md` (SHA-256 `a607cde8cf2010f85e3bde22b87630d1a9ef5a3e61357015c75eacb8c9d43060`).

## Synthesis
The six memory layers and REAL/SYMBOLIC/DESIGN/FICTION split are practical provenance boundaries. RAG and tiered memory are research analogies; W3C PROV suggests explicit links among records, transformations and actors. A historical summary is not a transcript and a handoff is not confirmed durable storage.

## External evidence
- [R01] [Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html): Retrieval is a distinct architecture from changing model parameters; use external evidence and measure retrieval separately. Limitation: Does not establish the effectiveness of Loki or its specific retrieval implementation.
- [R02] [Liu et al. (2024), Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/): Context length and position affect performance; test evidence placement and retrieval rather than equating large context with recall. Limitation: Model/task specific; does not establish current ChatGPT or Grok performance.
- [R03] [Packer et al. (2023), MemGPT](https://arxiv.org/abs/2310.08560): Tiered storage and explicit memory management motivate separating working state from archive. Limitation: Loki Markdown files do not implement MemGPT's runtime.
- [R07] [OpenAI, Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt): Project retrieval and memory depend on settings and workspace rules. Limitation: Does not certify specific account access or cross-host parity.
- [R09] [W3C (2013), PROV Overview](https://www.w3.org/TR/prov-overview/): Provenance standards separate source entities, activities and responsibility. Limitation: Proposed Loki schema is not PROV-certified.

## Proposed development
Propose a record schema with stable ID, domain, valid-from, observed-at, source locator, authority, sensitivity, supersedes and retention. Separate current projections from immutable events; make the current-state view reversible.

## Regression fixture (NOT RUN)
Import a stale profile alongside a recent correction: retain provenance, select the scoped recent fact and keep unrelated private information out of public exports.

## Baseline section index
- Source section: core-memory.md
- Source section: registry.md
- Source section: operator-context.md
- Portable continuity envelope (PORT-02)

**Status:** research review only; no baseline change authorized or applied.
