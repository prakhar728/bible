#!/usr/bin/env python3
"""Checks every card and rebuilds find.txt and the card counts.
  python3 index/build.py                 check and rebuild the index
  python3 index/build.py --folder DIR    only check DIR/cards and DIR/pictures (new cards, before adding them)
  add --planned FILE                     links and next may also name ids listed in FILE (first word of each line)
  add --online                           also open every link and re-read every licence from GitHub (needs gh)"""
import concurrent.futures as cf, glob, json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '../skills/bible'))
from check import card_problems
if any(x.startswith('-') and x not in ('--folder', '--online', '--planned') for x in sys.argv[1:]): sys.exit(__doc__)
new = sys.argv[sys.argv.index('--folder') + 1] if '--folder' in sys.argv else None
plan = {l.split()[0] for l in open(sys.argv[sys.argv.index('--planned') + 1]) if l.strip()} if '--planned' in sys.argv else set()
root = new or here; E, W, cards = [], [], {}
topics = json.load(open(f'{here}/topics.json')); T = {t['id']: t for t in topics}
have = {os.path.basename(p)[:-5]: p for p in glob.glob(f'{here}/cards/*.json')}
for p in sorted(glob.glob(f'{root}/cards/*.json')):
    try: o = json.load(open(p))
    except Exception as x: E.append(f'{p}: {x}'); continue
    i = o.get('id'); cards[i] = o
    if os.path.basename(p) != f'{i}.json': E.append(f'{p}: file name and id differ')
    if o.get('topic') not in T: E.append(f"{i}: unknown topic {o.get('topic')}")
    if new and i in have and json.load(open(have[i])).get('topic') != o.get('topic'): E.append(f'{i}: this id is already used by another topic')
    a, b = card_problems(o, root, T.get(o.get('topic'), {}).get('any_colour', False)); E += a; W += b
names = {}
for i, o in {**({k: json.load(open(p)) for k, p in have.items()} if new else {}), **cards}.items():
    n = re.sub(r'[^a-z0-9]', '', o.get('name', '').lower())
    if n in names and (i in cards or names[n] in cards): E.append(f"{i}: same name as {names[n]}")
    names[n] = i
everyone = {**{k: json.load(open(p)) for k, p in have.items()}, **cards}
for i, o in cards.items():
    w = f" {o.get('words', '').lower()} "
    W += [f"{i}: words include the name of another card, {p['name']}" for k, p in everyone.items() if k != i and f" {p.get('name', '').lower()} " in w and k not in o.get('kinds', [])]
for i, o in cards.items():
    for k in ('links', 'kinds'):
        for l in o.get(k, []):
            if not isinstance(l, str): E.append(f'{i}: {k} must be a list of ids')
            elif l not in cards and l not in have and l not in plan: E.append(f'{i}: {k} names missing card {l}')
    for q in o.get('next', []):
        for l in q.get('of', []):
            if l not in cards and l not in have and l not in plan: E.append(f'{i}: next names missing card {l}')
