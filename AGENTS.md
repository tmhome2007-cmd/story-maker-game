# AGENTS.md: Story Maker Game (working title)

Read this whole file before doing anything. Then check **Current status** and continue from there.

## The project
A story game that runs locally, built around the owner's prompt kit, *Story Maker v39*. The player writes what their character does; a local AI narrates what happens in a persistent world.

The goal is stories that are actually good over many turns. If it gets there, it may be released free or sold.

Inspirations (for feel, not for copying): AI Dungeon (free-text interactive stories) and Pax Historia (an AI strategy game played on a map).

## About the owner
- First-year Applied Informatics student. Speaks to you in English.
- Builds this with Claude's free plan, so usage is limited. No Claude Code: you write the code, the owner runs it and reports back.

## How to work
- One small task per chat. Finish it so it runs before starting another.
- Minimal working code. No features or abstractions that the current phase does not need. Push back on scope creep, including the owner's.
- Ask for the current files before changing them. Never guess what is in them.
- Give complete changed files or exact replacements, plus how to run and test.
- Never say something works unless it was run.
- Git commit messages in Dutch.
- End every chat with a commit message and an updated **Current status** and **Decisions** section.

## Core design rule
**Code is the referee and the memory. The model is the writer.**

The kit is far too large to send to a local model each turn.

| Code does | Model does |
|---|---|
| Save characters, world, date, injuries, who knows what, full history | Narrate the scene |
| Roll dice, apply contest rules, advance the clock | Voice the characters |
| Pick which facts matter this turn | Suggest new facts, which code checks before saving |

Each turn: player input → code resolves the outcome → code builds a short context (core style rules, relevant characters, recent scene, outcome) → model writes → code saves.

## Agent design
One local model, different instructions per job. **Code is the boss:** it picks which files to load. No AI orchestrator.

- **Prompts:** a small core prompt plus one rule file per area (for example elements, combat).
- **World files:** built by the AI when a story starts (for example each element with what it can do, its limits and cost). The player approves them, code saves them, and later turns load only the relevant ones.
- **Writer:** narrates every turn.
- **Checker (optional):** runs only when an action needs judgement. Code first checks hard facts (does the character have the element, enough energy), then the checker judges, then the writer narrates.
- **Test in phase 1:** play the same 10 turns with writer only and with writer plus checker. Compare quality and waiting time. Keep the checker only if the difference is noticeable.

## Proposed tech (not yet confirmed by the owner)
- Local web app: Python (FastAPI) backend, plain HTML/CSS/JavaScript in the browser.
- SQLite for saves.
- A local model runner with an HTTP API (Ollama or LM Studio). Keep it swappable: all model calls go through one module.

## Phases
Do not start a phase until the one before it passes its test.

1. **Story test.** One original world, one main character, a few side characters, text box, save/load. *Test: after 30 turns, the owner wants to keep playing and facts stay consistent.*
2. **Game systems.** Dice and contests, clock, character memory, who knows what. *Test: outcomes and knowledge stay correct after reloading.*
3. **Interface.** Character sheets, journal, retry/undo, better look.
4. **Maps.** Start with places and links stored as data and drawn as a simple clickable map. The model never invents geography that code has not saved.
5. **Images.** Local image generation for characters and places, saved and reused. Optional in settings, because it competes with the text model for graphics memory.
6. **Release.** Installer, settings, licences of every model and library checked.

## Using the Story Maker kit
- The kit is the source for design and writing rules. It is not the program.
- Ask only for the file the task needs: `00_CORE.md` (core rules), `01` (setup and craft), `02` (world and characters), `03` (power and contests), `04` (saves), `05` (commands and names).
- Turn rules into code where possible; turn writing guidance into short prompts.
- Do not load `TESTS/`, `HISTORY/` or research files unless asked.

## Content and legal
- A public release uses only original worlds and characters. No DC or other franchises.
- No sexual content involving minors.

## Open questions
- Computer specs: graphics card, its memory (VRAM), and RAM?
- Which language should the stories be in?
- Is the proposed tech fine?

## Decisions
- Local models.
- `AGENTS.md` comes first, before any code.
- Split rule files and AI-built world files; code routes, no boss agent.

## Current status
- Idea stage. No code yet. Next: create the GitHub repository with `README.md` and this file.
- **After that:** answer the open questions, then pick 2–3 local models and compare the same opening scene, using a short prompt made from `00_CORE.md`.
