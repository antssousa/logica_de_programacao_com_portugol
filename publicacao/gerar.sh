#!/usr/bin/env bash
# Gera o PDF de miolo do livro impresso (16 x 23 cm) e, de brinde, um EPUB.
# Uso, na raiz do repositório:  bash publicacao/gerar.sh
# Saída em publicacao/build/:
#   miolo-16x23.pdf     PDF colorido (para conferir na tela)
#   miolo-16x23-pb.pdf  PDF em tons de cinza, fontes embutidas, páginas em
#                       múltiplo de 4: é este que vai para a gráfica
#   livro.epub          eBook (opcional; o Clube de Autores aceita EPUB)
set -euo pipefail
cd "$(dirname "$0")"
node preparar.mjs
cd build

# PDF: Pandoc gera HTML, o Chromium imprime em 16 x 23 cm.
pandoc ../textos/00-*.md -t html -o creditos.html
pandoc livro.md --include-before-body=creditos.html ../metadados.yaml -s -o miolo.html \
  --toc --toc-depth=2 --embed-resources --resource-path=.:.. \
  --css=../estilos/comum.css --css=../estilos/impresso.css \
  --highlight-style=monochrome --template=../estilos/miolo.html \
  --lua-filter=../estilos/barra-em-tabela.lua
# Cabeçalho corrente, sumário só com as seções numeradas, rótulos presos.
python3 ../paginas.py miolo.html
node ../gerar_pdf.mjs miolo.html miolo-16x23.pdf
# Capítulos começando em página ímpar: segunda passada com páginas em branco.
python3 ../abrir_na_direita.py miolo.html miolo-16x23.pdf
node ../gerar_pdf.mjs miolo.html miolo-16x23.pdf
# Página de abertura de capítulo sem cabeçalho corrente.
python3 ../tirar_cabecalho.py miolo-16x23.pdf

# Versão de gráfica: tons de cinza (miolo P&B) e fontes embutidas.
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 \
   -sColorConversionStrategy=Gray -dProcessColorModel=/DeviceGray \
   -dEmbedAllFonts=true -dSubsetFonts=true -dPDFSETTINGS=/prepress \
   -sOutputFile=miolo-tmp.pdf miolo-16x23.pdf
# Completa com páginas em branco até um múltiplo de 4 (regra dos cadernos).
PAGS=$(pdfinfo miolo-tmp.pdf | awk '/^Pages/{print $2}')
FALTAM=$(( (4 - PAGS % 4) % 4 ))
if [ "$FALTAM" -gt 0 ]; then
  BRANCAS=$(printf 'showpage %.0s' $(seq "$FALTAM"))
  gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dDEVICEWIDTHPOINTS=453.54 \
     -dDEVICEHEIGHTPOINTS=651.97 -dFIXEDMEDIA -sOutputFile=brancas.pdf -c "$BRANCAS"
  gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -sColorConversionStrategy=Gray \
     -dProcessColorModel=/DeviceGray -sOutputFile=miolo-16x23-pb.pdf miolo-tmp.pdf brancas.pdf
  rm -f brancas.pdf
else
  mv miolo-tmp.pdf miolo-16x23-pb.pdf
fi
rm -f miolo-tmp.pdf

# EPUB opcional.
CAPA=""
[ -f ../capa/capa-ebook.jpg ] && CAPA="--epub-cover-image=../capa/capa-ebook.jpg"
pandoc ../textos/00-*.md livro.md ../metadados.yaml -o livro.epub \
  --toc --toc-depth=2 --split-level=1 \
  --css=../estilos/comum.css $CAPA \
  --highlight-style=monochrome --resource-path=.:.. \
  --lua-filter=../estilos/barra-em-tabela.lua

pdfinfo miolo-16x23-pb.pdf 2>/dev/null | grep -E 'Pages|Page size' || true
ls -la miolo-16x23-pb.pdf livro.epub
