"""Turn the web game (index.html) into the offline APK page.

The web version loads three.js as ES modules from a CDN. Android WebViews cannot load
ES modules from file:// pages, so this script splits the game module out (game.mjs);
the workflow then bundles it together with three.js into one classic script (game.js).
Usage: prepare_game.py index.html OUT_HTML OUT_MODULE
"""
import re, sys
src, out_html, out_mod = sys.argv[1], sys.argv[2], sys.argv[3]
h = open(src, encoding='utf-8').read()
imap = re.findall(r'<script type="importmap">.*?</script>', h, re.S)
assert len(imap) == 1, 'importmap not found'
h = h.replace(imap[0], '')
mods = re.findall(r'<script type="module">(.*?)</script>', h, re.S)
assert len(mods) == 1, 'game module not found'
open(out_mod, 'w', encoding='utf-8').write(mods[0])
h = h.replace('<script type="module">' + mods[0] + '</script>', '<script src="game.js"></script>')
links = re.findall(r'<link[^>]*fonts\.googleapis\.com[^>]*>', h)
for l in links: h = h.replace(l, '')
face = "<style>@font-face{font-family:'Cairo';src:url(fonts/Cairo.ttf) format('truetype');font-weight:200 1000;font-display:swap}</style>"
assert h.count('</head>') == 1
h = h.replace('</head>', face + '</head>')
assert h.count('</body>') == 1
h = h.replace('</body>', '<script src="android.js"></script></body>')
assert not re.search(r'(src|href)="https?://', h), 'an online resource is still referenced'
open(out_html, 'w', encoding='utf-8').write(h)
print('prepared', out_html, len(h), 'bytes; module', len(mods[0]), 'bytes; removed', len(links), 'font links')
