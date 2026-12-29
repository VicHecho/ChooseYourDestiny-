# Shared promo lineup for The Zodiac episodes (Vic, Dec 29, 2026): every episode ends on the same three cards:
# 1. Sardonyx in the shop ($24.99, spinning pixel stone) · 2. The Metaphysical Dayplanner ($3.33 a month) · 3. The interactive Zodiac page.
# Adds the two new cards (promo4, promo5) to an episode page, sets EPV.promos, and rewrites the spoken promo paragraph.
# Usage: python3 tools/zodiac_promos_20261229.py <episode folder> [...]
import sys, os, re, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = os.path.join(HERE, '..', 'earthy-provisions', 'stones', 'sardonyx', 'spin', 'sardonyx-spin-pixel-sheet-20261229.webp')
OLD_LINE = 'Explore every sign in our new interactive Zodiac experience. Grab the free Capricorn wallpapers.'
NEW_LINE = 'Sardonyx stones are in the shop now. Plan your days with The Metaphysical Dayplanner. Explore every sign in our new interactive Zodiac experience.'
CSS = '''
.stone{width:600px;height:600px;margin:0 auto;background:url(sardonyx-spin-pixel-sheet-20261229.webp) 0 0/4800px 3600px no-repeat;image-rendering:pixelated}
.cal{display:grid;grid-template-columns:repeat(7,104px);gap:12px;justify-content:center;margin:10px 0}
.cal span{height:96px;border:5px solid #3A3747;display:grid;place-items:center;font:28px "Press Start 2P",monospace;color:#A9B4C6;background:#0C0B10}
.cal span.on{border-color:var(--p);color:var(--p);background:#05090B;box-shadow:0 0 0 5px var(--g)}
'''
CARDS = ('  <div class="win scene promo" data-s="promo4"><div class="ph">IN THE SHOP</div><div class="pt">SARDONYX</div>'
         '<div class="stone" id="zsard"></div><div class="pd">Tumbled sardonyx · $24.99</div><div class="pu">CHOOSEYOURDESTINY.US</div></div>\n'
         '  <div class="win scene promo" data-s="promo5"><div class="ph">MEMBERS · $3.33 A MONTH</div><div class="pt" style="font-size:40px">THE METAPHYSICAL DAYPLANNER</div>'
         '<div class="cal" id="zcal">' + ''.join('<span>%d</span>' % d for d in range(1, 29)) + '</div>'
         '<div class="pd">Codes, loop, oracle orb, check-ins</div><div class="pu">CHOOSEYOURDESTINY.US/PAGES/DAYPLANNER</div></div>\n')
JS = ("{const zs=document.getElementById('zsard');if(zs){const f=Math.floor(t*12)%48;zs.style.backgroundPosition=(-(f%8)*600)+'px '+(-Math.floor(f/8)*600)+'px'}"
      "const cc=document.querySelectorAll('#zcal span');if(cc.length){const k=Math.floor(Math.max(0,t-seg[0])*7)%cc.length;cc.forEach((e,i)=>e.classList.toggle('on',i===k))}}\n ")

for d in sys.argv[1:]:
    h = glob.glob(os.path.join(d, '*.html'))[0]; p = glob.glob(os.path.join(d, '*-posts-*.md'))[0]
    s = open(h, encoding='utf-8').read()
    if 'data-s="promo4"' not in s:
        a = '.stage{perspective:1400px;'; assert s.count(a) == 1, h; s = s.replace(a, CSS.strip() + '\n' + a)
        a = '  <div class="win scene endc" data-s="end" id="endTxt"></div>'; assert s.count(a) == 1, h; s = s.replace(a, CARDS + a)
        a = " document.querySelectorAll('.scene').forEach(el=>el.classList.toggle('on',el.dataset.s.split(' ').includes(scene)));"
        assert s.count(a) == 1, h; s = s.replace(a, ' ' + JS + a.lstrip(' ') if False else JS + a)
    s, n = re.subn(r'("promos":\s*\[)[^\]]*(\])', r'\1"promo4","promo5","promo1"\2', s); assert n == 1, (h, n)
    open(h, 'w', encoding='utf-8').write(s)
    shutil.copy(SHEET, d)
    m = open(p, encoding='utf-8').read()
    if NEW_LINE not in m:
        assert m.count(OLD_LINE) == 1, p; m = m.replace(OLD_LINE, NEW_LINE); open(p, 'w', encoding='utf-8').write(m)
    print('ok', os.path.basename(d))
