"""Rules for cards. check.sh runs this on a canvas; index/build.py uses it on the index."""
import json, os, re, sys
import xml.dom.minidom as dom
PICS = set('lb0 lb1 lb2 queue pub ws press rate gate scale log snap cache repl race single idem fail aio sort dec hero bento sticky ease spring stagger para toast modal acc skel book line share eat gap depth'.split())
COLOURS = set('#dde0e8 #383c48 #14161c #f98b74 #f5a25d #ee8db6 #a793f5 #74a9f7 #56c7c0 #78cc8f #c95f4d #c7783a #b9608a #7566c9 #4878c4 #368f8d #4b9963'.split())

def svg_problems(s, any_colour=False):
    """Returns (errors, warnings)."""
    e, w = [], []
    try: dom.parseString(s.encode())
    except Exception as x: return [f'broken svg, {x}'], w
    if 'viewBox="0 0 372 162"' not in s: e.append('svg needs viewBox 0 0 372 162')
    if re.search(r'<script|<image|<foreignObject|\son\w+=|href=["\'](?!#)|url\(["\']?(?!#)|@import', s, re.I): e.append('svg uses a script or an outside file')
    if len(s) > 12000: w.append('svg is over 12 KB')
    small = [x for x in re.findall(r'font-size[=:]\s*["\']?([\d.]+)', s) if float(x) < 18]
    if small: w.append('text under 18px')
    if not any_colour:
        odd = {c.lower() for c in re.findall(r'#[0-9a-fA-F]{3,8}\b', re.sub(r'(url\(|href=["\'])#[\w-]+', '', s))} - COLOURS
        if odd: w.append('colours outside the palette: ' + ' '.join(sorted(odd)[:4]))
    return e, w

def card_problems(o, folder='.', any_colour=False):
    e, w, i = [], [], o.get('id', '')
    if not re.fullmatch(r'[A-Za-z0-9-]+', i): e.append(f'bad id: {i!r}')
    for k in ('name', 'when', 'say', 'what', 'tell'):
        if not o.get(k): e.append(f'missing {k}')
    if o.get('when') not in ('now', 'later', 'either'): e.append('when must be now, later or either')
    if len(o.get('say', '')) > 45: e.append('say is over 45 characters')
    if len(o.get('name', '')) > 26: w.append('name is over 26 characters')
    if len(o.get('what', '')) > 260: w.append('what is over 260 characters')
    if o.get('url', 'https://')[:8] != 'https://': e.append('url must start with https://')
    if sum(k in o for k in ('image', 'svg', 'pic', 'font', 'icons')) != 1: e.append('needs exactly one picture')
    if 'pic' in o and o['pic'] not in PICS: e.append(f"no ready-made picture called {o['pic']}")
    s = o.get('svg')
    if 'image' in o:
        if not re.fullmatch(r'pictures/[\w-]+\.(svg|png|jpg|webp)', o['image']): e.append('image must look like pictures/name.svg')
        elif not os.path.isfile(os.path.join(folder, o['image'])): e.append(f"no file {o['image']}")
        elif o['image'].endswith('.svg'): s = open(os.path.join(folder, o['image'])).read()
    if s is not None:
        a, b = svg_problems(s, any_colour); e += a; w += b
    t = o.get('try')
    if t is not None:
        for k in ('off', 'on'):
            v = str(t.get(k, ''))
            if not v.startswith('<svg'):
                f = os.path.join(folder, v)
                if not re.fullmatch(r'pictures/[\w-]+\.svg', v) or not os.path.isfile(f): e.append(f'try: no picture for {k}'); continue
                v = open(f).read()
            a, b = svg_problems(v, any_colour); e += [f'try {k}: {x}' for x in a]; w += [f'try {k}: {x}' for x in b]
        if not t.get('see'): e.append('try is missing see')
        if len(t.get('see', '')) > 90: w.append('try: see is over 90 characters')
    if not isinstance(o.get('aka', []), list) or len(o.get('aka', [])) > 3: e.append('aka must be a list of up to 3 names')
    if len(o.get('seen', '')) > 70: w.append('seen is over 70 characters')
    if len(o.get('pick', '')) > 70: w.append('pick is over 70 characters')
    n = o.get('next', [])
    if not isinstance(n, list) or len(n) > 4: e.append('next must be a list of up to 4 questions')
    else:
        for q in n:
            of = q.get('of') if isinstance(q, dict) else None
            if not of or not isinstance(of, list) or not all(isinstance(x, str) for x in of): e.append('each next needs ask, and of: a list of ids'); continue
            if not q.get('ask'): e.append('next is missing ask')
            if len(q.get('ask', '')) > 40: w.append('next: ask is over 40 characters')
            if len(of) > 12: e.append('next: at most 12 options in one question')
            if len(set(of)) < len(of) or i in of: e.append('next: an option is repeated, or is the card itself')
    r = o.get('ready', [])
    if len(r) > 3: e.append('at most 3 ready items')
    for q in r:
        for k in ('name', 'by', 'url', 'code', 'licence', 'note'):
            if not q.get(k): e.append(f'ready item is missing {k}')
        for k in ('url', 'code'):
            if not str(q.get(k, '')).startswith('https://'): e.append(f'ready {k} must start with https://')
        if len(q.get('note', '')) > 45: w.append('ready note is over 45 characters')
    return [f'{i}: {x}' for x in e], [f'{i}: {x}' for x in w]

