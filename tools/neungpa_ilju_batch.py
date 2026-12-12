"""60 일주 data.json 을 한 번에 렌더(2장 + 광고 1장). 사용: python3 neungpa_ilju_batch.py ROOT [시작 끝]"""
import sys, os, json, asyncio
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'neungpa-extra', '_ads'))
from neungpa_ilju2 import build
from recolor import recolor, point_color
from PIL import Image
async def main(root, a, b):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width':1080,'height':1350})
        for i in range(a, b):
            out = f'{root}/i{i:02d}'; d = json.load(open(f'{out}/data.json'))
            for k, h in enumerate(build(d)):
                fn = os.path.abspath(f'{out}/p{k+1}.html'); open(fn, 'w').write(h)
                await pg.goto('file://'+fn); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{out}/0{k+1}.png')
            ad = os.path.join(HERE, '..', 'neungpa-extra', '_ads', f'ad{"ABC"[i%3]}.png')
            recolor(point_color(f'{out}/01.png'), f'{out}/03.png', ad)
            for k in (1, 2, 3):
                Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg', quality=90); os.remove(f'{out}/0{k}.png')
            for k in (1, 2): os.remove(f'{out}/p{k}.html')
        await br.close()
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else 60
asyncio.run(main(sys.argv[1], a, b))
