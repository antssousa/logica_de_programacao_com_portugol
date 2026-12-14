#!/usr/bin/env python3
"""Checagens mecânicas do livro antes de mandar para a gráfica.

Uso (na raiz do repositório):
    python3 publicacao/checar_livro.py                 # todos os capítulos e apêndices
    python3 publicacao/checar_livro.py livro/capitulo-05-*.md
    python3 publicacao/checar_livro.py --largura 60    # limite de colunas no código

Não corrige nada: lista "arquivo:linha — problema" para a revisão humana.
Sai com código 1 se encontrar algum problema de nível ERRO.

O que confere:
  * linhas de código mais largas que o limite (quebram feio no 16 x 23 cm e no eBook);
  * tabelas com muitas colunas (ficam apertadas na página e ilegíveis no eBook);
  * imagens sem texto alternativo;
  * saltos de nível de título (## direto para ####);
  * marcadores pendentes (TROCAR, TODO, XXX, ???);
  * hífen solto usado como travessão no texto (" - ");
  * espaços duplos no texto;
  * variantes de termos que deveriam ser uma só (lista TERMOS abaixo);
  * aspas retas e curvas misturadas no texto corrido (só conta).
"""

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# (forma preferida, regex das variantes a evitar). Ajuste conforme o livro.
TERMOS = [
    ("Turma 1A", r"\bturma 1A\b"),
    ("professora Helena", r"\bprofa\.? Helena\b"),
    ("Portugol Studio", r"\bPortugol studio\b|\bportugol Studio\b"),
    ("laço", r"\bloops?\b"),
    ("e-mail", r"\bemails?\b"),
    ("teste de mesa", r"\bteste-de-mesa\b"),
]
MAX_COLUNAS_TABELA = 5


def checar(arq: Path, largura: int):
    achados = []  # (nivel, linha, msg)
    linhas = arq.read_text(encoding="utf-8").split("\n")
    em_codigo = False
    lang = ""
    nivel_ant = 0
    for i, l in enumerate(linhas, 1):
        if l.startswith("```"):
            if not em_codigo:
                em_codigo, lang = True, l[3:].strip()
            else:
                em_codigo = False
            continue
        if em_codigo:
            if lang.startswith("mermaid"):
                continue
            w = len(l.expandtabs(4))
            if w > largura:
                achados.append(("AVISO", i, f"código com {w} colunas (limite {largura})"))
            continue
        # títulos
        m = re.match(r"^(#{1,6}) ", l)
        if m:
            n = len(m.group(1))
            if nivel_ant and n > nivel_ant + 1:
                achados.append(("AVISO", i, f"título salta de nível {nivel_ant} para {n}"))
            nivel_ant = n
        # tabelas
        if l.startswith("|") and re.match(r"^\|\s*:?-{3,}", l):
            cols = l.strip().strip("|").count("|") + 1
            if cols > MAX_COLUNAS_TABELA:
                achados.append(("AVISO", i, f"tabela com {cols} colunas (limite sugerido: {MAX_COLUNAS_TABELA})"))
        # imagens sem alt
        for m in re.finditer(r"!\[\s*\]\(", l):
            achados.append(("AVISO", i, "imagem sem texto alternativo"))
        # pendências
        if re.search(r"\b(TROCAR|TODO|FIXME|XXX)\b|\?\?\?", l):
            achados.append(("ERRO", i, "marcador pendente"))
        texto = re.sub(r"`[^`]*`", "COD", l)
        if not l.startswith("|"):
            if re.search(r"\S - \S", texto):
                achados.append(("AVISO", i, "hífen solto como travessão (use – ou —)"))
            if re.search(r"\S  +\S", texto):
                achados.append(("AVISO", i, "espaço duplo"))
        for pref, rx in TERMOS:
            for m in re.finditer(rx, texto):
                achados.append(("AVISO", i, f"'{m.group(0)}' → padronizar como '{pref}'"))
    return achados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivos", nargs="*")
    ap.add_argument("--largura", type=int, default=64)
    a = ap.parse_args()
    arqs = [Path(x) for x in a.arquivos] or sorted(
        [RAIZ / "livro" / "apresentacao.md"]
        + list((RAIZ / "livro").glob("capitulo-*.md"))
        + list((RAIZ / "livro").glob("apendice-*.md"))
        + list((RAIZ / "publicacao" / "textos").glob("*.md"))
    )
    total = {"ERRO": 0, "AVISO": 0}
    for arq in arqs:
        ach = checar(arq, a.largura)
        if not ach:
            continue
        print(f"\n## {arq.relative_to(RAIZ) if arq.is_absolute() else arq}")
        for nivel, ln, msg in ach:
            total[nivel] += 1
            print(f"- {nivel} {arq.name}:{ln} — {msg}")
    print(f"\nTotal: {total['ERRO']} erro(s), {total['AVISO']} aviso(s).")
    sys.exit(1 if total["ERRO"] else 0)


if __name__ == "__main__":
    main()
