#!/usr/bin/env python3
"""Packs a canvas into one file that opens anywhere: pack.py FOLDER out.html"""
import json, os, sys
folder, out = sys.argv[1], sys.argv[2]
read = lambda p: open(os.path.join(folder, p), encoding='utf-8').read()
def drawing(p):
    if '..' in p or not p.startswith('pictures/') or not p.endswith('.svg'): sys.exit(f'Not a picture in this canvas: {p}')
    s = read(p); return s[s.find('<svg'):]
def go(o):
    if o.get('image'): o['svg'] = drawing(o.pop('image'))
    for k in ('off', 'on'):
        if str(o.get('try', {}).get(k, '')).startswith('pictures/'): o['try'][k] = drawing(o['try'][k])
    for k in o.get('kinds', []):
        if isinstance(k, dict): go(k)
world = json.loads(read('world.json'))
for w in world if isinstance(world, list) else [world]:
    if w.get('pool') is True: w['pool'] = json.loads(read('pool.json'))
    for t in w['topics'] + w.get('pool', []): go(t)
page = read('index.html'); tag = '<script id="data" type="application/json">'; a = page.find(tag)
if a < 0: sys.exit('index.html has no place for the data. Copy canvas.html again.')
open(out, 'w', encoding='utf-8').write(page[:a + len(tag)] + json.dumps(world, ensure_ascii=False).replace('</', '<\\/') + page[page.index('</script>', a):])
print(out)
