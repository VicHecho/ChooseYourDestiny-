import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for name,(w,h,s) in {'phone':(360,780,3),'desktop':(1280,720,2)}.items():
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=s);pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file:///home/claude/zgen/cap-engine-20261222.html');await pg.wait_for_timeout(1500)
      await pg.click('#bPrint');await pg.wait_for_timeout(700);await pg.click('#bPause')
      await pg.evaluate("document.querySelector('.ctl').style.display='none'");await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'/home/claude/zgen/cap-kit/capricorn-pixel-{name}-20261222.png')
    print(errs);await b.close()
asyncio.run(m())
