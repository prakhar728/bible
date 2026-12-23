#!/bin/sh
# Checks the whole index. Run from anywhere. Needs python3 and curl.
cd "$(dirname "$0")" || exit 1; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 - "$T" <<'P' || exit 1
import json,sys,glob
top=json.load(open('topics.json'));e=[];ids={};links=[]
files={f[:-5] for f in glob.glob('*.json')}-{'topics'}
if files!={t['id'] for t in top}:e.append(f"topics.json and files differ: {files^{t['id'] for t in top}}")
for t in top:
    if t['id'] not in files:continue
    d=json.load(open(t['id']+'.json'));n=0
    def w(o):
        global n
        n+=1
        if o['id'] in ids:e.append(f"{o['id']} is in both {ids[o['id']]} and {t['id']}")
        ids[o['id']]=t['id'];links.extend((o['id'],l) for l in o.get('links',[]))
        for k in o.get('kinds',[]):w(k)
    for k in d['kinds']:w(k)
    if n!=t['cards']:e.append(f"{t['id']}: topics.json says {t['cards']} cards, found {n}")
e+=[f'{a} links to missing {b}' for a,b in links if b not in ids]
print('\n'.join(e) or f'Index: {len(ids)} cards in {len(top)} topics, fine')
if e:sys.exit(1)
for i in range(0,len(top),3):
    ts=[json.load(open(t['id']+'.json')) for t in top[i:i+3]]
    json.dump({'id':'x','label':'x','idea':'x','topics':[dict(t,id='topic-'+t['id']) for t in ts]},open(f'{sys.argv[1]}/{i}.json','w'),ensure_ascii=False)
P
bad=0; for f in "$T"/*.json; do sh ../skills/bible/check.sh "$f" | grep -vE '^(Cards: fine|Links: all open|use 4 to 6 topics)$|links to missing' && bad=1; done
[ $bad = 0 ] && echo "Cards and links: fine"; exit $bad
