# AGENTS.md: Story Maker Game (working title)

How an AI agent should work in this project. The "what and why" is in `VISION.md`.
Read both, then check **Current status**. If something is not written here or in the code, ask. Do not guess.

## Project
This system lets one player play a story on their own computer. The player writes what their character does, a local AI narrates the result, and the system remembers the world.
The goal is stories that stay good and consistent over many turns.

## Domain language
Use these terms everywhere, including in code (class, variable and table names).

| Term | Definition | Rules |
|---|---|---|
| Action | What the player says their character does | Can fail |
| Character | A person in the world | Has own goals; only knows what they learned |
| Checker | Optional model call that judges whether an action is possible | Runs after code checks hard facts |
| Element | A power in a world, such as water or ice | Has abilities, limits and a cost |
| Outcome | The result of an action | Decided before the Writer narrates it |
| Player | The person playing | |
| Player character | The character the Player controls | The AI never decides what they do, say or think |
| Rule file | Short instructions for one area, such as combat | Loaded only when needed |
| Story | One playthrough in one World | Can be saved and loaded |
| Turn | One Action and the narration that follows | |
| World | The setting of a Story: characters, places, Elements | Saved facts do not change without a cause in the Story |
| World file | Data describing part of a World | Proposed by AI, approved by the Player |
| Writer | The model call that narrates a Turn | |

## System context
The system communicates with:
- the **Player**, through a web browser
- a **local model runner** (Ollama; current model `gemma4:12b`), over an HTTP API
- later: a **local image generator**

## Architecture
**Code is the referee and the memory. The model is the writer.**

- Code saves facts, rolls dice, applies rules, advances time and picks which files to load. No AI orchestrator.
- One local model, different instructions per job (Writer, Checker).
- Target Turn: Action -> code checks facts -> Checker if needed -> Outcome -> Writer -> code saves.
- Built now: Action -> Writer -> code saves.
- Python (FastAPI), plain HTML/CSS/JavaScript, SQLite.
- All model calls go through one module (`model.py`), so the model or runner can be swapped.

## Files
| File | Contents |
|---|---|
| `app.py` | FastAPI routes: `GET /`, `GET /turns`, `POST /turn` |
| `model.py` | Ollama call, Writer prompt, sends the last 8 Turns |
| `db.py` | SQLite table `turn` in `story.db` (not in Git) |
| `static/index.html` | The whole front end |

## Development
Setup (once):

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Run (Ollama must be running):

    source .venv/bin/activate
    uvicorn app:app --reload

Then open http://127.0.0.1:8000.

New story (deletes the saved one): stop the server, then `rm story.db`.

Run tests: no automated tests yet.

The Player is also the developer: a second-year Applied Informatics student, using Claude's free plan without Claude Code. The AI writes code, the developer runs it and reports back.

## Conventions
- One small task per chat, finished and running before the next.
- Minimal working code. Push back on scope creep.
- Ask for the current files before changing them.
- Give complete changed files or exact replacements, with how to run and test.
- Never say something works unless it was run.
- Git commit messages in Dutch.
- End every chat with a commit message and updates to this file (status, decisions, commands, new terms).

## Important constraints
- The text model runs locally on a Mac: Apple M4, 24 GB unified memory, about 170 GB free disk.
- Stories are in English.
- A public release uses only original worlds and characters. No DC or other franchises.
- No sexual content involving minors.
- The *Story Maker v39* kit is the source for design and writing rules, not the program. Never send all of it to the model. Ask only for the file a task needs (`00_CORE.md`, `01`-`05`). Skip `TESTS/`, `HISTORY/` and research files.

## Decisions
- Split rule files and AI-built world files; code routes, no boss agent.
- Writer model: `gemma4:12b`, thinking off.
- Stack: FastAPI, plain HTML/CSS/JavaScript, SQLite.
- Project context follows the course approach: vision, glossary, AGENTS.md, then a first sprint.

## Current status
First sprint:
1. GitHub repository with `README.md`, `VISION.md` and this file. Done.
2. Model test. Done: about 12-14 s per turn (16-17 tokens/s).
3. Confirm the tech. Done.
4. Tracer bullet. Done: Action in the browser, narration, saved, reloaded after a restart.

Open problems:
- The model adds small details to the Player character.
- Attacks succeed with no chance of failure (code must decide Outcomes).

Current limits: one Story, Writer prompt and setting fixed in `model.py`, no saved world facts beyond the Turns.
