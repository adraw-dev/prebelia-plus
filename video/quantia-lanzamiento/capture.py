# -*- coding: utf-8 -*-
"""Captura la web REAL publicada (quantia-chat.pages.dev) para la escena web del video.
   python capture.py h|v  ->  assets/web_<fmt>/*.jpg + manifest.json
Escribe la pregunta, la envía y fotografía la respuesta real mientras se escribe.
"""
import asyncio, json, shutil, sys, time
from pathlib import Path

URL = "https://prebelia.pages.dev/"
PREGUNTA = sys.argv[2] if len(sys.argv) > 2 else "¿Cuánto dura la licencia de maternidad?"
SIZE = {"h": (1260, 767), "v": (760, 901)}
DSF = {"h": 1.5, "v": 1.9}
HERE = Path(__file__).resolve().parent


async def main(fmt):
    from playwright.async_api import async_playwright
    d = HERE / "assets" / f"web_{fmt}"
    d.mkdir(parents=True, exist_ok=True); [f.unlink() for f in d.glob("*")]
    w, h = SIZE[fmt]
    frames = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        page = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=DSF[fmt], color_scheme="dark")
        await page.goto(URL)
        await page.wait_for_function("document.querySelectorAll('#temasInicio *').length > 0", timeout=30000)
        await page.click('[data-tema="dark"]')
        await page.wait_for_timeout(1500)
        # congela las esferas del fondo (se mueven con requestAnimationFrame) para que no salten entre capturas
        await page.evaluate("window.requestAnimationFrame = () => 0; document.getAnimations().forEach(a => a.pause())")
        await page.wait_for_timeout(200)
        t0 = time.perf_counter()

        async def snap(tag):
            i = len(frames)
            await page.screenshot(path=str(d / f"{i:03d}.jpg"), type="jpeg", quality=92)
            nota = await page.evaluate("""() => { const e = document.querySelector('.nota');
              if (!e || !e.offsetParent) return null; const r = e.getBoundingClientRect();
              return [r.left, r.top, r.width, r.height]; }""")
            frames.append({"i": i, "tag": tag, "t": round(time.perf_counter() - t0, 3), "nota": nota})

        await snap("home")
        await page.click("#texto")
        for n in range(1, len(PREGUNTA) + 1, 2):
            await page.fill("#texto", PREGUNTA[:n]); await snap("type")
        await page.fill("#texto", PREGUNTA); await snap("type")
        await page.press("#texto", "Enter")
        await page.wait_for_timeout(450); await snap("sent")
        await page.wait_for_timeout(1300); await snap("thinking")
        # espera a que empiece a escribir la respuesta
        await page.wait_for_selector(".msg.ia .texto-ia", timeout=120000)
        last, still = None, 0
        while True:
            await snap("answer")
            txt = await page.eval_on_selector(".msg.ia:last-child .cuerpo-ia", "e => e.innerText")
            done = await page.query_selector(".msg.ia:last-child .acciones")
            if done and txt == last:
                still += 1
                if still >= 2: break
            last = txt
        frames.append({"final_text": last})
        await b.close()
    (d / "manifest.json").write_text(json.dumps(frames, ensure_ascii=False, indent=1), encoding="utf-8")
    print(fmt, len(frames) - 1, "capturas"); print(last)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
