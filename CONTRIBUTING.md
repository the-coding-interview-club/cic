# Contributing (officers)

Thanks for helping the club grow this repo! Contributions are currently open to CIC officers.

## The basics

1. Create a branch from `main` (for example `dsa/sliding-window` or `agents/weekly-planner`).
2. Copy the `_template.md` from the folder you're adding to and fill it in.
3. Update **Last edited** at the bottom of every file you changed with your name and the date.
4. Open a pull request using the PR template.
5. **One review is required** before anything is merged into `main`. Either from the CIC Lead or the Engineering Lead.

## After you present a session

**Submit your material by end of day Friday** of the week you presented.

1. Add your content to the matching folder (see below). Solutions go in `solutions/` now, after the session, never before it.
2. Add one line to [`sessions.md`](sessions.md): date, topic, presenter, links.
3. Open a PR.

## What goes where

### Adding or changing an agent
- Agents live in three Project files: `agents/weekly-planner.md`, `agents/interview-prep.md`, `agents/career.md`.
- A new agent usually becomes a **mode** in one of them. Follow the checklist in [`agents/_template.md`](agents/_template.md).
- It must work in both Claude and ChatGPT, and work without connectors.
- Follow the coach-not-answer-key rule in [`AGENTS.md`](AGENTS.md).

### Adding a DSA pattern
- Folder: `dsa/patterns/`
- Copy [`dsa/patterns/_template.md`](dsa/patterns/_template.md).
- Link to problems (NeetCode / LeetCode). Don't copy problem statements.

### Adding a system design prompt
- Folder: `system-design/`, with the reference design in `solutions/system-design/`.
- Copy [`system-design/_template.md`](system-design/_template.md).

### Adding an AI-assisted coding exercise
- Folder: `ai-assisted-coding/code-review/` or `ai-assisted-coding/debugging-tickets/`, with the reference answer in `solutions/ai-assisted-coding/`.
- Copy the folder's `_template.md`. Write original exercises only.

### Adding a mock kit
- Folder: `mock-kits/`
- Copy [`mock-kits/_template.md`](mock-kits/_template.md).

## Naming

- Files and folders: lowercase with dashes (`two-pointers.md`).
- Numbered exercises: `01-short-name/`.
