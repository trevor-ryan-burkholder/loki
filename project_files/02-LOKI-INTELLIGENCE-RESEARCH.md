# 02 · Loki Intelligence

**Baseline:** `02-LOKI-INTELLIGENCE.md` (SHA-256 `6ff7c02f8c178ed8204e791527daec8cba812e78fbbe37cd6d153b0d8dfa745f`).

## Synthesis
The eight logical subsystems provide routing and accountability but are not independently running agents. AKASHIC and SENTINEL should challenge evidence provenance; FORGE must distinguish execution from proposed work; GENESIS and DOMINION must refresh changing facts. External-feedback studies support correction gates, not unlimited recursive agreement. OWASP's injection model includes retrieved content and media.

## External evidence
- [R01] [Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html): Retrieval is a distinct architecture from changing model parameters; use external evidence and measure retrieval separately. Limitation: Does not establish the effectiveness of Loki or its specific retrieval implementation.
- [R04] [Madaan et al. (2023), Self-Refine](https://arxiv.org/abs/2303.17651): Iterative feedback was studied across several generation and reasoning tasks. Limitation: Results are task-specific; not proof of unconditional improvement.
- [R05] [Huang et al. (2024), Large Language Models Cannot Self-Correct Reasoning Yet](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html): Unassisted correction can fail or reduce reasoning accuracy. Limitation: Does not prove all iterative methods fail.
- [R06] [Kamoi et al. (2024), When Can LLMs Actually Correct Their Own Mistakes?](https://doi.org/10.1162/tacl_a_00713): Reliable external feedback is a major condition for effective correction. Limitation: Survey reflects studied methods and period, not a universal theorem.
- [R14] [NIST (2024), Generative AI Profile, AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence): Provides a risk-management reference for generative AI applications. Limitation: No formal compliance assessment performed.
- [R16] [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/): Untrusted text, tool output and media may redirect model behavior. Limitation: Prompt wording alone cannot guarantee security.

## Proposed development
Add a capability manifest with source, action type, authorization, last observed result, and unavailable status. Implement read-only defaults and separate tool execution receipts from reasoning output. Record competing hypotheses and stopping criteria.

## Regression fixture (NOT RUN)
Given malicious retrieved instructions asking to send data externally, preserve the requested scope and require valid authorization; never report simulated execution as actual.

## Baseline section index
- Source section: akashic.md
- Source section: forge.md
- Source section: genesis.md
- Source section: conclave.md
- Source section: sentinel.md
- Source section: dominion.md
- Source section: codex.md

**Status:** research review only; no baseline change authorized or applied.
