# Vision: Story Maker Game (working title)

Keep this accurate as the project changes. New features are checked against it.

## Origin
The game comes from the owner's *Story Maker* prompt kit, used with ChatGPT for long campaigns, including large DC ones. The kit grew to version 39 through feedback from play: rules for canon and background events, consequences, power, growth, planning and saving. It had eras, sagas, arcs, chapters, Player roadmaps, and every chapter saved word for word so the AI could look back. The game keeps those ideas, but lets code do the remembering and deciding that the prompt had to ask the AI to do.

## Positioning
| | |
|---|---|
| **The problem** | The Story Maker prompt kit can no longer be used freely for long stories on ChatGPT Plus, and it is too large to hand to a local model as it is. |
| **Affects** | The owner as player; possibly other players later. |
| **Impact** | The stories cannot be continued. |
| **A successful solution** | Runs locally, narrates well, works for any world and for large campaigns, remembers facts over many turns, keeps the player in control of their character, saves and loads. |

## Alternatives
- AI Dungeon or another online story service.
- A local chat or roleplay app with the prompt pasted in. Much less work, weaker control over facts and rules.

## Stakeholders
The owner (developer and first player), future players if it is released.

## System context
Player -> Story Maker Game -> local model runner (later also a local image generator).

## System functions
- **Story:** start a world, play turns, save and load, every turn kept word for word.
- **World:** build characters, places and elements; remember who knows what; events happen on their own clock.
- **Rules:** outcomes, dice, time.
- **Feedback:** the Player gives it, the game applies it to later writing and can export it.
- **Campaign structure:** eras, sagas, arcs, chapters and a Player roadmap.
- **Later:** journal and character sheets, maps, images.

Essential non-functional: the story text is generated locally.

## Success test
After 30 turns the owner wants to keep playing and the facts are still consistent.

## Risks
- Local models may not write well enough.
- 24 GB may be tight for a text model plus images.
- Scope grows before the story is good.
