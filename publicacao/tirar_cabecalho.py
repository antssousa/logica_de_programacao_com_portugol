#!/usr/bin/env python3
"""Apaga o cabeçalho corrente das páginas onde começa um capítulo.

Por convenção, a página de abertura de um capítulo não leva cabeçalho. O CSS
não consegue fazer isso no Chromium (`:first` só vale para a primeira página
do documento), então este script cobre a faixa do cabeçalho, acima da mancha,
com um retângulo branco nas páginas listadas em <pdf>.aberturas, que
abrir_na_direita.py escreve.

Uso: python3 tirar_cabecalho.py miolo.pdf   (reescreve o PDF)
"""
import io
import sys

from pypdf import PdfReader, PdfWriter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

pdf = sys.argv[1]
aberturas = {int(n) for n in open(pdf + ".aberturas").read().split()}
leitor = PdfReader(pdf)
escritor = PdfWriter()
for numero, pagina in enumerate(leitor.pages, 1):
    if numero in aberturas:
        largura, altura = float(pagina.mediabox.width), float(pagina.mediabox.height)
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(largura, altura))
        c.setFillColorRGB(1, 1, 1)
        c.setStrokeColorRGB(1, 1, 1)
        # A mancha começa 20 mm abaixo do topo; o cabeçalho fica acima dela.
        c.rect(0, altura - 18 * mm, largura, 18 * mm, fill=1, stroke=0)
        c.save()
        pagina.merge_page(PdfReader(buf).pages[0])
    escritor.add_page(pagina)
with open(pdf, "wb") as f:
    escritor.write(f)
print(f"cabeçalho apagado em {len(aberturas)} página(s) de abertura de capítulo")
