# Cost, licence, and free use

This page is the plain-language disclosure for people who want to use Loki.

## What this repository is

This repository contains MIT-licensed prompt, persona-kernel, and reference files. It is a text package you paste into an AI chat host.

It is not a standalone compiled companion application, not an installer, and not a hosted SaaS. Nothing in the Grok Project edition runs as its own app. The optional Python helper under `optional_reference_only/` is reference material; Grok does not run it.

The current kernel is named in [`project_files/VERSION.txt`](project_files/VERSION.txt). As of v10.6 that text lives in [`project_files/LOKI_KERNEL.md`](project_files/LOKI_KERNEL.md) and [`paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md`](paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md).

## Licence scope

The [`LICENSE`](LICENSE) file is the MIT License. MIT covers this repository's prompt, kernel, and reference materials: you may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of those files, subject to the MIT notice.

MIT does not cover third-party AI hosts, models, accounts, or APIs. Grok, ChatGPT, Claude, OpenRouter, local runtimes, and any other host keep their own terms. MIT also does not grant rights in third-party names, characters, or franchise material that the reference files mention; those remain with their owners.

## Cost disclosure

The files in this repository are free and MIT-licensed. There is no paid edition of Loki in this repo, and this project does not charge for the prompt or reference files.

Running Loki requires an external AI host or chat platform, such as Grok, ChatGPT, Claude, or a local/open-weights LLM. That host's own account tiers, usage quotas, rate limits, model access, or paid subscriptions may apply, depending on the host and the features you use. Examples of host features that can depend on plan or limits:

- Projects, custom GPTs, or saved custom instructions
- File uploads, including how many files a project will accept
- Message or token quotas
- API usage
- Access to a particular model

This repository does not set those host prices, and it does not verify that Grok Projects, file uploads, or a given model are available on a free account. Check the host's current terms before you rely on a paid or gated feature.

A local or open-weights model can avoid a hosted subscription. It still needs your own hardware, or another machine you are allowed to use, plus a runtime such as Ollama, LM Studio, or llama.cpp. This repository does not bundle a model.

## Usable free path

You can use Loki without buying a Loki licence, because the files themselves are free. The practical free path is to paste the kernel into a chat session you can already open.

1. Open [`paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md`](paste_into_instructions/LOKI_Grok_Project_Instructions_v10.6.md) (same text as [`project_files/LOKI_KERNEL.md`](project_files/LOKI_KERNEL.md)) and copy everything in it.
2. Paste that text into a chat on an AI host you can already use. If the host offers custom instructions or a system prompt, you can put the kernel there instead.
3. Say **"Wake up, Loki."**
4. If the host lets you attach or paste more files, add core reference files from [`project_files/`](project_files) as room and limits allow. The kernel alone is enough to start.

That paste-into-chat path works on a hosted chat if the host lets you send a long prompt, and on a local/open-weights model if you can run one. Host message quotas, context limits, and model access still apply.

### Fuller Grok Project setup

The original setup in [`START_HERE.txt`](START_HERE.txt) uses a Grok Project: paste the kernel into Instructions, then upload `project_files/`. That is a convenience path. Persistent Projects, large or many file uploads, and higher message quotas depend on the Grok account and plan. This repository does not claim those features are included on a free Grok account.

If Projects or uploads are unavailable or limited, use the paste-into-chat path above.

### What "free" means here

- Free: the Loki files in this repository.
- Depends on the host: the chat, model, Projects, uploads, quotas, and any subscription or API bill.
- Host free tiers: this repository does not claim that every Grok, ChatGPT, or Claude free tier includes Projects, uploads, or unlimited messages.
