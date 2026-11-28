"""Gera os SVGs do perfil (assets/). Texto convertido em contorno para render idêntico no GitHub."""
import random
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = {}
VAR_FONT = "fonts/archivo-latin-wdth-normal.woff2"
INSTANCES = {"display": {"wdth": 125, "wght": 700}, "text": {"wdth": 100, "wght": 500}, "textx": {"wdth": 112, "wght": 600}}


def prepare_fonts():
    """Gera as instâncias estáticas da Archivo (largura e peso fixos) a partir da fonte variável."""
    import os
    from fontTools.varLib.instancer import instantiateVariableFont
    for name, loc in INSTANCES.items():
        path = f"fonts/archivo-{name}.ttf"
        if not os.path.exists(path):
            inst = instantiateVariableFont(TTFont(VAR_FONT), loc)
            inst.flavor = None
            inst.save(path)


def font(name):
    if name not in FONTS:
        path = f"fonts/archivo-{name}.ttf"
        blob = hb.Blob.from_file_path(path)
        FONTS[name] = (hb.Font(hb.Face(blob)), TTFont(path))
    return FONTS[name]


def text_path(s, name, size, x, y, tracking=0.0):
    """Retorna (d, largura) do texto s com baseline em (x, y)."""
    hbf, tt = font(name)
    upem = tt["head"].unitsPerEm
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(hbf, buf, {"kern": True, "liga": True})
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    cx = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + (cx + pos.x_offset) * scale, y - pos.y_offset * scale))
        gs[gname].draw(tp)
        cx += pos.x_advance + tracking * upem
    return pen.getCommands(), (cx - tracking * upem) * scale


THEMES = {
    "dark": dict(bg="#0F1B1E", ink="#E4ECE9", muted="#9DB3AE", aco="#4E8F8A", sinal="#F0A43A", vazio="#3A5154"),
    "light": dict(bg="#F2F4F1", ink="#12201E", muted="#4A5E5A", aco="#3C7A75", sinal="#A85A06", vazio="#B3C1BD"),
}


def mark(x, y, s, ink, sinal):
    """Monograma EC: E quadrado (dado), C arredondado; barra do meio do E em âmbar (o sinal)."""
    def r(px, py, w, h):
        return f'<rect x="{x+px*s:.2f}" y="{y+py*s:.2f}" width="{w*s:.2f}" height="{h*s:.2f}"/>'
    e = r(0, 0, 12, 64) + r(12, 0, 26, 12) + r(12, 52, 26, 12)
    bar = r(12, 26, 20, 12)
    c_pts = "M84 0H66A16 16 0 0 0 50 16V48A16 16 0 0 0 66 64H84V52H66A4 4 0 0 1 62 48V16A4 4 0 0 1 66 12H84Z"
    c = f'<path transform="translate({x:.2f} {y:.2f}) scale({s})" d="{c_pts}"/>'
    return f'<g fill="{ink}">{e}{c}</g><g fill="{sinal}">{bar}</g>'


STYLE = """<style>
@keyframes sinal{0%,100%{opacity:1}50%{opacity:.28}}
@keyframes leito{0%,42%{opacity:1}50%,86%{opacity:0}94%,100%{opacity:1}}
.s{animation:sinal 3.6s ease-in-out infinite}
.l{animation:leito 12s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.s,.l{animation:none}}
</style>"""


def census(x0, y0, t, cols=12, rows=12, cell=16, gap=6):
    rnd = random.Random(1951)  # determinístico: mesmo desenho nos dois temas
    out_vazio, out_aco, out_swap, out_sinal = [], [], [], []
    n = 0
    for row in range(rows):
        for col in range(cols):
            x = x0 + col * (cell + gap)
            y = y0 + row * (cell + gap)
            rect = f'x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3"'
            v = rnd.random()
            if v < 0.2:
                out_vazio.append(f'<rect {rect}/>')
            elif v < 0.255:
                n += 1
                out_sinal.append(f'<rect class="s" style="animation-delay:-{(n*0.53)%3.6:.2f}s" {rect}/>')
            elif v < 0.34:
                out_vazio.append(f'<rect {rect}/>')
                out_swap.append(f'<rect class="l" style="animation-delay:-{rnd.random()*12:.2f}s" {rect}/>')
            else:
                out_aco.append(f'<rect {rect}/>')
    return (
        f'<g aria-hidden="true">'
        f'<g fill="none" stroke="{t["vazio"]}" stroke-width="1.5">{"".join(r.replace("/>", " x-v=\"1\"/>") for r in out_vazio)}</g>'
        f'<g fill="{t["aco"]}">{"".join(out_aco)}{"".join(out_swap)}</g>'
        f'<g fill="{t["sinal"]}">{"".join(out_sinal)}</g></g>'
    ).replace(' x-v="1"', "")


def banner(theme):
    t = THEMES[theme]
    W, H = 1280, 400
    name_d, name_w = text_path("Ernesto Brito Costa", "display", 70, 72, 252, tracking=-0.012)
    role_d, _ = text_path("Full Stack Developer", "textx", 28, 74, 302)
    org_d, org_w = text_path("Hospital Beneficente Portuguesa do Pará · Belém", "text", 22, 74, 340)
    assert name_w < 840 and org_w < 840, (name_w, org_w)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Ernesto Brito Costa, Full Stack Developer</title>
<desc id="d">Hospital Beneficente Portuguesa do Pará, Belém. Ao lado, uma grade de leitos com ocupação mudando em tempo real.</desc>
{STYLE}
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
{mark(74, 72, 0.78, t["ink"], t["sinal"])}
<path fill="{t["ink"]}" d="{name_d}"/>
<path fill="{t["ink"]}" d="{role_d}"/>
<path fill="{t["muted"]}" d="{org_d}"/>
{census(946, 72, t)}
</svg>
'''


def monogram():
    t = THEMES["dark"]
    s = 3.3
    w, h = 84 * s, 64 * s
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-labelledby="t">
<title id="t">Monograma EC de Ernesto Costa</title>
<rect width="512" height="512" fill="{t["bg"]}"/>
{mark((512 - w) / 2, (512 - h) / 2, s, t["ink"], t["sinal"])}
</svg>
'''


if __name__ == "__main__":
    import os
    prepare_fonts()
    os.makedirs("assets", exist_ok=True)
    for th in THEMES:
        open(f"assets/header-{th}.svg", "w", encoding="utf-8").write(banner(th))
    open("assets/monogram.svg", "w", encoding="utf-8").write(monogram())
    print("ok")
