#!/usr/bin/env python3
"""Draws a canvas so it can be checked by eye: look.py FOLDER
Saves look-pictures.png (every picture's first frame, big and small), look-desktop.png and look-phone.png in a temporary folder."""
import glob, html, json, os, re, shutil, subprocess, sys, tempfile
folder = os.path.abspath(sys.argv[1]); out = tempfile.mkdtemp(prefix='bible-look-')
chrome = next((c for c in ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium', r'C:\Program Files\Google\Chrome\Application\chrome.exe') if os.path.exists(c)), None) or next(filter(None, map(shutil.which, ('google-chrome', 'chromium', 'chromium-browser'))), None)
if not chrome: sys.exit('Chrome was not found, so nothing was drawn.')
world = json.load(open(f'{folder}/world.json', encoding='utf-8'))

for w in world if isinstance(world, list) else [world]:
    if w.get('pool') is True: w['pool'] = json.load(open(f'{folder}/pool.json', encoding='utf-8'))

def shoot(name, page, w, h, *more):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        open(f'{d}/p.html', 'w', encoding='utf-8').write(page)
        if os.path.isdir(f'{folder}/pictures'): shutil.copytree(f'{folder}/pictures', f'{d}/pictures')
        subprocess.run([chrome, '--headless=new', '--hide-scrollbars', f'--user-data-dir={d}/u', '--no-first-run', f'--window-size={w},{h}', *more, f'--screenshot={out}/{name}', f'{d}/p.html'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    print(f'{out}/{name}' if os.path.exists(f'{out}/{name}') else f'Could not draw {name}')

P = sorted(glob.glob(f'{folder}/pictures/*.svg'))
def svg(n, p):  # ids are made different per picture, so two drawings can't mix
    s = open(p, encoding='utf-8').read()
    return re.sub(r'((?<![\w-])id="|url\(#|href="#)', lambda m: m[1] + f'p{n}-', s[s.find('<svg'):])
cell = ''.join(f'<div><p>{html.escape(os.path.basename(p)[:-4])}</p><span class=b>{svg(2*n, p)}</span><span class=s>{svg(2*n+1, p)}</span></div>' for n, p in enumerate(P))
# The rule below lets our own line run and nothing inside a drawing.
head = "<!DOCTYPE html><meta charset=utf-8><meta http-equiv=Content-Security-Policy content=\"default-src 'none';style-src 'unsafe-inline';img-src data:;script-src 'nonce-look'\">"
css = 'body{margin:12px;background:#181b21;color:#e3e5ea;font:14px sans-serif;display:grid;grid-template-columns:repeat(3,600px);gap:14px}p{margin:0 0 5px}span{display:inline-block;background:#12141a;border-radius:8px;margin-right:8px;vertical-align:top;overflow:hidden}svg{display:block}.b svg{width:372px;height:162px}.s svg{width:196px;height:85px}'
stop = "<script nonce=look>document.querySelectorAll('span>svg').forEach(s=>{s.pauseAnimations();s.setCurrentTime(0)})</script>"
if P: shoot('look-pictures.png', f'{head}<style>{css}</style>{cell}{stop}', 1860, 24 + 200 * -(-len(P) // 3))

data = json.dumps(world, ensure_ascii=False).replace('</', '<\\/'); page = open(f'{folder}/index.html', encoding='utf-8').read()
tag = '<script id="data" type="application/json">'; a = page.find(tag)
if a < 0: sys.exit('index.html has no place for the data. Copy canvas.html again.')
page = page[:a + len(tag)] + data + page[page.index('</script>', a):]
for name, w, h in (('look-desktop.png', 1400, 900), ('look-phone.png', 500, 900)):
    shoot(name, page, w, h, '--force-prefers-reduced-motion', '--allow-file-access-from-files', '--virtual-time-budget=9000')
