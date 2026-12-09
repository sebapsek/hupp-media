import sys,asyncio
from playwright.async_api import async_playwright
async def main(files):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for f in files:
            await pg.goto('file://'+__import__('os').getcwd()+'/'+f); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path='out/'+f.replace('.html','.png'))
        await b.close()
asyncio.run(main(sys.argv[1:]))
