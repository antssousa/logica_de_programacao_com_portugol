#!/usr/bin/env python3
"""Prepara o HTML do miolo para a paginação, antes da primeira passada do PDF.

1. Cabeçalho corrente: cada capítulo (do h1 até o próximo h1) vira uma
   <section> com uma página nomeada própria (CSS `page:`). Para cada uma, um
   @page diz o que vai no alto da página: o título do livro nas páginas pares
   e o título do capítulo nas ímpares. Folha de rosto, créditos e sumário usam
   a página "pre", sem cabeçalho. As páginas em branco (abrir_na_direita.py)
   usam a página "branca", sem cabeçalho e sem número.
2. Sumário: o Pandoc gera capítulos e seções (h2). Ficam só as seções
   numeradas (9.1, 9.2...). Cada entrada ganha um número de página provisório
   ("000"), para que o sumário já ocupe na primeira passada o espaço que vai
   ocupar no fim; abrir_na_direita.py troca pelos números certos.
3. Rótulo curto que termina em dois-pontos logo antes de tabela, código,
   figura, lista ou citação curta (por exemplo "Explicação linha a linha:") vai para a mesma caixa
   que o bloco seguinte, para não ficar sozinho no pé da página.

Uso: python3 paginas.py miolo.html   (reescreve o arquivo)
"""
import html as H
import re
import sys

TITULO_LIVRO = "Lógica de Programação com Portugol"

caminho = sys.argv[1]
doc = open(caminho, encoding="utf-8").read()
cabeca, corpo = doc.split("</nav>", 1)
cabeca += "</nav>"
corpo, fim = corpo.rsplit("</body>", 1)


def texto(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def css_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


# 1. Capítulos em seções com página nomeada.
partes = re.split(r"(?=<h1\b)", corpo)
estilos, novo = [], [partes[0]]
for n, parte in enumerate(partes[1:], 1):
    titulo = texto(re.match(r"<h1\b[^>]*>(.*?)</h1>", parte, re.S).group(1))
    nome = f"cap{n}"
    estilos.append(f"@page {nome}:left {{ @top-left {{ content: {css_str(TITULO_LIVRO)}; }} }}")
    estilos.append(f"@page {nome}:right {{ @top-right {{ content: {css_str(titulo)}; }} }}")
    novo.append(f'<section class="capitulo" style="page: {nome}">\n{parte}</section>\n')
corpo = "".join(novo)
cabeca = cabeca.replace("</head>", "<style>\n" + "\n".join(estilos) + "\n</style>\n</head>", 1)

# 2. Sumário: só capítulos e seções numeradas, com número de página provisório.
nav_ini = cabeca.index('<nav id="TOC"')
nav = cabeca[nav_ini:]
def so_numeradas(m):
    itens = re.findall(r"<li>.*?</li>", m.group(1), flags=re.S)
    itens = [i for i in itens if re.match(r"<li><a [^>]*>\s*\d+\.\d+\s", i)]
    return "<ul>\n" + "\n".join(itens) + "\n</ul>" if itens else ""


# As listas de seções são as <ul> de dentro de um <li> de capítulo.
nav = re.sub(r"(?<=</a>)\s*<ul>(.*?)</ul>", so_numeradas, nav, flags=re.S)
nav = re.sub(r'(<a href="#[^"]+"[^>]*>.*?</a>)', r'\1<span class="pag">000</span>', nav, flags=re.S)
nav = re.sub(r'<a href="#[^"]+"[^>]*>(\s*\d+\.\d+\s)', lambda m: m.group(0).replace("<a ", '<a class="secao" ', 1), nav)
cabeca = cabeca[:nav_ini] + nav

# 3. Rótulo com dois-pontos, ou legenda inteira em negrito ("Exemplo 5 – ..."),
# preso ao que vem depois.
# O Chromium não respeita break-after: avoid antes de uma tabela; então o
# rótulo e o bloco seguinte vão juntos num <div class="junto">, que não se
# divide entre páginas (se couber numa página).
SEGUINTE = (r'<table\b.*?</table>|<div class="sourceCode".*?</pre>\s*</div>'
            r'|<pre\b.*?</pre>|<figure\b.*?</figure>|<p><img\b[^>]*></p>'
            # listas e citações curtas, sem outra lista ou citação dentro
            r'|<ul>(?:(?!<ul|</ul>).){0,1500}</ul>|<ol\b[^>]*>(?:(?!<ol|</ol>).){0,1500}</ol>'
            r'|<blockquote>(?:(?!<blockquote|</blockquote>).){0,1500}</blockquote>')
corpo, n_liga = re.subn(
    r'<p>((?:(?!</p>).){0,200}:(?:</strong>|</em>)?|<strong>(?:(?!</p>|</strong>).){1,200}</strong>)</p>(\s*)(' + SEGUINTE + ')',
    r'<div class="junto"><p class="liga">\1</p>\2\3</div>', corpo, flags=re.S)

open(caminho, "w", encoding="utf-8").write(cabeca + corpo + "</body>" + fim)
print(f"{len(partes) - 1} capítulos com cabeçalho corrente; "
      f"{nav.count('class=\"secao\"')} seções no sumário; {n_liga} rótulos presos ao bloco seguinte")
