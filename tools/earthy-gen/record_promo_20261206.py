# "What's new at Choose Your Destiny" promo: drives the real PROVISIONS.EXE desktop with a scripted cursor and
# overlay cards, recorded in real time by Playwright. Usage: python3 record_promo_20261206.py <W> <H> <out.webm>
import asyncio, sys
from playwright.async_api import async_playwright
W, H, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
V = H > W
FS = 1.0 if not V else 1.35

OVERLAY = r"""
(() => {
const V = %s, S = %s;
const css = `
#pcard,#pcap{zoom:.667}
#pc{position:fixed;z-index:99999;left:0;top:0;width:28px;height:28px;pointer-events:none;transition:transform .7s cubic-bezier(.4,.1,.2,1)}
#pcap{position:fixed;z-index:99990;left:50%%;bottom:${V?150:84}px;transform:translateX(-50%%);max-width:${V?960:1400}px;background:#ffffe1;border:3px solid #000;
 box-shadow:6px 6px 0 rgba(0,0,0,.45);padding:${14*S}px ${24*S}px;font:bold ${30*S}px/1.25 Tahoma,'Liberation Sans',Arial;color:#000;text-align:center;display:none}
#pcard{position:fixed;inset:0;z-index:99980;display:none;align-items:center;justify-content:center;background:#000}
#pcard .in{text-align:center;color:#fff;font-family:Tahoma,'Liberation Sans',Arial;padding:40px}
#pcard h1{font-size:${(V?96:84)}px;letter-spacing:3px;line-height:1.05;margin:0 0 18px;text-shadow:4px 4px 0 #003c3c}
#pcard p{font-size:${(V?40:34)}px;margin:10px 0;opacity:.95}
#pcard .k{color:#ffd86b;font-size:${(V?34:28)}px;letter-spacing:6px}
#pcard img.logo{width:${V?860:900}px;filter:drop-shadow(0 0 18px rgba(18,56,255,.85))}
#pcard .row{display:flex;gap:18px;justify-content:center;flex-wrap:wrap;margin-top:24px}
#pcard .row img{border:5px solid #fff;box-shadow:8px 8px 0 rgba(0,0,0,.45);opacity:0;transform:translateY(40px);transition:all .6s}
#pcard .row img.on{opacity:1;transform:none}
`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const c=document.createElement('div');c.id='pc';c.innerHTML='<svg viewBox="0 0 12 19" width="28" height="44"><path d="M0 0v16l4-4 3 7 3-1-3-7h5z" fill="#fff" stroke="#000"/></svg>';document.body.appendChild(c);
const cap=document.createElement('div');cap.id='pcap';document.body.appendChild(cap);
const card=document.createElement('div');card.id='pcard';document.body.appendChild(card);
window.P={
 cap(t){cap.style.display=t?'block':'none';cap.textContent=t||''},
 card(html,bg){card.innerHTML='<div class="in">'+html+'</div>';card.style.background=bg||'#000';card.style.display=html?'flex':'none'},
 pop(){card.querySelectorAll('.row img').forEach((e,i)=>setTimeout(()=>e.classList.add('on'),i*350))},
 move(sel){const e=typeof sel==='string'?document.querySelector(sel):sel;if(!e)return false;const r=e.getBoundingClientRect();c.style.transform='translate('+(r.left+r.width/2)+'px,'+(r.top+r.height/2)+'px)';return true},
 clean(){document.querySelectorAll('.w').forEach(w=>{if(w.id&&w.id!=='start'&&w.id!=='shut')w.remove()});for(const k in openW)delete openW[k];document.getElementById('tasks').innerHTML=''}
};
})()
""" % ('true' if V else 'false', FS)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': int(W/1.5), 'height': int(H/1.5)}, record_video_dir='/home/claude/zgen/promo/rec', record_video_size={'width': W, 'height': H})
        pg = await ctx.new_page()
        await pg.goto('file:///home/claude/zgen/promo/prov.html'); await pg.wait_for_timeout(600)
        await pg.evaluate(OVERLAY)
        ev = pg.evaluate; wait = pg.wait_for_timeout
        async def dbl(sel, label=None):
            await ev(f"P.move({sel!r})"); await wait(800)
            await ev(f"(()=>{{const e=document.querySelector({sel!r});e.dispatchEvent(new MouseEvent('dblclick',{{bubbles:true}}));e.click()}})()"); await wait(500)
        async def clk(js_sel_expr):
            await ev(f"P.move({js_sel_expr})"); await wait(800)
            await ev(f"{js_sel_expr}.click()"); await wait(400)
        await ev("P.clean()")
        # 1 · hook
        await ev("""P.card('<img class="logo" src="cyd-wordmark-glow-20261201.png"><div class="k" style="margin-top:30px">WHAT’S NEW</div>')"""); await wait(2600)
        # 2 · the show
        await ev("""P.card('<div class="k">NEW DAILY SERIES</div><h1>EARTHY<br>PROVISIONS</h1><p>The stones and plants of the Earth,<br>and the groups and cultures who used them.</p><div class="row">'+['ep_3.jpg','ep_20.jpg','ep_40.jpg','ep_75.jpg'].map(s=>'<img src="'+s+'" style="height:%dpx">').join('')+'</div><p style="margin-top:26px">Episode 0 out now · new episodes daily</p>','#004f4f');P.pop()""" % (560 if V else 330)); await wait(6500)
        # 3 · the desktop
        await ev("P.card('')"); await ev("P.cap('PROVISIONS.EXE · the Earthy Provisions interactive experience')"); await wait(2600)
        await ev("P.cap('Double-click a folder: Stones, Herbs, Cultures')")
        await dbl('#icons .ico:nth-child(2)'); await wait(900)
        await dbl('#herbs tr.row'); await wait(1800)
        await ev("P.cap('Every plant gets a full-color specimen, from real botanical plates')"); await wait(2200)
        await clk("document.querySelector('[data-vw=px]')"); await ev("P.cap('…or flip to the pixel view')"); await wait(1600)
        await clk("document.querySelector('[data-vw=sp]')"); await wait(600)
        await ev("P.cap('Names, look-alikes, scripture and more, tab by tab')")
        await clk("[...document.querySelectorAll('.tab')].find(b=>b.textContent.includes('Tell apart'))"); await wait(2200)
        await clk("[...document.querySelectorAll('.tab')].find(b=>b.textContent.includes('Scripture'))"); await wait(2400)
        await ev("P.cap('🔒 New files unlock as each episode airs')")
        await clk("[...document.querySelectorAll('.tab')].find(b=>b.textContent.includes('Plateau'))"); await wait(2600)
        await ev("P.cap('Cultures, A to Z')"); await dbl('#icons .ico:nth-child(3)'); await wait(3000)
        await ev("P.cap('LOCATOR.EXE plots where every use comes from')"); await dbl('#icons .ico:nth-child(4)'); await wait(1200)
        await clk("[...document.querySelectorAll('#locator [data-k]')].find(b=>b.dataset.k==='hopi')"); await wait(2400)
        await ev("P.cap('And the stones are coming too')"); await dbl('#icons .ico:nth-child(1)'); await wait(800)
        await dbl('#stones tr.row'); await wait(2800)
        await ev("P.cap('')")
        # 4 · wallpapers
        await ev("""P.card('<div class="k">FREE · ALWAYS</div><h1>NEW WALLPAPERS</h1><p>Desktop and phone · still and animated</p><div class="row">'+['w1.jpg','w2.jpg','w3.jpg','w4.jpg','g1.gif'].map((s,i)=>'<img src="'+s+'" style="height:'+(i<2?%d:%d)+'px">').join('')+'</div>','#004f4f');P.pop()""" % ((300, 520) if V else (230, 400))); await wait(6500)
        # 5 · end
        await ev("""P.card('<img src="vic-doodle-20261204.png" style="width:%dpx;filter:drop-shadow(0 0 10px rgba(255,154,60,.45))"><h1 style="margin-top:20px">Open the files yourself</h1><p style="color:#ffd86b">chooseyourdestiny.us</p><p>Earthy Provisions · new episodes daily</p><img src="cyd-qr-20261204.png" style="width:%dpx;margin-top:24px;border:8px solid #fff;image-rendering:pixelated">')""" % ((520, 300) if V else (380, 200))); await wait(5000)
        await pg.close(); await ctx.close()
        vid = [f for f in __import__('os').listdir('/home/claude/zgen/promo/rec')]
        await b.close()
    import os, glob, shutil
    newest = max(glob.glob('/home/claude/zgen/promo/rec/*.webm'), key=os.path.getmtime)
    shutil.move(newest, OUT); print('saved', OUT)
asyncio.run(main())
