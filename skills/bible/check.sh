#!/bin/sh
# Checks a world.json: valid JSON, no repeated ids, every link opens. Needs only curl.
f=$1; bad=0; [ -f "$f" ] || { echo "No file: $f"; exit 1; }
if command -v python3 >/dev/null 2>&1; then python3 - "$f" <<'P' || bad=1
import json,sys,re
import xml.dom.minidom as x
PICS=set('lb0 lb1 lb2 queue pub ws press rate gate scale log snap cache repl race single idem fail aio sort dec hero bento sticky ease spring stagger para toast modal acc skel book line share eat gap depth'.split())
e=[];d=json.load(open(sys.argv[1]));W=d if isinstance(d,list) else [d]
for w in W:
    ids={};L=[]
    for k in('id','label','idea','topics'):
        if not w.get(k):e.append(f'missing {k}')
    if len(w['topics'])>6:e.append('use 4 to 6 topics')
    def go(o,top):
        i=o.get('id','')
        if not re.fullmatch(r'[A-Za-z0-9-]+',i):e.append(f'bad id: {i!r}')
        if i in ids:e.append(f'repeated id: {i}')
        ids[i]=1
        if not top:
            L.append(o)
            for k in('name','when','say','what','tell'):
                if not o.get(k):e.append(f'{i}: missing {k}')
            if o.get('when') not in('now','later','either'):e.append(f'{i}: when must be now, later or either')
            if sum(k in o for k in('svg','pic','font','icons'))!=1:e.append(f'{i}: needs exactly one picture')
            if len(o.get('say',''))>45:e.append(f'{i}: say is over 45 characters')
            if 'pic' in o and o['pic'] not in PICS:e.append(f"{i}: no ready-made picture called {o['pic']}")
            if o.get('url','https://')[:8]!='https://':e.append(f'{i}: url must start with https://')
            for q in o.get('ready',[]):
                for k in('name','by','url','code','licence','note'):
                    if not q.get(k):e.append(f'{i}: ready item is missing {k}')
                for k in('url','code'):
                    if not str(q.get(k,'')).startswith('https://'):e.append(f'{i}: ready {k} must start with https://')
            if len(o.get('ready',[]))>3:e.append(f'{i}: at most 3 ready items')
            if 'svg' in o:
                if 'viewBox="0 0 372 162"' not in o['svg']:e.append(f'{i}: svg needs viewBox 0 0 372 162')
                if re.search(r'<script|<image|href=.http',o['svg']):e.append(f'{i}: svg uses a script or an outside file')
                try:x.parseString(o['svg'])
                except Exception as q:e.append(f'{i}: broken svg, {q}')
        for k in o.get('kinds',[]):go(k,False)
    for t in w['topics']:go(t,True)
    for o in L:
        for l in o.get('links',[]):
            if l not in ids:e.append(f"{o['id']}: links to missing {l}")
    if len(L)>30:e.append(f'{len(L)} entries is too many')
    for g in w.get('guide',[]):
        if g not in ids:e.append(f'guide: missing {g}')
print('\n'.join(e) or 'Cards: fine');sys.exit(bool(e))
P
else echo "No Python here, so only the web links were checked."; fi
out=$(grep -oE '"(url|css|code)": *"[^"]+"' "$f" | sed 's/^[^:]*: *"//;s/"$//' | sort -u | xargs -P 12 -I{} curl -sL -m 12 -A "Mozilla/5.0" -o /dev/null -w '%{http_code} {}\n' '{}' | grep -v '^200')
[ -z "$out" ] && echo "Links: all open" || { echo "Links to look at:"; echo "$out"; bad=1; }
exit $bad
