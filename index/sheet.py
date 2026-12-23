#!/usr/bin/env python3
"""Draws every picture in FOLDER/pictures on one page: python3 index/sheet.py FOLDER out.png [seconds]"""
import glob, json, html, os, subprocess, sys, tempfile, urllib.parse
folder, out = sys.argv[1], os.path.abspath(sys.argv[2]); at = float(sys.argv[3]) if len(sys.argv) > 3 else 0
chrome = next((c for c in ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(c)), None)
if not chrome: sys.exit('Chrome was not found')
P = sorted(glob.glob(f'{folder}/pictures/*.svg')); cell = ''
for p in P:
    i = os.path.basename(p)[:-4]; c = f'{folder}/cards/{i}.json'; o = json.load(open(c)) if os.path.exists(c) else {}
    s = open(p).read(); cell += f'<div><p><b>{html.escape(o.get("name", i))}</b> {html.escape(o.get("say", ""))}</p><span class="b">{s}</span><span class="s">{s.replace("id=", "data-id=") if "url(#" not in s and "href=" not in s else s}</span></div>'
page = f'''<!DOCTYPE html><meta charset=utf-8><style>body{{margin:12px;background:#181b21;color:#e3e5ea;font:14px sans-serif;display:grid;grid-template-columns:repeat(3,600px);gap:14px}}p{{margin:0 0 5px;white-space:nowrap;overflow:hidden}}span{{display:inline-block;background:#12141a;border-radius:8px;margin-right:8px;vertical-align:top;overflow:hidden}}.b svg{{width:372px;height:162px}}.s svg{{width:196px;height:85px}}svg{{display:block}}</style>{cell}<script>document.querySelectorAll('svg').forEach(s=>{{s.pauseAnimations();s.setCurrentTime({at})}})</script>'''
with tempfile.TemporaryDirectory() as d:
    open(d + '/p.html', 'w').write(page)
    subprocess.run([chrome, '--headless=new', '--hide-scrollbars', f'--user-data-dir={d}/u', '--no-first-run', f'--window-size=1860,{24 + 200 * -(-len(P) // 3)}', f'--screenshot={out}', d + '/p.html'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
print(f'{len(P)} pictures: {out}')
