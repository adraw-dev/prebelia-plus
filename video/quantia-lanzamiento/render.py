# -*- coding: utf-8 -*-
"""Render del video de Quantia (Playwright + ffmpeg).

  python render.py probe h 0.5 4 7.4 ...   -> out/probe_h.png (hoja de fotogramas)
  python render.py frames h A B [SUB]      -> out/frames_h/f_#####.png (fotogramas A..B-1 a 30 fps, SUB submuestras mezcladas)
  python render.py encode h                -> out/video_h_silent.mp4
  python render.py cues                    -> out/cues.json
Formatos: h = 1920x1080 (16:9), v = 1080x1920 (9:16).
"""
import asyncio, json, shutil, subprocess, sys, threading, functools, http.server, socketserver
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
FPS = 30
DUR = 30.0
PORT = 8771 + abs(hash(" ".join(sys.argv))) % 200
SIZE = {"h": (1920, 1080), "v": (1080, 1920)}
FF = shutil.which("ffmpeg") or "ffmpeg"


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=str(HERE))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


async def open_page(fmt):
    from playwright.async_api import async_playwright
    pw = await async_playwright().start()
    browser = await pw.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none", "--disable-threaded-animation"])
    w, h = SIZE[fmt]
    page = await browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    await page.goto(f"http://127.0.0.1:{PORT}/quantia.html?render=1&f={fmt}")
    await page.wait_for_function("window.ready === true", timeout=30000)
    await page.evaluate("document.fonts.ready")
    return pw, browser, page


async def shot(page, t, path):
    await page.evaluate(f"window.seek({t:.5f})")
    await page.evaluate("new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
    await page.screenshot(path=str(path), type="png", clip=None)


async def probe(fmt, times):
    d = OUT / f"probe_{fmt}"
    shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    pw, browser, page = await open_page(fmt)
    for i, t in enumerate(times):
        await shot(page, t, d / f"p_{i:03d}.png")
    await browser.close(); await pw.stop()
    cols = 4 if fmt == "h" else 6
    rows = -(-len(times) // cols)
    scale = "480:-1" if fmt == "h" else "300:-1"
    labels = ",".join([])
    subprocess.run([FF, "-v", "error", "-y", "-framerate", "1", "-i", str(d / "p_%03d.png"), "-vf",
                    f"scale={scale},tile={cols}x{rows}:padding=6:color=white", "-frames:v", "1", str(OUT / f"probe_{fmt}.png")], check=True)
    print("tiempos:", times)


async def frames(fmt, a, b, sub):
    d = OUT / f"frames_{fmt}"; d.mkdir(parents=True, exist_ok=True)
    s = OUT / f"sub_{fmt}_{a}"; shutil.rmtree(s, ignore_errors=True); s.mkdir(parents=True)
    pw, browser, page = await open_page(fmt)
    shutter = 0.5
    for n in range(a, b):
        if sub <= 1:
            await shot(page, n / FPS, d / f"f_{n:05d}.png")
            continue
        parts = []
        for k in range(sub):
            t = (n + (k / sub - 0.5) * shutter) / FPS
            p = s / f"s_{k}.png"
            await shot(page, max(0, min(DUR, t)), p)
            parts.append(p)
        # mezcla de submuestras (desenfoque de movimiento tipo obturador 180°)
        ins = []
        for p in parts: ins += ["-i", str(p)]
        subprocess.run([FF, "-v", "error", "-y", *ins, "-filter_complex",
                        f"{''.join(f'[{i}:v]' for i in range(sub))}mix=inputs={sub}", str(d / f"f_{n:05d}.png")], check=True)
        if n % 60 == 0: print(fmt, n, flush=True)
    await browser.close(); await pw.stop()
    shutil.rmtree(s, ignore_errors=True)


def encode(fmt):
    d = OUT / f"frames_{fmt}"
    n = len(list(d.glob("f_*.png")))
    assert n == int(DUR * FPS), f"faltan fotogramas: {n} de {int(DUR * FPS)}"
    subprocess.run([FF, "-v", "error", "-y", "-framerate", str(FPS), "-i", str(d / "f_%05d.png"),
                    "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p",
                    "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-movflags", "+faststart", str(OUT / f"video_{fmt}_silent.mp4")], check=True)
    print("ok", OUT / f"video_{fmt}_silent.mp4")


async def dump_cues():
    pw, browser, page = await open_page("h")
    cues = await page.evaluate("window.CUES")
    await browser.close(); await pw.stop()
    (OUT / "cues.json").write_text(json.dumps(cues, indent=0), encoding="utf-8")
    print(len(cues), "pistas")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    cmd = sys.argv[1]
    httpd = serve() if cmd != "encode" else None
    if cmd == "probe":
        asyncio.run(probe(sys.argv[2], [float(x) for x in sys.argv[3:]]))
    elif cmd == "frames":
        asyncio.run(frames(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1))
    elif cmd == "encode":
        encode(sys.argv[2])
    elif cmd == "cues":
        asyncio.run(dump_cues())
