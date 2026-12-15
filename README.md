# Hi, I'm Chris

I build tools that take tedious work off people's hands, using current technology where it
actually helps: automation, local AI and self-hosted apps that keep your data on your own
hardware.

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

These are the parts that stand on their own. The larger share of my work is not public:
I build and run a self-hosted Nextcloud platform for small businesses, with provisioning,
staged updates and a catalog of apps on top, plus the local AI and automation that go
with it.

## How I work

I write most code together with AI coding agents. That only works with rules that hold
when nobody is watching, so the rules are built into the setup instead of written into a
prompt.

- **I decide, agents type.** Every choice with consequences goes on a decision sheet with
  numbered options before any code is written. The answer is recorded and the code
  follows it.
- **Guardrails are hooks, not promises.** Tool and commit hooks stop an agent before it
  pushes, adds a remote or reaches into a fenced directory. An agent cannot ship anything:
  publishing is always a manual step of mine.
- **Private data stays out of the model.** Customer data and personal content never enter
  an AI context. Fenced paths are enforced, and secrets and personal data are redacted
  before anything is stored or shared.
- **Tests are the spec.** Code changes until the tests pass. Tests are never weakened to
  get there, and no mock silently stands in for a real service.
- **Done means measured.** A change counts once it has run on a real instance: a full
  Nextcloud in Docker, browser checks in Chromium, Firefox and WebKit, then staging before
  production.
- **Root causes, not retries.** A bug is fixed where it starts. Wrapping it in a retry or
  swallowing the error does not count as a fix.
- **Lessons are kept.** A local memory store carries decisions, mistakes and the reasons
  behind them from one session to the next, so the same error is not paid for twice.
- **Small jobs go to small models.** Bounded, fully planned tasks run on a self-hosted
  model and are accepted only with green tests. Judgement stays with the large model and
  with me.

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="stack-dark.svg">
  <img src="stack-light.svg" alt="Tech stack. Languages: Python, PHP, TypeScript, Go, Bash. Backend: FastAPI, Nextcloud AppAPI, Symfony, pytest, PHPUnit. Frontend: Vue, Svelte, Vite, three.js. Data: PostgreSQL, SQLite, MariaDB, Redis, ChromaDB. Local AI: Ollama, ONNX Runtime, MCP, Whisper. Ops: Docker, Swarm, Nginx, Forgejo, Playwright.">
</picture>
