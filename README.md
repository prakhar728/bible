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

`index/` holds the shared cards: 9,743 of them in 295 topics, from game feel and fonts to databases and sewing patterns. The skill downloads it once a day and searches it on your own computer, so nobody sees what you looked for.

- `cards/`: one small file per card. Every card is a real thing, explained in plain words.
- `pictures/`: the drawings.
- `find.txt`: made by `build.py`, so the skill can search quickly. `topics.json` lists the topics.
- Many cards list polished, open-source versions under `ready`, with the author, code link and licence.

Want to add one? See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents follow the `tell` line on each card, so every new card is read by a person before it's merged.

### Who wrote these cards?

Claude did. For each topic one agent wrote and drew the cards, and a second one tried to prove them wrong, opened the links and read the sources. Every picture was looked at. No person has read every card yet, so check anything important, and open an issue if you find a mistake.

## Licence

[MIT](LICENSE): the tool, the cards and the pictures. Use, change and share them, even in something you sell, and keep the licence note. The projects that cards link to have their own licences, shown on each card. The fonts used in the pictures are credited in [index/CREDITS.md](index/CREDITS.md).
