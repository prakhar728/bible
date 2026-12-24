#!/usr/bin/env python3
"""Follows the questions between cards. get.sh runs this.
  branch.py INDEX tree ID [levels]              the questions this card opens, and their options
  branch.py INDEX pool FOLDER ID[:levels] ...   puts those cards, and every option under them, in FOLDER/pool.json"""
import json, os, re, shutil, sys
index, cmd, args = sys.argv[1], sys.argv[2], sys.argv[3:]
if not args or (cmd == 'pool' and len(args) < 2): sys.exit('Say which card. Run get.sh with nothing after it to see how.')
cache = {}
def card(i):
    if i not in cache:
        p = f'{index}/cards/{i}.json'
        cache[i] = json.load(open(p, encoding='utf-8')) if re.fullmatch(r'[A-Za-z0-9-]+', i) and os.path.isfile(p) else None
    return cache[i]
def questions(o):
    k = o.get('kinds') or []
    return ([{'ask': 'Which kind?', 'of': k}] if k else []) + (o.get('next') or [])
if cmd == 'tree':
    root, deep, seen = args[0], int(args[1]) if len(args) > 1 else 2, set()
    if not card(root): sys.exit(f'No card: {root}')
    def show(i, level, pad):
        o = card(i)
        if not o: return
        again = i in seen; seen.add(i)
        print(f"{pad}{i} = {o['name']}: {o.get('pick') or o['say']}" + (' (shown above)' if again and questions(o) else ''))
        if again: return
        for q in questions(o):
            if level < deep:
                print(f"{pad}  ? {q['ask']}")
                for x in q['of']: show(x, level + 1, pad + '    ')
            else: print(f"{pad}  ? {q['ask']} {', '.join(q['of'])}")
    show(root, 0, '')
elif cmd == 'pool':
    folder = args[0]; os.makedirs(f'{folder}/pictures', exist_ok=True); path = f'{folder}/pool.json'
    pool = {o['id']: o for o in (json.load(open(path, encoding='utf-8')) if os.path.isfile(path) else [])}
    world = f'{folder}/world.json'; mine = set()
    if os.path.isfile(world):
        def ids(o):
            mine.add(o.get('id')); [ids(k) for k in o.get('kinds') or [] if isinstance(k, dict)]
        w = json.load(open(world, encoding='utf-8'))
        for x in w if isinstance(w, list) else [w]: [ids(t) for t in x['topics']]
    added, bad = [], []
    def take(i, level):
        o = card(i)
        if not o: bad.append(i); return
        if i not in pool and i not in mine:
            pool[i] = {k: v for k, v in o.items() if k != 'topic'}; added.append(i)
            for p in [o.get('image')] + [o.get('try', {}).get(k) for k in ('off', 'on')]:
                if p and re.fullmatch(r'pictures/[\w-]+\.svg', p): shutil.copy(f'{index}/{p}', f'{folder}/{p}')
        if level > 0: [take(x, level - 1) for q in questions(o) for x in q['of']]
    for a in args[1:]:
        i, _, n = a.partition(':'); take(i, int(n or 0))
    json.dump(list(pool.values()), open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"{len(added)} added, {len(pool)} in the pool" + (f". No such card: {', '.join(sorted(set(bad)))}" if bad else ''))
    if added: print(', '.join(added))
    sys.exit(bool(bad))
else: sys.exit(__doc__)
