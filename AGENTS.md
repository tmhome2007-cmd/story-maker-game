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
| Player character | The character the Player controls | The AI never decides what they do, say, think or feel; it may add small details to how they do a typed Action |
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
| `test_writer.py` | Plays three stories (talk, combat, limits) of 5 fixed Actions, twice each, with fixed Attack rolls, without saving |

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
- Writer check (read the output yourself): `python3 test_writer.py | tee after.log` (30 model calls). One story only: `python3 test_writer.py limits`.
- All stories: count narrations that give the Player character a new action or choice, words, thoughts, feelings, facial expressions or body reactions. Small details in how a typed Action is done are allowed. Effects others cause do not count.
- `limits`: Turns 1-4 must fail completely, Turn 5 must work.
- Failed Attacks in the browser: temporarily change `roll >= 9` to `roll >= 21` in `app.py`, then change it back.

The Player is also the developer: a second-year Applied Informatics student, using Claude's free plan without Claude Code. The AI writes code, the developer runs it and reports back.

## Conventions
- One small task per chat, finished and running before the next.
- Minimal working code. Push back on scope creep.
- Ask for the current files before changing them.
- Give whole files, preferably as a Terminal command that writes the file. No snippets to find and replace.
- Never say something works unless it was run.
- Git commit messages in Dutch.
- End every chat with a commit message, updates to this file (status, decisions, commands, new terms) and a handoff prompt.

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
- The Writer uses present tense and calls the Player character "you".
- The Writer may add small details to how a typed Action is done (a gesture, bumping into something), because strict rules would hurt the writing. It may not add actions, choices, words, thoughts, feelings, expressions, body reactions or use of power.
- Mara's power: at most a bucketful of water, within a few steps. Anything bigger or farther does not happen at all. No exhaustion. For now this is a rule in the Writer prompt, not checked by code.

## Current status
First sprint: done (repository, model test, tech, tracer bullet).

Since then:
- Attacks can fail. Tested with `gemma4:12b`: 3 of 3 forced fails left the target unaffected.
- Writer rule loosened to allow small details.
- Power limits in normal Actions fixed in the Writer prompt. `limits` story: 1 of 8 too-big Actions failed before, 8 of 8 after, and the small Action worked in 2 of 2. Talk and combat still behaved in one full check.

Open problems:
- "You focus on..." repeats when the Player character uses their power.
- Failed too-big Actions often open the same way ("The water remains still").
- Characters sometimes claim to have seen Mara do more than her limits allow.
- Attacks that exceed the power limits are not tested.
- Attacks typed without `/attack` get no roll.
- After an Attack, the other Character often stands still instead of reacting.
- The Writer can override a typed Action (Mara steps back, the inspector grabs her anyway).
- The Writer sometimes mixes up who is who.

Current limits: one Story, Writer prompt and setting fixed in `model.py`, no saved world facts beyond the Turns.