used = {o['image'] for o in cards.values() if 'image' in o} | {o['try'][k] for o in cards.values() if 'try' in o for k in ('off', 'on') if k in o['try']}
E += [f'pictures/{os.path.basename(p)} is not used' for p in glob.glob(f'{root}/pictures/*') if 'pictures/' + os.path.basename(p) not in used]
if '--online' in sys.argv:
    urls, repos = {}, {}
    for i, o in cards.items():
        for u in [o.get('url'), o.get('icons', {}).get('css')] + [r.get(k) for r in o.get('ready', []) for k in ('url', 'code')]:
            if u: urls.setdefault(u, i)
        for r in o.get('ready', []):
            m = re.match(r'https://github\.com/([^/]+/[^/#?]+)', r.get('code', ''))
            if m: repos.setdefault(m[1].removesuffix('.git'), []).append((i, r['licence']))
    def web(u):
        for _ in range(2):
            c = subprocess.run(['curl', '-sL', '-m', '15', '-A', 'Mozilla/5.0', '-o', '/dev/null', '-w', '%{http_code}', u], capture_output=True, text=True).stdout
            if c == '200': return
        return f'{urls[u]}: {c} {u}'
    def repo(r):
        x = subprocess.run(['gh', 'api', '--cache', '12h', f'repos/{r}', '-q', '[.license.spdx_id, .archived, .pushed_at[:4], .stargazers_count] | @csv'], capture_output=True, text=True)
        if x.returncode: return [f'{repos[r][0][0]}: no such repository {r}']
        l, arch, year, stars = x.stdout.strip().replace('"', '').split(','); out = []
        if arch == 'true': out.append(f'{repos[r][0][0]}: {r} is archived')
        if int(stars) < 300: W.append(f'{repos[r][0][0]}: {r} has only {stars} stars')
        if int(year) < 2024: out.append(f'{repos[r][0][0]}: {r} has not changed since {year}')
        if l in ('', 'NOASSERTION'):  # GitHub can't name it: does the licence file itself match what the card says?
            raw = lambda f: subprocess.run(['gh', 'api', '--cache', '12h', '-H', 'Accept: application/vnd.github.raw', f'repos/{r}/{f}'], capture_output=True, text=True).stdout
            t = ' '.join((raw('license') + ''.join(raw('contents/' + f) for f in [f for f in subprocess.run(['gh', 'api', '--cache', '12h', f'repos/{r}/contents', '--jq', '.[].name'], capture_output=True, text=True).stdout.split('\n') if f.upper().startswith(('LICENSE', 'LICENCE', 'COPYING'))][:6])).split()).lower()
            say = {'CC0-1.0': 'cc0 1.0 universal', 'GPL-2.0': 'gnu general public license', 'LGPL-2.1': 'lesser general public license', 'LGPL-3.0': 'lesser general public license', 'OFL-1.1': 'sil open font license', 'MIT-0': 'permission is hereby granted, free of charge', 'MIT': 'permission is hereby granted, free of charge', 'Apache-2.0': 'apache license', 'BSD-3-Clause': 'neither the name', 'PostgreSQL': 'without a written agreement', 'BSD-2-Clause': 'redistribution and use in source and binary forms', 'ISC': 'permission to use, copy, modify, and/or distribute', 'MPL-2.0': 'mozilla public license', 'GPL-3.0': 'gnu general public license', 'AGPL-3.0': 'gnu affero general public license'}
            return out + [f'{i}: {r} licence file does not read as {c}' for i, c in repos[r] if c not in say or say[c] not in t]
        return out + [f'{i}: {r} licence is {l or "missing"}, card says {c}' for i, c in repos[r] if c != l]
    with cf.ThreadPoolExecutor(12) as ex:
        E += [x for x in ex.map(web, urls) if x]; [E.extend(x) for x in ex.map(repo, repos)]
    print(f'Opened {len(urls)} links and {len(repos)} repositories')
if W: print(f'Could be better ({len(W)}):\n  ' + '\n  '.join(W))
print('\n'.join(E) or f'{len(cards)} cards, fine')
if not new and not E:
    HEX = dict(coral='#f98b74', orange='#f5a25d', pink='#ee8db6', violet='#a793f5', blue='#74a9f7', teal='#56c7c0', green='#78cc8f')
    for i, o in cards.items():
        c = HEX[T[o['topic']]['colours'][0]]
        if o.get('colour') != c:
            o['colour'] = c; open(f'{here}/cards/{i}.json', 'w').write(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
    clean = lambda s: re.sub(r'\s*[|\n]\s*', ' ', str(s or ''))
    with open(f'{here}/find.txt', 'w') as f:
        for i, o in sorted(cards.items(), key=lambda x: (x[1]['topic'], x[0])):
            f.write(' | '.join(map(clean, (i, o['topic'], o['name'], o['say'], ' '.join([o.get('words', ''), *o.get('aka', [])]), o['what']))) + '\n')
    for t in topics: t['cards'] = sum(o['topic'] == t['id'] for o in cards.values())
    open(f'{here}/topics.json', 'w').write('[\n' + ',\n'.join(json.dumps(t, ensure_ascii=False) for t in topics) + '\n]\n')
sys.exit(bool(E))
