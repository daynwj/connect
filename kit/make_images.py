# Created: 2026-12-31 · Written for: Opus 5.6 · Replaces: none (new)
# Builds the four "Connect with me" images. The slide backgrounds are the Built to Bend images from the ai repo.
# Usage: python3 kit/make_images.py /path/to/ai   (needs playwright; run it from the connect repo)
import base64, re, sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent; root = here.parent
pat = pathlib.Path(sys.argv[1]) / "assets/img/pattern"
b64 = lambda p, t: f"data:{t};base64," + base64.b64encode(p.read_bytes()).decode()
photo = b64(root / "dayn.jpg", "image/jpeg")
face = re.search(r"@font-face\{.*?\}", (root / "index.html").read_text()).group(0)
qr = (here / "qr.svg").read_text()
band = (root / "pattern.svg").read_text()
LINE = "Giving customer success teams time back through programs and AI."

def page(shape, dark):
    bg, ink, sub = ("#002239", "#fff", "#C0C5CC") if dark else ("#fff", "#14161A", "#2b2e33")
    css = f"""{face} *{{box-sizing:border-box;margin:0}} body{{width:{1920 if shape=='slide' else 1080}px;height:1080px;position:relative;overflow:hidden;
      background:{bg};color:{ink};font-family:Inter,system-ui,sans-serif}} h1{{font:700 92px/1 "Space Grotesk";letter-spacing:-3px}} h1 b{{color:#D40000}}
      .ph{{border-radius:50%;display:block;border:9px solid {bg};box-shadow:0 0 0 9px #F2A65A}}
      .q{{background:#fff;color:#14161A;border-top:14px solid #D40000;padding:26px 26px 30px;text-align:center;font-weight:600}} .q svg{{display:block;width:100%;height:auto}}"""
    card = f'<div class="q">{qr}<p>Scan to connect<br>daynwj.github.io/connect</p></div>'
    if shape == "slide":
        img = b64(pat / ("slide-section-dark.png" if dark else "slide-title.png"), "image/png")
        css += f"""body{{background:url({img}) 0 0/1920px 1080px}} .l{{position:absolute;left:110px;top:0;height:1080px;width:800px;display:flex;flex-direction:column;justify-content:center}}
          .ph{{width:330px;height:330px;margin:0 0 56px 9px}} .t{{font-size:38px;line-height:1.4;margin-top:28px;color:{sub};max-width:720px}}
          .q{{position:absolute;right:130px;top:50%;transform:translateY(-50%);width:580px;font-size:29px;line-height:1.4}}"""
        body = f'<div class="l"><img class="ph" src="{photo}"><h1>Dayn Johnson<b>.</b></h1><p class="t">{LINE}</p></div>{card}'
    else:
        # On navy, the straight navy bars turn silver, like the dark slide backgrounds.
        b = band.replace("#002239", "#C0C5CC") if dark else band
        css += f""".b svg{{display:block;width:1080px;height:250px}} .ph{{position:absolute;left:80px;top:130px;width:240px;height:240px}} h1{{position:absolute;left:372px;top:290px;font-size:84px}}
          .t{{position:absolute;left:80px;top:470px;width:360px;font-size:34px;line-height:1.42;color:{sub}}}
          .q{{position:absolute;right:80px;top:440px;width:500px;font-size:26px;line-height:1.4;{'' if dark else 'border:1px solid #E4E6EA;border-top:14px solid #D40000;'}}}"""
        body = f'<div class="b">{b}</div><img class="ph" src="{photo}"><h1>Dayn Johnson<b>.</b></h1><p class="t">{LINE}</p>{card}'
    return f"<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body>{body}"

with sync_playwright() as p:
    b = p.chromium.launch()
    for shape, w in (("slide", 1920), ("square", 1080)):
        for dark in (False, True):
            pg = b.new_page(viewport={"width": w, "height": 1080}); pg.set_content(page(shape, dark)); pg.wait_for_timeout(300)
            pg.screenshot(path=str(here / f"connect-{shape}-{'dark' if dark else 'light'}.png"))
