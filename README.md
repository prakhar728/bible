<p align="center"><img src="media/banner.svg" width="100%" alt="Bible, in violet pixel letters beside a pixel tree"></p>

<h1 align="center">Bible <img src="media/logo.svg" width="30" alt=""></h1>

<p align="center"><b>Know what you want to build, but not what the parts are called?</b></p>

<p align="center">
<a href="https://trybible.vercel.app">trybible.vercel.app</a> ·
<a href="#how-it-works">How it works</a> ·
<a href="#tested-by-building-things">Tested by building things</a> ·
<a href="#got-spare-tokens">Got spare tokens?</a> ·
<a href="LICENSE">MIT</a>
</p>

![A wall of small pictures from the index](wall.png)

Type `/bible` and your idea in Claude Code. You get a canvas of the real terms, tools and references your idea needs, each with a picture and a plain explanation. Pick what you like, and Claude builds from it.

| You say | It shows you |
|---|---|
| "some way to spread out all the requests" | **Load balancer** |
| "let me jump just after the edge" | **Coyote time** |
| "cards pile on top of each other as I scroll" | **Stacking cards** |
| "flipping letters like an old airport board" | **Split-flap display** |

## Install

<table>
<tr>
<td align="center" width="33%"><img src="media/chat.svg" width="44" alt=""><br><b><a href="#let-claude-do-it">Let Claude do it</a></b><br>Paste one message.</td>
<td align="center" width="33%"><img src="media/terminal.svg" width="44" alt=""><br><b><a href="#do-it-yourself">Do it yourself</a></b><br>Run two lines in Terminal.</td>
<td align="center" width="33%"><img src="media/browser.svg" width="44" alt=""><br><b><a href="https://trybible.vercel.app">Try it first</a></b><br>Click around in your browser.</td>
</tr>
</table>

### Let Claude do it

Paste this into Claude Code:

```text
Install the Bible skill for me from https://github.com/prakhar728/bible.
Copy its skills/bible folder to ~/.claude/skills/bible, and check that SKILL.md is there.
Then tell me how to start.
```

### Do it yourself

```sh
git clone https://github.com/prakhar728/bible
mkdir -p ~/.claude/skills && cp -R bible/skills/bible ~/.claude/skills/
```

Then start a new Claude Code session in your project and type `/bible` with your idea.

It needs Claude Code and a Claude account. Your canvas is a private Claude page, so your picks are stored there. Your final plan is saved in your project as `BIBLE.md`.

## Got spare tokens?

Spend them on new cards, and everyone who uses Bible gets them. You don't need to code.

1. **Pick a topic** from [the list that needs work](https://github.com/prakhar728/bible/issues/5), and comment that you're taking it.
2. **Paste one message into Claude Code.** It's in [the guide](CONTRIBUTING.md#3-make-it). Claude finds what's missing, and makes the cards once you say yes.
3. **Send it.** GitHub checks it, and a person reads every card before it goes in.

No tokens? [Tell us what was missing](https://github.com/prakhar728/bible/issues/new/choose), or [report a mistake](https://github.com/prakhar728/bible/issues/new/choose).

## How it works

**1. Say your idea.** `/bible a habit app that feels really satisfying to use`

**2. Look around.** Open a card to see what it is, when to use it, and open-source versions that already exist. Many have an Off and On switch, so you can see the difference.

![A canvas with the Spring card open: a picture, an Off and On switch, a plain explanation, and an open-source version to use](media/card.png)

**3. Fill your cart and check out.** Then type "done" in the chat.

![The cart, holding three picks and a Check out button](media/cart.png)

**4. Claude builds it.** Your picks are saved in your project as `BIBLE.md`, and Claude works from that.

## The index

`index/` holds the shared cards: 9,856 of them in 297 topics, from game feel and fonts to databases and sewing patterns. The skill downloads it once a day and searches it on your own computer, so nobody sees what you looked for.

- `cards/`: one small file per card. Every card is a real thing, explained in plain words.
- `pictures/`: the drawings.
- `find.txt`: made by `build.py`, so the skill can search quickly. `topics.json` lists the topics.
- Many cards list polished, open-source versions under `ready`, with the author, code link and licence.

**Not checked by experts yet.** No specialist has read the cards about law, money, health or electrical work. Use them to learn the words, then ask a professional. If you are one, [help us check them](https://github.com/prakhar728/bible/issues/4).

Want to add one? See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents follow the `tell` line on each card, so every new card is read by a person before it's merged.

## How this was made

The first version took three days, 24 to 26 December 2026. AI agents wrote the cards, many at once.

| | |
|---|---|
| Cards | 9,754 in 295 topics, and 9,856 in 297 by 29 December |
| Tokens spent on the first 9,754 | about 118 million |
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

## Thanks

[Motion Prompt](https://github.com/showheyohtaki/motion-prompt) by Shohei Ohtaki is a lovely library of names for motion, camera moves and web effects, each with a moving sample. It showed us 102 things we were missing. We wrote and drew our own cards for them, and they link to its samples. If your project is mostly about how things move, use it too.

Every open-source project a card suggests is credited on that card, with its author and licence.

## Licence

[MIT](LICENSE): the tool, the cards and the pictures. Use, change and share them, even in something you sell, and keep the licence note. The projects that cards link to have their own licences, shown on each card. The fonts used in the pictures are credited in [index/CREDITS.md](index/CREDITS.md).
