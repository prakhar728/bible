#!/bin/sh
# Prints one file of the shared index: "topics", or a topic id from that list.
# Set BIBLE_INDEX to a local index folder to use that instead.
case $1 in ''|*[!a-z0-9-]*) echo "Use: get.sh topics | get.sh <topic-id>" >&2; exit 2;; esac
[ -n "$BIBLE_INDEX" ] && exec cat "$BIBLE_INDEX/$1.json"
curl -fsL -m 15 "https://raw.githubusercontent.com/prakhar728/bible/main/index/$1.json" 2>/dev/null && exit 0
# While the repository is private, a GitHub login that can read it works too.
command -v gh >/dev/null 2>&1 && gh api -H "Accept: application/vnd.github.raw" "repos/prakhar728/bible/contents/index/$1.json" 2>/dev/null && exit 0
echo "Could not reach the shared index for: $1" >&2; exit 1
