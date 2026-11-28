"""Gera assets/avatar.png (800x800) com anel da marca e assets/avatar-preview.png simulando o corte do GitHub.

Uso:
    pip install pillow --break-system-packages
    python scripts/make_avatar.py
    python scripts/make_avatar.py --foco-x 0.5 --foco-y 0.38 --zoom 0.72

--foco-x / --foco-y: centro do rosto na foto original, de 0 a 1 (0,0 = canto superior esquerdo).
--zoom: lado do recorte em fração do lado menor da foto (1 = o maior quadrado possível).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

ENTRADA = Path("assets/source/foto.jpg")
SAIDA = Path("assets/avatar.png")
PREVIEW = Path("assets/avatar-preview.png")

LADO = 800
ANEL = 16             # espessura do anel em px (14 a 18)
RESPIRO = 6           # espaço transparente entre o anel e a foto
COR_ANEL = (37, 99, 235, 255)    # #2563EB, azul principal da marca
SS = 4                # supersampling para bordas suaves


def recorte_quadrado(img, foco_x, foco_y, zoom):
    w, h = img.size
    lado = int(min(w, h) * zoom)
    cx, cy = foco_x * w, foco_y * h
    x0 = int(min(max(cx - lado / 2, 0), w - lado))
    y0 = int(min(max(cy - lado / 2, 0), h - lado))
    return img.crop((x0, y0, x0 + lado, y0 + lado))


def mascara_circulo(lado_ss, raio_ss):
    m = Image.new("L", (lado_ss, lado_ss), 0)
    c = lado_ss / 2
    ImageDraw.Draw(m).ellipse((c - raio_ss, c - raio_ss, c + raio_ss, c + raio_ss), fill=255)
    return m


def gerar_avatar(foto):
    big = LADO * SS
    raio_ext = big / 2                       # o anel encosta na borda do círculo inscrito
    raio_int = raio_ext - ANEL * SS
    raio_foto = raio_int - RESPIRO * SS

    camada = Image.new("RGBA", (big, big), (0, 0, 0, 0))

    # anel: disco externo menos disco interno
    anel = Image.new("RGBA", (big, big), COR_ANEL)
    m_anel = mascara_circulo(big, raio_ext)
    m_anel.paste(0, mask=mascara_circulo(big, raio_int))
    camada.paste(anel, (0, 0), m_anel)

    # foto dentro do círculo menor, com o respiro transparente em volta
    d = int(raio_foto * 2)
    off = int((big - d) / 2)
    foto_ss = foto.convert("RGBA").resize((d, d), Image.LANCZOS)
    m_foto = mascara_circulo(d, d / 2)
    camada.paste(foto_ss, (off, off), m_foto)

    return camada.resize((LADO, LADO), Image.LANCZOS)


def gerar_preview(avatar):
    """Corte circular como o GitHub mostra, nos temas claro e escuro, em 260 px e 40 px."""
    temas = [((255, 255, 255, 255), (31, 35, 40, 255)), ((13, 17, 23, 255), (240, 246, 252, 255))]
    pv = Image.new("RGBA", (2 * 380, 340), (0, 0, 0, 0))
    for i, (fundo, _) in enumerate(temas):
        bloco = Image.new("RGBA", (380, 340), fundo)
        for tamanho, pos in ((260, (30, 40)), (40, (310, 150))):
            av = avatar.resize((tamanho, tamanho), Image.LANCZOS)
            mask = Image.new("L", (tamanho * SS, tamanho * SS), 0)
            ImageDraw.Draw(mask).ellipse((0, 0, tamanho * SS - 1, tamanho * SS - 1), fill=255)
            mask = mask.resize((tamanho, tamanho), Image.LANCZOS)
            alpha = Image.composite(av.getchannel("A"), Image.new("L", av.size, 0), mask)
            av.putalpha(alpha)
            bloco.alpha_composite(av, pos)
        pv.paste(bloco, (i * 380, 0))
    return pv


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--entrada", type=Path, default=ENTRADA)
    ap.add_argument("--foco-x", type=float, default=0.5)
    ap.add_argument("--foco-y", type=float, default=0.42)
    ap.add_argument("--zoom", type=float, default=0.8)
    a = ap.parse_args()

    if not a.entrada.exists():
        raise SystemExit(f"Foto não encontrada: {a.entrada}")
    if not 0.2 <= a.zoom <= 1:
        raise SystemExit("--zoom precisa estar entre 0.2 e 1")

    foto = ImageOps.exif_transpose(Image.open(a.entrada))
    quadrado = recorte_quadrado(foto, a.foco_x, a.foco_y, a.zoom)
    if quadrado.width < 500:
        print(f"Aviso: o recorte tem {quadrado.width}px; a foto vai ser ampliada. Use uma foto maior se puder.")

    avatar = gerar_avatar(quadrado)
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    avatar.save(SAIDA, optimize=True)
    gerar_preview(avatar).save(PREVIEW, optimize=True)
    print(f"ok: {SAIDA} ({LADO}x{LADO}) e {PREVIEW}")


if __name__ == "__main__":
    main()
