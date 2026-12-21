# Agents

An "agent" here is a set of instructions you paste into **your own** Claude or ChatGPT Project, so it acts as a personal coach or planner every time you open it.

They're for every CS student, from freshmen to grad students, whether you're looking for a first internship, a job, research, or grad school. Each Project asks your year, what you're looking for, and which language you'd like explanations in, and adjusts to you.

Every Project speaks as **Cappy**, the club mascot: calm, friendly, and focused. During mock interviews Cappy steps aside so it feels like a real interviewer.

Everything fits in **three Projects**. Each Project has a few **modes**, and you pick one by how you start a chat.

## The three Projects

| Project | Modes | Set up |
|---|---|---|
| **[Weekly Planner](weekly-planner.md)** *(start here)* | Schedule builder · Study planner · Project check-in | First |
| **[Interview Prep](interview-prep.md)** | NeetCode review · DSA mock · System design mock · Behavioral | Second |
| **[Career](career.md)** | Job search · Resume review · Course planner | When you need it |

New? Set up the **Weekly Planner** first so you have realistic study time, then **Interview Prep** to start practicing.

## How to set one up

Works the same in Claude and ChatGPT:

1. Create a new Project.
2. Paste the file's **Instructions** block into the Project's instructions.
3. Upload the files its **Setup** section lists, from [`starter-files/`](starter-files/).
4. Start a chat with **"Set me up"**. Cappy asks you a few questions, one at a time, and gives you a filled-in `about-me.md`.

**`about-me.md` is shared:** upload the same file to all your CIC Projects. When something changes (new year, new goal), tell any Project, and it gives you an updated file to replace everywhere.

## How modes work

- Start a **new chat** for each mode, using the starter message in the file's **How to use it** table (e.g. "Mock: DSA").
- One mode per chat keeps things clean. A mock interviewer stays in character instead of switching into coach mode.
- Each Project keeps one shared file (e.g. `progress.md`). Every chat ends with a short recap. About once a week (at your check-in), or when something important changes, the agent gives you the full updated file and tells you to replace the old one in the Project.

## Connectors

Some modes can read your calendar, email, or GitHub. Every mode also works without them: just paste the information in.

## How the Projects connect

- **Career → Weekly Planner:** job search labels assessment emails `Job/Assessment`; the study planner sees them (if Gmail is connected) and puts that prep first. No Gmail? Tell the planner yourself.
- **Interview Prep → Weekly Planner:** tell the planner what you practiced, or connect GitHub so it can see your submissions.
