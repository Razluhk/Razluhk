# Hi, I'm Razluhk

I build self-hosted software around Nextcloud: apps, automation and local AI that run on
your own hardware instead of someone else's cloud.

## Projects

- **[CertiSign](https://github.com/Razluhk/certisign)**: self-hosted e-signatures for
  Nextcloud. Place signature fields by drag and drop, invite internal and external
  signers, get a PAdES-sealed PDF back next to the original. Python, Vue and TypeScript,
  AGPL-3.0.
- **[E-Invoice Reader](https://github.com/Razluhk/erechnung-leser)**: shows received
  e-invoices (XRechnung in UBL and CII, hybrid PDFs with an embedded invoice) in readable
  form, right in Nextcloud Files. PHP, AGPL-3.0.
- **[Markdown and HTML Reader](https://github.com/Razluhk/html-viewer)**: a reading view
  for Markdown and HTML files in Nextcloud, rendered on the server and shown without
  scripts. PHP, AGPL-3.0.
- **[Notepad++ Svelte Support](https://github.com/Razluhk/svelteplugin)**: syntax
  highlighting and autocomplete for Svelte 5 in Notepad++. MIT.

Most of my daily work lives in private repositories: a bridge that turns your own GPU
hardware into an AI backend for Nextcloud, a recipe-style automation engine, a local
long-term memory for AI assistants with hybrid search, and a PII
detection pipeline for German business documents.

## How I work

- **Local first.** If it can run on one machine without a cloud call, it does.
- **With AI coding agents, every day.** I plan, decide and review; agents do much of the
  typing. That is why the commit counts are high.
- **Tests are the spec.** Code changes until the tests pass, the tests do not change to
  make the code pass.
- **Measured, not assumed.** A feature counts as done once it has run against a real
  instance.

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="stack-dark.svg">
  <img src="stack-light.svg" alt="Tech stack. Languages: Python, PHP, TypeScript, Go, Bash. Backend: FastAPI, Nextcloud AppAPI, Symfony, pytest, PHPUnit. Frontend: Vue, Svelte, Vite, three.js. Data: PostgreSQL, SQLite, MariaDB, Redis, ChromaDB. Local AI: Ollama, ONNX Runtime, MCP, Whisper. Ops: Docker, Swarm, Nginx, Forgejo, Playwright.">
</picture>
