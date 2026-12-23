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

`index/` holds the shared cards. The skill downloads only the topics an idea needs.

- `topics.json` lists the topics. Each topic has its own file.
- Every card is a real thing with a picture and a plain explanation. Most also have a link.
- Many cards list polished, open-source versions under `ready`, with the author, code link and licence.
- The card format is described in [`SKILL.md`](skills/bible/SKILL.md).

To add cards, edit a topic file or add a new one, update `topics.json`, run `sh index/check.sh`, and open a pull request.

Coding agents follow the `tell` line on each card, so every card is read by a person before it's merged. Pictures must be your own or free to reuse, with credit.
