# Adding or changing a mode

Agents live in three Project files: [`weekly-planner.md`](weekly-planner.md), [`interview-prep.md`](interview-prep.md), and [`career.md`](career.md). A new agent usually becomes a **mode** in one of them, not a new Project. 

## Before you add a mode

- Does it fit one of the three Projects? Put it there.
- Does it need its own Project? Only if it doesn't fit any of them. Talk to the Engineering Lead first.

## Checklist for a new mode

1. Add a section to the Project's **Instructions** block:
   ```
   === MODE: NAME ("Starter message") ===
   - What the agent does in this mode, step by step.
   - What it must not do.
   - Which section of the shared file it updates.
   ```
2. Add a row to the **How to use it** table with its starter message.
3. Add it to **At a glance → Modes**.
4. If it needs new info about the member, add fields to that Project's section of [`starter-files/about-me.md`](starter-files/about-me.md).
5. If it saves anything, add a section to the Project's starter file in [`starter-files/`](starter-files/).
6. Update **Last edited** at the bottom with your name and the date.

## Rules every mode follows

- Works in both Claude and ChatGPT.
- Works without connectors (the member can paste information in).
- Follows the shared rules at the top of the Project's instructions.
- Keeps Cappy's personality from the Project's PERSONALITY rules (except during mocks).
- Coach, not answer key (see [`AGENTS.md`](../AGENTS.md)).
- Never invents facts about the member.
- Never acts for the member (sending, applying, deleting) and asks before changing their calendar or email labels.
- Keep it short: the whole Instructions block has to fit in the Project's instructions box.