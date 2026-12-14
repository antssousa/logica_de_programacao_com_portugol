#!/usr/bin/env python3
"""Faz cada capítulo (h1) começar numa página ímpar e numera o sumário.

Também anota, em <pdf>.aberturas, as páginas onde cada capítulo começa, para
tirar_cabecalho.py apagar o cabeçalho corrente delas.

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
brutas = texto.split("\f")
paginas = [norm(p) for p in brutas]
# As páginas do sumário citam todos os títulos: não servem para localizar.
# Elas começam na página com "Sumário" e seguem enquanto houver várias
# linhas terminadas em número de página.
ini = next(i for i, p in enumerate(brutas) if re.search(r"^\s*Sumário\s*$", p, re.M))
fim_sumario = ini
while fim_sumario < len(brutas) and len(re.findall(r"\S\s+\d+\s*$", brutas[fim_sumario], re.M)) >= 4:
    fim_sumario += 1
for i in range(fim_sumario):
    paginas[i] = ""

# h1 do corpo (o título do livro fica no <header> e não conta) e os h2 que
# estão no sumário (paginas.py deixa lá só as seções numeradas).
corpo = html.split("</nav>", 1)
cabeca, resto = (corpo[0] + "</nav>", corpo[1]) if len(corpo) == 2 else ("", html)
no_sumario = set(re.findall(r'<a [^>]*href="#([^"]+)"', cabeca))
titulos = [m for m in re.finditer(r"<(h[12])\b[^>]*>(.*?)</\1>", resto, flags=re.S)
           if m.group(1) == "h1" or re.search(r'id="([^"]+)"', m.group(0)).group(1) in no_sumario]

inserir, desloc, pag_ant = [], 0, 0
pagina_final = {}  # id do título -> número da página no PDF final
aberturas = []     # páginas onde começa um capítulo (sem cabeçalho)
for m in titulos:
    titulo = norm(re.sub(r"<[^>]+>", "", m.group(2)))[:28]
    pag = next((i for i in range(pag_ant, len(paginas)) if titulo in paginas[i]), None)
    if pag is None:
        print(f"aviso: não achei '{titulo}' no PDF", file=sys.stderr)
        continue
    pag_ant = pag
    numero = pag + 1 + desloc  # páginas contam a partir de 1
    if m.group(1) == "h1":
        if numero % 2 == 0:
            inserir.append(m.start())
            desloc += 1
            numero += 1
        aberturas.append(numero)
    ident = re.search(r'id="([^"]+)"', m.group(0))
    if ident:
        pagina_final[ident.group(1)] = numero

for pos in reversed(inserir):
    resto = resto[:pos] + '<div class="pagina-branca"></div>\n' + resto[pos:]
# Números de página no sumário (o Chromium não tem target-counter).
def com_pagina(m):
    n = pagina_final.get(m.group(1))
    if n is None:
        print(f"aviso: sem página para '{m.group(1)}' no sumário", file=sys.stderr)
        n = ""
    return f'{m.group(0)}<span class="pag">{n}</span>'
cabeca = re.sub(r'<span class="pag">[^<]*</span>', "", cabeca)
cabeca = re.sub(r'<a [^>]*href="#([^"]+)"[^>]*>.*?</a>', com_pagina, cabeca, flags=re.S)
open(html_path, "w", encoding="utf-8").write(cabeca + resto)
# Páginas de abertura de capítulo: tirar_cabecalho.py apaga o cabeçalho delas.
open(pdf_path + ".aberturas", "w").write(" ".join(map(str, aberturas)) + "\n")
print(f"{len(inserir)} página(s) em branco inseridas para abrir capítulos à direita")
