import asyncio
from playwright.async_api import async_playwright
U='http://127.0.0.1:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        await pg.goto(U,wait_until='load');await pg.wait_for_timeout(1500)
        await pg.get_by_text('Entrar en el aula').first.click();await pg.wait_for_timeout(1500)
        await pg.get_by_role('button',name='Lengua').first.click();await pg.wait_for_timeout(1500)
        await pg.get_by_text('Tercer ciclo').first.click();await pg.wait_for_timeout(800)
        await pg.get_by_text('Competencia específica 5').first.click();await pg.wait_for_timeout(700)
        await pg.get_by_text('Análisis del criterio 5.1').first.click();await pg.wait_for_timeout(900)
        await pg.get_by_text('Descargar PDF').first.scroll_into_view_if_needed();await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/caps/06_ficha_descargar_pdf.png')
        await pg.screenshot(path='/tmp/caps/05_lengua_ciclo.png')
        await b.close()
asyncio.run(main())
