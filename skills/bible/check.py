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
            for k in o.get('kinds', []): go(k, False)
        for t in w['topics']: go(t, True)
        for o in cards:
            e += [f"{o['id']}: links to missing {l}" for l in o.get('links', []) if l not in ids]
        e += [f'guide: missing {g}' for g in w.get('guide', []) if g not in ids]
        if len(cards) > 30: e.append(f'{len(cards)} entries is too many')
    if warn: print('Could be better:\n  ' + '\n  '.join(warn))
    print('\n'.join(e) or 'Cards: fine')
    return bool(e)

if __name__ == '__main__': sys.exit(canvas(sys.argv[1]))
