# 08 · Engineering Creation

**Baseline:** `08-ENGINEERING-CREATION.md` (SHA-256 `602b646782d38b08ef873fe577c219f3e9d41636b911e8de8c24d3aed7b302f0`).

## Synthesis
FORGE requires acceptance criteria, implementation evidence and review across UI, state, APIs, identity, data, operations and AI. NIST/OWASP provide external reference frameworks, not certification. Source drift in the supplied packages demonstrates why packaging checks must be reproducible.

## External evidence
- [R13] [Doshi & Hauser (2024), Generative AI enhances individual creativity but reduces the collective diversity of novel content](https://doi.org/10.1126/sciadv.adn5290): AI-assisted short stories can improve individual evaluations while reducing diversity across stories. Limitation: Not a guarantee for code, fiction quality, or every creative process.
- [R14] [NIST (2024), Generative AI Profile, AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence): Provides a risk-management reference for generative AI applications. Limitation: No formal compliance assessment performed.
- [R15] [OWASP ASVS overview](https://asvs.owasp.org/): Application security requirements can be tested rather than declared. Limitation: Not an ASVS audit of a deployed product.
- [R16] [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/): Untrusted text, tool output and media may redirect model behavior. Limitation: Prompt wording alone cannot guarantee security.

## Proposed development
Build from one canonical source tree with deterministic volume generation and manifest generation last. Add automated negative authorization tests, compile diff checks and readback of exported artifacts.

## Regression fixture (NOT RUN)
A generated test that never runs must remain NOT RUN. A ZIP can pass CRC while its SHA manifest fails; distinguish these checks.

## Baseline section index
- 08.00 | Integration contract
- 08.01 | Execution modes
- 08.02 | Engineering delivery pipeline
- 08.03 | Architecture decision and interface records
- 08.04 | Full-stack engineering review matrix
- 08.05 | Secure development and AI quality
- 08.06 | Verification ladder and review format
- 08.07 | Product and creative workflow
- 08.08 | Loki compiler and release example
- 08.09 | Research ledger and acceptance

**Status:** research review only; no baseline change authorized or applied.
