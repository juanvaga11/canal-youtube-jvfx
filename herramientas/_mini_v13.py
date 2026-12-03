"""Miniatura del video 13 (1280x720), estilo de la serie."""
import base64, os
from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.abspath(__file__)) + "/../"
jv = base64.b64encode(open(R + "marca/jv.png", "rb").read()).decode()

html = f"""<html><head><style>
body{{margin:0;width:1280px;height:720px;background:radial-gradient(circle at 70% 40%,#2a2108 0%,#0b0b0b 60%);font-family:'Inter';overflow:hidden;position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:64px 64px}}
.pill{{position:absolute;left:58px;top:70px;background:#E6C25A;color:#111;font-weight:900;font-size:34px;padding:14px 32px;border-radius:40px}}
.t{{position:absolute;left:58px;top:150px;font-weight:900;font-size:104px;line-height:1.02;color:#fff;letter-spacing:-2px}}
.v{{color:#22C55E}} .r{{color:#EF4444}} .o{{color:#E6C25A}}
.logo{{position:absolute;left:62px;bottom:50px;display:flex;align-items:center;gap:22px;color:#fff;font-weight:900;font-size:42px}}
.logo img{{height:120px}}
svg{{position:absolute;right:40px;top:110px}}
.tag{{font-weight:900;font-size:34px}}
</style></head><body><div class="grid"></div>
<div class="pill">MÓDULO 2 · ESTRUCTURA</div>
<div class="t">MÁXIMOS<br>Y <span class="o">MÍNIMOS</span><br><span style="font-size:70px">cómo leer la <span class="v">estructura</span></span></div>
<svg width="470" height="470" viewBox="0 0 470 470">
<polyline points="20,420 120,290 180,350 290,190 350,250 450,60" fill="none" stroke="#22C55E" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="290" cy="190" r="16" fill="#22C55E"/><circle cx="350" cy="250" r="16" fill="#E6C25A"/><circle cx="450" cy="60" r="18" fill="#22C55E"/><circle cx="180" cy="350" r="16" fill="#E6C25A"/>
<text x="250" y="165" fill="#22C55E" class="tag" font-family="Inter" font-weight="900" font-size="38">HH</text>
<text x="330" y="305" fill="#E6C25A" font-family="Inter" font-weight="900" font-size="38">HL</text>
<text x="160" y="405" fill="#E6C25A" font-family="Inter" font-weight="900" font-size="38">HL</text>
<text x="380" y="45" fill="#22C55E" font-family="Inter" font-weight="900" font-size="38">HH</text>
</svg>
<div class="logo"><img src="data:image/png;base64,{jv}"><span>JulianVal<span class="o">.fx</span></span></div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.set_content(html); pg.wait_for_timeout(200)
    pg.screenshot(path=R + "publicar/v13_miniatura.jpg", type="jpeg", quality=92); b.close()
print("ok")
