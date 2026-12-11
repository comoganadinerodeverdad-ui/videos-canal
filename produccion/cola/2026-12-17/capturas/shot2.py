import asyncio
from playwright.async_api import async_playwright
U='http://127.0.0.1:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        await pg.goto(U,wait_until='load');await pg.wait_for_timeout(2000)
        await pg.screenshot(path='/tmp/caps/01_portada.png')
        await pg.get_by_text('Entrar en el aula').first.click();await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/tmp/caps/02_aula_zonas.png')
        await pg.get_by_role('button',name='Menú').click();await pg.wait_for_timeout(900)
        await pg.screenshot(path='/tmp/caps/03_menu.png')
        await pg.get_by_role('button',name='Lengua').first.click();await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/tmp/caps/04_lengua.png')
        print(await pg.inner_text('body')[:0] if False else (await pg.inner_text('body'))[:700])
        await b.close()
asyncio.run(main())
