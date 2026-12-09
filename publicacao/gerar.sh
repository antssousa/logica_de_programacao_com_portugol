#!/usr/bin/env bash
# Gera o EPUB (Kindle) e o PDF de miolo (capa comum) a partir de livro/*.md.
# Uso, na raiz do repositório:  bash publicacao/gerar.sh
# Saída: publicacao/build/livro.epub e publicacao/build/miolo-6x9.pdf
set -euo pipefail
cd "$(dirname "$0")"
node preparar.mjs
cd build
CAPA=""
[ -f ../capa/capa-ebook.jpg ] && CAPA="--epub-cover-image=../capa/capa-ebook.jpg"

# EPUB: o KDP converte para Kindle. Conferir sempre no Kindle Previewer.
pandoc livro.md ../metadados.yaml -o livro.epub \
  --toc --toc-depth=2 --split-level=1 \
  --css=../estilos/comum.css $CAPA \
  --highlight-style=monochrome --resource-path=.:..

# PDF: Pandoc gera HTML, o Chromium imprime em 6 x 9 pol.
pandoc livro.md ../metadados.yaml -s -o miolo.html \
  --toc --toc-depth=1 --embed-resources --resource-path=.:.. \
  --css=../estilos/comum.css --css=../estilos/impresso.css \
  --highlight-style=monochrome \
  --template=../estilos/miolo.html
node ../gerar_pdf.mjs miolo.html miolo-6x9.pdf
ls -la livro.epub miolo-6x9.pdf
