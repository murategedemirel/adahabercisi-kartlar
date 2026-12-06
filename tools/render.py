import html, json, sys
from playwright.sync_api import sync_playwright

CARDS = json.load(open(sys.argv[1], encoding="utf-8"))

TPL = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;background:#111;color:#fff;font-family:'Inter',sans-serif}
.c{width:1080px;height:1350px;padding:64px 72px 56px;display:flex;flex-direction:column;gap:38px;position:relative}
.chips{margin-top:auto !important}
.bar{position:absolute;left:0;top:0;right:0;height:14px;background:%(region_color)s}
.top{display:flex;justify-content:space-between;align-items:center}
.logo{font-family:'Inter Display','Inter',sans-serif;font-size:46px;font-weight:800;letter-spacing:-1.5px}
.logo span{font-weight:500}.logo i{font-style:normal;color:#D7141A}
.date{padding:10px 20px;border-radius:999px;border:2px solid #333;font-size:26px;font-weight:600;color:#D6D6D6}
.chips{display:flex;gap:12px;margin-top:20px}
.chip{height:64px;padding:0 26px;border-radius:14px;display:flex;align-items:center;font-size:27px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase}
h1{margin:0;font-family:'Inter Display','Inter',sans-serif;font-size:%(hsize)spx;line-height:1.06;font-weight:800;letter-spacing:-1.5px}
p{margin:0;font-size:33px;line-height:1.42;color:#D6D6D6}
.q{padding:28px 30px;border-radius:24px;border:2px solid #3A3A3A;display:flex;flex-direction:column;gap:14px}
.qk{font-size:22px;font-weight:800;letter-spacing:2px;color:#FF6B6F;text-transform:uppercase}
.qt{font-family:'Inter Display','Inter',sans-serif;font-size:36px;line-height:1.22;font-weight:700}
.qb{font-size:24px;color:#BDBDBD}.qb b{color:#fff}
.foot{margin-top:auto;padding-top:26px;border-top:2px solid #2A2A2A;display:flex;justify-content:space-between;align-items:center;font-size:24px;color:#BDBDBD}
.lang{padding:6px 12px;border-radius:10px;border:2px solid #444;font-weight:700;color:#fff;letter-spacing:1px;margin-right:14px}
</style></head><body><div class="c"><div class="bar"></div>
<div class="top"><div class="logo">ada<span>habercisi</span><i>.</i></div><div class="date">%(date)s</div></div>
<div class="chips"><span class="chip" style="background:%(region_color)s;color:%(region_ink)s;border:2px solid #555">%(region)s</span><span class="chip" style="background:#fff;color:#111">%(topic)s</span></div>
<h1>%(title)s</h1>
<p>%(summary)s</p>
%(quote_html)s
<div class="foot"><span>Kaynak: %(source)s</span><span><span class="lang">TR · EN · ΕΛ · РУ</span><b style="color:#fff">adahabercisi.com</b></span></div>
</div></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for c in CARDS:
        e = {k: html.escape(str(v)) for k, v in c.items() if isinstance(v, str)}
        q = ""
        if c.get("quote"):
            q = ('<div class="q"><span class="qk">Ne dedi?</span><span class="qt">“%s”</span>'
                 '<span class="qb"><b>%s</b> · %s</span></div>') % (
                html.escape(c["quote"]), html.escape(c["quote_by"]), html.escape(c["quote_note"]))
        e.update(quote_html=q, hsize=str(c.get("hsize", 74)))
        pg.set_content(TPL % e)
        pg.wait_for_timeout(300)
        over = pg.evaluate("document.querySelector('.c').scrollHeight > 1350")
        pg.screenshot(path=c["file"], full_page=False)
        print(c["file"], "TAŞMA!" if over else "ok")
    b.close()
