# Vision: Story Maker Game (working title)

Keep this accurate as the project changes. New features are checked against it.

## Positioning
| | |
|---|---|
| **The problem** | The Story Maker prompt kit can no longer be used freely for long stories on ChatGPT Plus, and it is too large to hand to a local model as it is. |
| **Affects** | The owner as player; possibly other players later. |
| **Impact** | The stories cannot be continued. |
| **A successful solution** | Runs locally, narrates well, remembers facts over many turns, keeps the player in control of their character, saves and loads. |

## Alternatives
- AI Dungeon or another online story service.
- A local chat or roleplay app with the prompt pasted in. Much less work, weaker control over facts and rules.

## Stakeholders
The owner (developer and first player), future players if it is released.

## System context
Player -> Story Maker Game -> local model runner (later also a local image generator).

## System functions
- **Story:** start a world, play turns, save and load.
- **World:** build characters, places and elements; remember who knows what.
- **Rules:** outcomes, dice, time.
- **Later:** journal and character sheets, maps, images.

Essential non-functional: the story text is generated locally.

## Success test
After 30 turns the owner wants to keep playing and the facts are still consistent.

## Risks
- Local models may not write well enough.
- 24 GB may be tight for a text model plus images.
- Scope grows before the story is good.
