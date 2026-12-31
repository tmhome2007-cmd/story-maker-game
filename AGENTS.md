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
| Attack | An Action that starts with `/attack` | Code rolls its Outcome |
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
- Built now: Action -> Outcome (Attacks only) -> Writer -> code saves.
- Python (FastAPI), plain HTML/CSS/JavaScript, SQLite.
- All model calls go through one module (`model.py`), so the model or runner can be swapped.

## Files
| File | Contents |
|---|---|
| `app.py` | FastAPI routes (`GET /`, `GET /turns`, `POST /turn`) and `decide_outcome` |
| `model.py` | Ollama call, Writer prompt, sends the last 8 Turns and the Outcome |
| `db.py` | SQLite table `turn` in `story.db` (not in Git) |
| `static/index.html` | The whole front end |
| `test_writer.py` | Plays 5 fixed Actions as one story, twice, without saving |

## Development
Setup (once):

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Run (Ollama must be running):

    source .venv/bin/activate
    uvicorn app:app --reload

Then open http://127.0.0.1:8000.

New story (keeps the old one): stop the server, then `mv story.db story-old.db`. This overwrites an earlier `story-old.db`.

Run tests: no automated tests yet.
- Writer check (read the output yourself): `python3 test_writer.py | tee after.log`. Count narrations that add something the Player character does, says, thinks, feels or shows. Effects others cause do not count.
- Failed Attacks: temporarily change `roll >= 9` to `roll >= 21` in `app.py`, then change it back.

The Player is also the developer: a second-year Applied Informatics student, using Claude's free plan without Claude Code. The AI writes code, the developer runs it and reports back.

## Conventions
- One small task per chat, finished and running before the next.
- Minimal working code. Push back on scope creep.
- Ask for the current files before changing them.
- Give whole files, preferably as a Terminal command that writes the file. No snippets to find and replace.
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
- The Player marks Attacks with `/attack`. Code rolls a d20; 9 or higher succeeds. The Outcome is printed in the Terminal, not saved.
- The Writer uses present tense, calls the Player character "you", and is told to add nothing to what the Player typed, including use of their power.

## Current status
First sprint: done (repository, model test, tech, tracer bullet).

Since then:
- Attacks can fail. Tested with `gemma4:12b`: 3 of 3 forced fails left the target unaffected.
- Fewer additions to the Player character. `test_writer.py`: 7 of 10 narrations clean before, 9 of 10 after.

Open problems:
- In combat the Writer still adds gestures and focus ("a flick of your wrist"). Possible next step: a short reminder attached to the latest Action, not saved. `test_writer.py` has no combat Actions yet.
- In normal Actions the Writer ignores the limits of Mara's power.
- Attacks typed without `/attack` get no roll.
- After an Attack, the other Character mostly stands still instead of reacting.

Current limits: one Story, Writer prompt and setting fixed in `model.py`, no saved world facts beyond the Turns.
