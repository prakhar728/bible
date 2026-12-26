# Bible

![A wall of small pictures from the index](wall.png)

Know what you want to build, but not what the parts are called?

Type `/bible` and your idea in Claude Code. You get a calm canvas of the real terms, tools and references your idea needs. Each has a picture and a plain explanation. Put what you want in the cart, check out, and Claude builds from it.

You say "some way to spread out all the requests". It shows you **load balancer**.

## Install

```sh
git clone https://github.com/prakhar728/bible
mkdir -p ~/.claude/skills && cp -R bible/skills/bible ~/.claude/skills/
```

It needs Claude Code and a Claude account. Your canvas is a private Claude page, so your picks are stored there. Your final plan is saved in your project as `BIBLE.md`.

## The index

`index/` holds the shared cards: 9,754 of them in 295 topics, from game feel and fonts to databases and sewing patterns. The skill downloads it once a day and searches it on your own computer, so nobody sees what you looked for.

- `cards/`: one small file per card. Every card is a real thing, explained in plain words.
- `pictures/`: the drawings.
- `find.txt`: made by `build.py`, so the skill can search quickly. `topics.json` lists the topics.
- Many cards list polished, open-source versions under `ready`, with the author, code link and licence.

Want to add one? See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents follow the `tell` line on each card, so every new card is read by a person before it's merged.

## How this was made

The first version took three days, 24 to 26 December 2026. AI agents wrote the cards, many at once.

| | |
|---|---|
| Cards | 9,754 in 295 topics |
| Tokens spent making and checking them | about 118 million |
| Agent work, added up | 63.5 hours |
| Linked projects checked for safety and licence | 2,645 |

**Who wrote the cards?** Claude did. For nearly every topic one agent wrote and drew the cards, and a second one tried to prove them wrong, opened the links and read the sources. Both looked at the pictures. No person has read every card yet, so check anything important, and open an issue if you find a mistake.

### Tested by building things

The plan is six builds in six different fields. After each one, the tool gets fixed based on what went wrong.

#### Build 1: a two-player game with phones as controllers

One idea, built three times: the first two side by side on 25 December 2026, the third a day later.

| Version | What happened |
|---|---|
| **Claude, without Bible** | Looked better and felt more like a game than the first try with Bible |
| **Bible, first try** | Worked, but looked plain. The canvas had never asked about the goal, rewards or ending |
| **Bible, after the fixes** | A folded-paper world called *Fold the Morning*, and a much better game than the first try. Canvas in 10 minutes, finished version about 25 minutes after that |

<!-- Videos: put one link per version here, for example: **Watch:** [without Bible](URL) · [first try](URL) · [after the fixes](URL) -->

**What changed in the tool:** it now offers whole looks to choose from, asks every game about its goal, rewards, variety and ending, and doesn't stop at a rough version. The canvas and cart got easier to use, and 11 cards were added.

**Not a perfect test:** the last version came after the others and reused a small part of the first Bible game. It also left out two things that had been picked.

<!-- Build 2 goes here: same table, then the videos, then what changed. -->

## Licence

[MIT](LICENSE): the tool, the cards and the pictures. Use, change and share them, even in something you sell, and keep the licence note. The projects that cards link to have their own licences, shown on each card. The fonts used in the pictures are credited in [index/CREDITS.md](index/CREDITS.md).
