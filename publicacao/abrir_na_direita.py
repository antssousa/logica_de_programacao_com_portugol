#!/usr/bin/env python3
"""Faz cada capítulo (h1) começar numa página ímpar e numera o sumário.

O Chromium ignora `break-before: right`. Então: gera o PDF uma vez, descobre
em que página cada h1 caiu e insere uma página em branco antes dos que caíram
em página par. Uma página em branco desloca tudo o que vem depois em uma
página, então a conta é feita em ordem, somando os deslocamentos.

Uso: python3 abrir_na_direita.py miolo.html miolo.pdf   (reescreve o HTML)
"""
import re
import subprocess
import sys
import unicodedata


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    return re.sub(r"\s+", " ", s).strip()


html_path, pdf_path = sys.argv[1], sys.argv[2]
html = open(html_path, encoding="utf-8").read()
texto = subprocess.run(["pdftotext", "-layout", pdf_path, "-"], capture_output=True,
                       text=True, check=True).stdout
paginas = [norm(p) for p in texto.split("\f")]
# Páginas do sumário citam todos os capítulos: não servem para localizar.
paginas = ["" if p.count("Capítulo ") >= 3 else p for p in paginas]

# h1 do corpo (o título do livro fica no <header> e não conta).
corpo = html.split("</nav>", 1)
cabeca, resto = (corpo[0] + "</nav>", corpo[1]) if len(corpo) == 2 else ("", html)
h1s = list(re.finditer(r"<h1\b[^>]*>(.*?)</h1>", resto, flags=re.S))

inserir, desloc, pag_ant = [], 0, 0
pagina_final = {}  # id do h1 -> número da página no PDF final
for m in h1s:
    titulo = norm(re.sub(r"<[^>]+>", "", m.group(1)))[:28]
    pag = next((i for i in range(pag_ant, len(paginas)) if titulo in paginas[i]), None)
    if pag is None:
        print(f"aviso: não achei '{titulo}' no PDF", file=sys.stderr)
        continue
    pag_ant = pag
    numero = pag + 1 + desloc  # páginas contam a partir de 1
    if numero % 2 == 0:
        inserir.append(m.start())
        desloc += 1
        numero += 1
    ident = re.search(r'id="([^"]+)"', m.group(0))
    if ident:
        pagina_final[ident.group(1)] = numero

for pos in reversed(inserir):
    resto = resto[:pos] + '<div class="pagina-branca"></div>\n' + resto[pos:]
# Números de página no sumário (o Chromium não tem target-counter).
def com_pagina(m):
    n = pagina_final.get(m.group(1))
    return m.group(0) if n is None else f'{m.group(0)}<span class="pag">{n}</span>'
cabeca = re.sub(r'<a href="#([^"]+)"[^>]*>.*?</a>', com_pagina, cabeca, flags=re.S)
open(html_path, "w", encoding="utf-8").write(cabeca + resto)
print(f"{len(inserir)} página(s) em branco inseridas para abrir capítulos à direita")
