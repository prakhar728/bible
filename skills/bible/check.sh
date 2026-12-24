#!/bin/sh
# Checks a canvas's world.json: the cards, their pictures, and that every link opens.
f=$1; bad=0; [ -f "$f" ] || { echo "No file: $f"; exit 1; }
if command -v python3 >/dev/null 2>&1; then python3 "$(dirname "$0")/check.py" "$f" || bad=1
else echo "No Python here, so only the web links were checked."; fi
out=$(grep -hoE '"(url|css|code)": *"[^"]+"' "$f" $(ls "$(dirname "$f")/pool.json" 2>/dev/null) | sed 's/^[^:]*: *"//;s/"$//' | sort -u | xargs -P 12 -I{} curl -sL -m 12 -A "Mozilla/5.0" -o /dev/null -w '%{http_code} {}\n' '{}' | grep -v '^200')
[ -z "$out" ] && echo "Links: all open" || { echo "Links to look at:"; echo "$out"; bad=1; }
exit $bad
