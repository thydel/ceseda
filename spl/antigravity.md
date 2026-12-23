# Repository Overview — Antigravity

**TL;DR:** `thydel/ceseda` turns the French CESEDA legal code (2,498 LEGI
articles) into structured JSON enrichments and importable Anki CSV decks,
managed through a disciplined multi-agent workflow. All tasks registered in
[tasks.md](../tasks.md) through `deck-002-csv` and `meta-agents-001` are
complete, with the full 1,136-card tagged P2 deck available in
[out/ceseda-deck-002.csv](../out/ceseda-deck-002.csv).

## Agent & Context

- **Agent**: Antigravity (agentic AI coding assistant designed by Google
  DeepMind, running in a remote Linux environment).
- **Model**: Not exposed in the agent runtime context (no specific model
  identifier or version string is reported to the agent, and none is assumed).
- **Date**: 23 December 2026 (UTC: 2026-12-23T21:44Z / Europe/Paris:
  2026-12-23T22:44+01:00).
- **Inspected commit**: `9f9b397` on `main` (`Modularize agent instructions
  (meta-agents-001)`).

## Purpose

An experimental project to turn the French **CESEDA** (*Code de l'entrée et du
séjour des étrangers et du droit d'asile*) into practical **Anki flashcards**,
aimed primarily at volunteers supporting foreigners in mainland France (e.g.,
Cimade *permanences*). See [README.md](../README.md).

## Data & Deliverables (`out/`, `data/`)

- **Source corpus**: Extracted from DILA's open LEGI archives into
  [out/ceseda-text.json](../out/ceseda-text.json) (2,498 articles and annexes,
  cross-checked against the Légifrance PDF in
  [data/LEGITEXT000006070158.pdf](../data/LEGITEXT000006070158.pdf) and
  [out/LEGITEXT000006070158.txt](../out/LEGITEXT000006070158.txt)).
- **Enrichments** (merged into
  [out/ceseda-text+local.json](../out/ceseda-text+local.json), with reports in
  [md/](../md/)):
  - Deterministic/initial classifications:
    [out/type.json](../out/type.json),
    [out/territorialite.json](../out/territorialite.json), and
    [out/priorite.json](../out/priorite.json) (1,287 priority-2 articles).
  - LLM-generated summaries for all 2,498 articles:
    [out/resume.json](../out/resume.json).
  - **P2 scoring** (`importance`, `frequence`, `danger`) on the 1,136
    non-exclusively overseas (`outre_mer`) P2 articles, stored in
    [out/ceseda-text+local-p2.json](../out/ceseda-text+local-p2.json) and the
    lightweight projection [out/ceseda-p2.json](../out/ceseda-p2.json).
- **Anki decks**:
  - [out/ceseda-deck-002.csv](../out/ceseda-deck-002.csv) — **Complete P2
    deck** (1,136 cards), comma-separated HTML with clickable Légifrance links,
    no scores displayed, and hierarchical Anki tags (`Livre-...::Titre-...`,
    `législative` / `réglementaire`).
  - [out/ceseda-deck-001.csv](../out/ceseda-deck-001.csv) — Earlier
    experimental deck (211 cards from *Livre IV, Titre II*).

## Pipeline & Tooling (`src/`, `Makefile`, `tools/`)

- [Makefile](../Makefile): Orchestrates PDF-to-text, LEGI installation, link
  checking (`make check-links`), P2 lightweight projection (`make p2-light`),
  and deck exports (`make deck`, `make deck-csv`, `make deck-002-csv`).
- [src/](../src/): SQLite/LEGI extraction ([src/ceseda.sql](../src/ceseda.sql),
  [src/legi.mk](../src/legi.mk), [src/textualize.py](../src/textualize.py)),
  prompt specifications ([src/ceseda-prompt.yaml](../src/ceseda-prompt.yaml),
  [src/ceseda-p2-prompt.yaml](../src/ceseda-p2-prompt.yaml)), `jq` filters for
  projections and CSV exports, Python merge/validation scripts, and
  [src/check-links.py](../src/check-links.py).
- [tools/](../tools/): Helper Markdown utilities
  ([tools/bin/mdq](../tools/bin/mdq),
  [tools/src/md-section](../tools/src/md-section)) and notes on costs and
  dialogue ([tools/costs.md](../tools/costs.md),
  [tools/dialog.md](../tools/dialog.md)).

## Agent Workflow, Governance & Audit Trail

The repository uses a structured multi-agent workflow (across ChatGPT, Codex,
and the human maintainer):

- **Modular agent rules**: [AGENTS.md](../AGENTS.md) points to reusable modules
  in [agents/common/dialogue.md](../agents/common/dialogue.md),
  [agents/common/task.md](../agents/common/task.md),
  [agents/common/markdown.md](../agents/common/markdown.md), and
  project-specific rules in [agents/ceseda.md](../agents/ceseda.md). Includes
  explicit Git approval rules and idempotency/quota discipline.
- **Task tracking**: [tasks.md](../tasks.md) and individual task sheets in
  [tasks/](../tasks/) — all listed tasks (through `deck-002-csv` and
  `meta-agents-001`) are marked complete.
- **Dialogue & work logs**: [dialog.md](../dialog.md) (asynchronous
  proposal/approval loop), [chatgpt.md](../chatgpt.md) (current log plus
  archived [2026-12-19-chatgpt.md](../2026-12-19-chatgpt.md) and
  [2026-12-21-chatgpt.md](../2026-12-21-chatgpt.md)), and per-enrichment
  reports in [md/](../md/).
- **Batch artifacts**: [codex/](../codex/) stores per-task batch checkpoints,
  manifests, provenance, and reports for all summary and P2 scoring runs.

## Git State at Inspection

- Branch: `main`, clean working tree, synced with `origin/main` at `9f9b397`.
