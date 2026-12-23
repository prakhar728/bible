# Bible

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

`index/` holds the shared cards. The skill searches it on your own computer and downloads only the cards an idea needs.

- `cards/`: one small file per card. Every card is a real thing, explained in plain words.
- `pictures/`: the drawings.
- `find.txt` and `topics.json`: made by `build.py`, so the skill can search quickly.
- Many cards list polished, open-source versions under `ready`, with the author, code link and licence.

Want to add one? See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents follow the `tell` line on each card, so a person reads every card before it's merged.
