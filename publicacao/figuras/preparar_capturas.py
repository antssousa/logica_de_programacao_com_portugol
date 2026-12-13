#!/usr/bin/env python3
"""Prepara as capturas de tela do capítulo 2 para o miolo P&B.

Uso: python3 publicacao/figuras/preparar_capturas.py STUDIO_INICIO STUDIO_EDITOR WEB_INICIO WEB_EDITOR
(capturas de 2560 x 1032 do Portugol Studio 2.7.5 e do Portugol Webstudio).
Converte para tons de cinza, recorta (sem a barra do navegador nem avisos do
sistema), clareia um pouco o tema escuro e numera as áreas do editor.
Saída em livro/figuras/.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAIDA = os.path.join(RAIZ, "livro", "figuras")
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def cinza(img):
    # Cinza pelo canal mais claro (e não pela luminância): palavras coloridas do
    # tema escuro, como o "programa" vermelho, continuam claras e legíveis.
    r, g, b = img.convert("RGB").split()
    m = Image.eval(Image.merge("RGB", (r, g, b)).convert("RGB").split()[0], lambda v: v)
    from PIL import ImageChops
    m = ImageChops.lighter(ImageChops.lighter(r, g), b)
    m = ImageOps.autocontrast(m, cutoff=0.5)
    # levanta um pouco os pretos para o papel não ficar encharcado de tinta
    return m.point(lambda v: int(30 + v * (255 - 30) / 255))


def numerar(img, pontos, r=34):
    d = ImageDraw.Draw(img)
    fonte = ImageFont.truetype(FONTE, int(r * 1.25))
    for n, (x, y) in enumerate(pontos, 1):
        d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], fill=0)
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        d.text((x, y), str(n), fill=0, font=fonte, anchor="mm")
    return img


def main(studio_inicio, studio_editor, web_inicio, web_editor):
    # Portugol Studio: tela inicial, sem o painel de exemplos (onde caiu um aviso do sistema)
    img = cinza(Image.open(studio_inicio)).crop((0, 0, 1720, 1032))
    img.save(os.path.join(SAIDA, "cap02-studio-inicio.png"))

    # Portugol Studio: editor, com as quatro áreas numeradas
    img = cinza(Image.open(studio_editor))
    numerar(img, [(1150, 520), (110, 470), (1150, 960), (2410, 420)])
    img.save(os.path.join(SAIDA, "cap02-studio-editor.png"))

    # Portugol Webstudio: tela inicial e editor lado a lado, sem a barra do navegador
    a = cinza(Image.open(web_inicio)).crop((780, 140, 1760, 640))
    b = cinza(Image.open(web_editor)).crop((0, 92, 1000, 592))
    h = 500
    lado = Image.new("L", (a.width + 30 + b.width, h), 255)
    lado.paste(a, (0, 0))
    lado.paste(b, (a.width + 30, 0))
    lado.save(os.path.join(SAIDA, "cap02-webstudio.png"))


if __name__ == "__main__":
    main(*sys.argv[1:5])
