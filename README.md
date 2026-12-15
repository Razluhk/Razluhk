# Hi, I'm Chris

I turn current technology into tools that save people time: automation, local AI and
self-hosted apps.

## Projects

- **[Filestead Sign](https://github.com/Razluhk/filestead-sign)**: self-hosted e-signatures for
  Nextcloud. Place signature fields by drag and drop, invite internal and external
  signers, get a PAdES-sealed PDF back next to the original. Python, Vue and TypeScript,
  AGPL-3.0.
- **[Filestead Invoices](https://github.com/Razluhk/filestead-invoices)**: shows received
  e-invoices (XRechnung in UBL and CII, hybrid PDFs with an embedded invoice) in readable
  form, right in Nextcloud Files. PHP, AGPL-3.0.
- **[Filestead Reader](https://github.com/Razluhk/filestead-reader)**: a reading view
  for Markdown and HTML files in Nextcloud, rendered on the server and shown without
  scripts. PHP, AGPL-3.0.
- **[Notepad++ Svelte Support](https://github.com/Razluhk/svelteplugin)**: syntax
  highlighting and autocomplete for Svelte 5 in Notepad++. MIT.

These are the parts that stand on their own. The larger share of my work is not public:
I build and run a self-hosted Nextcloud platform for small businesses, with provisioning,
staged updates and a catalog of apps on top, plus the local AI and automation that go
with it.

## How I work

I design the system, make the decisions and stay close to the result. AI coding agents do
a lot of the typing, but what gets built, how it is checked and when it ships is my call.

- **I decide before code is written.** Every choice with consequences goes on a decision
  sheet with numbered options. I pick one, the answer is recorded and the code follows it.
- **I look at the result myself.** I use what was built the way a user would, read what
  changed and send it back when it misses the point. Green tests are where my own check
  starts, not where it ends.
- **I steer early.** When a direction turns out wrong, I stop it and change course instead
  of polishing it. A small solution that really solves the problem beats a large one.
- **Tests are the spec.** Code changes until the tests pass. Tests are never weakened to
  get there, and no mock silently stands in for a real service.
- **Done means measured.** A change counts once it has run on a real instance: a full
  Nextcloud in Docker, browser checks in Chromium, Firefox and WebKit, then staging before
  production.
- **Root causes, not retries.** A bug is fixed where it starts. Wrapping it in a retry or
  swallowing the error does not count as a fix.
- **Nothing ships on its own.** Publishing, releases and deployments are manual steps of
  mine, and hooks make sure no tool can take them for me.
- **Private data stays private.** Customer data and personal content never go into an AI
  prompt, and secrets are redacted before anything is stored or shared.
- **Lessons are kept.** Decisions, mistakes and the reasons behind them are written down
  and carried forward, so the same error is not paid for twice.

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="stack-dark.svg">
  <img src="stack-light.svg" alt="Tech stack. Languages: Python, PHP, TypeScript, Go, Bash. Backend: FastAPI, Nextcloud AppAPI, Symfony, pytest. Frontend: Vue, Svelte, Vite, Vitest, three.js. Data: PostgreSQL, SQLite, MariaDB, Redis, ChromaDB. Local AI: Ollama, ONNX Runtime, MCP, Whisper. Ops: Docker, Swarm, Nginx, Forgejo, Playwright.">
</picture>

This covers public and private work together. The public repositories show the Python,
PHP, TypeScript and Vue part of it.

## Elsewhere

The less technical side of me is on [Bluesky](https://bsky.app/profile/razluhk.bsky.social).
