import asyncio,sys
from playwright.async_api import async_playwright
port=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{port}/");await pg.wait_for_timeout(800)
        for i in range(6): await pg.check(f"[data-i='{i}']");await pg.wait_for_timeout(150)
        await pg.goto(f"http://localhost:{port}/#map");await pg.wait_for_timeout(800)
        await pg.click("[data-ms='musa']");await pg.wait_for_timeout(500)
        print("dots",await pg.locator(".mdot").count())
        await pg.screenshot(path=f"shots/map{port}.png")
        await pg.click(".mrow[data-j='16'] .seg >> nth=1");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"shots/map{port}b.png")
        await pg.click("#mRead");await pg.wait_for_timeout(800);print("verses",await pg.locator(".vs").count())
        print("errors",errs);await b.close()
asyncio.run(main())
