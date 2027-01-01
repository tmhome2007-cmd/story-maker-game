# AGENTS.md: Story Maker Game (working title)

How an AI agent should work in this project. The "what and why" is in `VISION.md`.
Read both, then check **Current status**. If something is not written here or in the code, ask. Do not guess.

## Project
This system lets one player play a story on their own computer. The player writes what their character does, a local AI narrates the result, and the system remembers the world.
The goal is a general story maker for any world, including very large campaigns, with stories that stay good and consistent over many turns. No fixes that only work for one scene.

## Domain language
Use these terms everywhere, including in code (class, variable and table names).

| Term | Definition | Rules |
|---|---|---|
| Action | What the player says their character does | Can fail |
| Attack | An Action that starts with `/attack` | Code rolls its Outcome |
| Character | A person in the world | Has own goals; only knows what they learned |
| Checker | Optional model call that judges whether an action is possible | Runs after code checks hard facts |
| Element | A power in a world, such as water or ice | Has abilities, limits and a cost |
| Event | Something that happens in the World on its own clock | Can happen without the Player |
| Feedback | What the Player says about the writing or the game | Saved; what still applies is given to the Writer |
| Outcome | The result of an action | Decided before the Writer narrates it |
| Player | The person playing | |
| Player character | The character the Player controls | The AI never decides what they do, say, think or feel; it may add small details to how they do a typed Action |
| Rule file | Short instructions for the model (`rules/`) | Holds no world facts |
| Story | One playthrough in one World | Can be saved and loaded |
| Turn | One Action and the narration that follows | Saved word for word |
| World | The setting of a Story: characters, places, Elements | Saved facts do not change without a cause in the Story |
| World file | Data describing a World (`worlds/`) | Proposed by AI, approved by the Player |
| Writer | The model call that narrates a Turn | |

## System context
The system communicates with:
- the **Player**, through a web browser
- a **local model runner** (Ollama; current model `gemma4:12b`), over an HTTP API
- later: a **local image generator**

## Architecture
**Code is the referee and the memory. The model is the writer.**

- Code saves facts, rolls dice, applies rules, advances time and picks what to load. No AI orchestrator.
- One local model, different instructions per job (Writer, Checker).
- Target Turn: Action -> code checks facts -> Checker if needed -> Outcome -> Writer -> code saves.
- Built now: Action -> Outcome (Attacks only) -> Writer -> code saves.
- Python (FastAPI), plain HTML/CSS/JavaScript, SQLite.
- All model calls go through one module (`model.py`), so the model or runner can be swapped.

## Files
| File | Contents |
|---|---|
| `app.py` | FastAPI routes (`GET /`, `GET /turns`, `POST /turn`) and `decide_outcome` |
| `model.py` | Builds the prompt from rule file and World file, calls Ollama, sends the last 8 Turns and the Outcome, prints prompt size |
| `rules/writer.md` | General Writer rules; `{name}` becomes the Player character |
| `worlds/harbour.json` | Test World: player_character, setting, power, situation |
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
- Go step by step. Minimal working code. Push back on scope creep.
- Ask for the current files before changing them.
- Give whole files, preferably as a Terminal command that writes the file. No snippets to find and replace.
- Never say something works unless it was run.
- Git commit messages in Dutch.
- End every chat with a commit message, updates to this file and `VISION.md`, and a handoff prompt.

## Important constraints
- The text model runs locally on a Mac: Apple M4, 24 GB unified memory, about 170 GB free disk.
- Stories are in English.
- A public release uses only original worlds and characters. No DC or other franchises.
- No sexual content involving minors.
- The *Story Maker v39* kit is the source for design and writing rules, not the program. Never send all of it to the model.

## Decisions
- Split rule files and World files; code routes, no boss agent.
- Writer model: `gemma4:12b`, thinking off.
- Stack: FastAPI, plain HTML/CSS/JavaScript, SQLite.
- Project context follows the course approach: vision, glossary, AGENTS.md, then a first sprint.
- The Player marks Attacks with `/attack`. Code rolls a d20; 9 or higher succeeds. The Outcome is printed in the Terminal, not saved.
- The Writer uses present tense and calls the Player character "you".
- The Writer may add small details to how a typed Action is done. It may not add actions, choices, words, thoughts, feelings, expressions, body reactions or use of power.
- General rules go in `rules/`, world facts in `worlds/`. Power limits are world data; how to handle a limit is a general rule. Not yet checked by code.
- `NUM_CTX` is 16384. The MLX engine reportedly treats it as a hint only, and `ollama ps` shows 4096. Largest test prompt: about 1300 tokens.

## Lessons from the v39 kit
Studied: core, modules 01-05, release notes, V39 and V38 feedback maps. Not fully read: module 06, most libraries, older test reports, name blocklist. The original campaign feedback is not in the zip. The kit's behaviour tests were never run in real play.

| Rule | Goes in |
|---|---|
| The world has its own clock; Events happen without the Player | Code, World data |
| "Happened", "shown" and "known by a Character" are separate | Code |
| Each group or power has a starting status (exists, active, public) | World data, approved by the Player |
| Places keep dated changes; consequences return | Code, World data |
| Public reaction fits the setting | Rule file, World data |
| Returning characters keep history, voice and goals | Code loads, rule file |
| Experts act like experts | World data, rule file |
| Outcomes are decided before writing | Code |
| Growth needs evidence and stays | Code |
| A promised fight or climax happens on the page | Rule file |
| No repeated negotiations or setup scenes | Rule file, later code |
| A new adventure needs a cause that fits the story | Rule file |
| The Player approves big changes | Code |

Kit rules about archives, checksums, receipts and handoffs mostly make up for missing memory; SQLite replaces most of that.

## Roadmap
1. Separate story from code. **Done.**
2. Second World in another genre; choose which World to play.
3. Save characters, places and who knows what; load only what the scene needs.
   - Right after: Feedback (save it, give the Writer what still applies before each Turn, export it to improve the rules).
4. Clock and background Events.
5. Outcomes for any Action, using power levels from World data.
6. Long memory: summaries and finding old scenes again.
7. Build new Worlds at the start, including large canon timelines.
8. Story planning: eras, sagas, arcs, chapters (names can differ per campaign), Player roadmap, pacing.
- Later: maps and locally generated images.

## Current status
- First sprint done (repository, model test, tech, tracer bullet). Attacks can fail.
- Step 1 done and tested with `test_writer.py`: `limits` Turns 1-4 failed and Turn 5 worked in 2 of 2 runs, before and after.

Open problems:
- The Writer can override a typed Action (you step back, the inspector grabs you anyway).
- "You focus..." repeats when the Player character uses their power.
- Failed too-big Actions open the same way ("The water remains still").
- The Writer often picks the same name ("Silas").
- Characters sometimes claim to have seen more than the limits allow.
- Characters often stand still after an Attack.
- The Writer sometimes mixes up who is who.
- Attacks that exceed limits are not tested. Attacks without `/attack` get no roll.
- `static/index.html` still says "What does Mara do?".

Current limits: one Story, one World (fixed in `model.py`), no saved world facts beyond the Turns.
