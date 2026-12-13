import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/#threads");await pg.wait_for_timeout(800)
        await pg.click("[data-cat='1']");await pg.wait_for_timeout(300)
        await pg.screenshot(path="shots/people.png")
        await pg.click("[data-th='kahf'][data-pi='0']");await pg.wait_for_timeout(800)
        print("kahf verses",await pg.locator(".vs").count())
        await pg.click("#rBack");await pg.click("[data-cat='2']");await pg.wait_for_timeout(300)
        print("seerah cards",await pg.locator("#v-threads .card").count(),"errors",errs)
        await b.close()
asyncio.run(main())
