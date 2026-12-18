import json, os, re

base = os.path.dirname(os.path.abspath(__file__))
root = base

head = open(os.path.join(base, 'part_head.html'), encoding='utf-8').read()
body = open(os.path.join(base, 'part_body.html'), encoding='utf-8').read()
js   = open(os.path.join(base, 'part_js.html'), encoding='utf-8').read()
assets_raw = open(os.path.join(base, 'assets.json'), encoding='utf-8').read()
assets = json.loads(assets_raw)

# compact the assets JSON (drop pretty printing) and keep it as a JS object literal
ajson = json.dumps(assets, ensure_ascii=False, separators=(',', ':'))

html = head + body.replace('window.__ASSETS__ = __ASSETS__;', 'window.__ASSETS__ = ' + ajson + ';') + js

out = os.path.join(root, 'index.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)

print('written', out, os.path.getsize(out), 'bytes')
print('laptops', len(assets['laptops']), 'storePhoto bytes', len(assets['storePhoto']))
