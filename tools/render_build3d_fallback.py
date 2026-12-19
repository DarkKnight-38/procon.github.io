"""Renders the static fallback picture for the homepage concept building.
Run after build.py:  python3 render_build3d_fallback.py <site folder>
Needs Playwright with Chrome (pip install playwright). Optional: the committed PNG works as is."""
import base64, os, sys
from playwright.sync_api import sync_playwright

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
out = os.path.join(root, "assets", "img", "build3d", "complete.png")
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=1)
    pg.goto("file://" + os.path.join(root, "index.html"))
    pg.wait_for_function("window.__procon3d")
    pg.evaluate("""() => { const v = document.querySelector('.build3d__view'); v.style.width = '1200px'; v.style.height = '760px'; v.style.minHeight = '0'; window.dispatchEvent(new Event('resize')); }""")
    pg.wait_for_timeout(400)
    data = pg.evaluate("() => { window.__procon3d.set(5); return document.querySelector('.build3d__canvas').toDataURL('image/png'); }")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(base64.b64decode(data.split(",", 1)[1]))
    try:  # shrink the file: a 160-colour palette is plenty for flat shading
        from PIL import Image
        Image.open(out).convert("RGBA").quantize(colors=160, method=Image.Quantize.FASTOCTREE).save(out)
    except ImportError:
        pass
    print("wrote", out)