def canvas(path):
    e, warn, d = [], [], json.load(open(path))
    for w in d if isinstance(d, list) else [d]:
        ids, cards = set(), []
        for k in ('id', 'label', 'idea', 'topics'):
            if not w.get(k): e.append(f'missing {k}')
        if len(w['topics']) > 6: e.append('use 4 to 6 topics')
        def go(o, top):
            i = o.get('id', '')
            if i in ids: e.append(f'repeated id: {i}')
            ids.add(i)
            if not top:
                cards.append(o); a, b = card_problems(o, os.path.dirname(path) or '.', True); e.extend(a); warn.extend(b)
            for k in o.get('kinds', []):
                if isinstance(k, dict): go(k, False)
        for t in w['topics']: go(t, True)
        own = len(cards)
        if w.get('pool') is True:
            try: w['pool'] = json.load(open(os.path.join(os.path.dirname(path) or '.', 'pool.json')))
            except Exception as x: e.append(f'pool.json: {x}'); w['pool'] = []
        for o in w.get('pool', []): go(o, False)
        reach, todo = set(), cards[:own]
        for o in todo:  # grows while it runs: follow every question from the cards people see first
            if o['id'] in reach: continue
            reach.add(o['id'])
            for q in o.get('next', []) + [{'ask': 'Which kind?', 'of': [k for k in o.get('kinds', []) if isinstance(k, str)]}]:
                found = [c for c in cards if c['id'] in q['of']]; todo += found
                if q['of'] and not found: warn.append(f"{o['id']}: none of the options for “{q['ask']}” are here, so it won't be asked")
        lost = [o['id'] for o in cards[own:] if o['id'] not in reach]
        if lost: warn.append('in the pool, but no question leads there: ' + ', '.join(lost))
        if len(w.get('pool', [])) > 150: e.append(f"{len(w['pool'])} cards in the pool is too many")
        for o in cards[:own]:
            e += [f"{o['id']}: links to missing {l}" for l in o.get('links', []) if l not in ids]
        e += [f'guide: missing {g}' for g in w.get('guide', []) if g not in ids]
        if own > 30: e.append(f'{own} entries is too many')
    if warn: print('Could be better:\n  ' + '\n  '.join(warn))
    print('\n'.join(e) or 'Cards: fine')
    return bool(e)

if __name__ == '__main__': sys.exit(canvas(sys.argv[1]))
