#!/usr/bin/env python3
"""Confere se um capítulo do livro segue o modelo obrigatório.

Uso:
    python3 scripts/verificar_capitulo.py livro/capitulo-01-algoritmos.md [...]

Sem argumentos, confere todos os arquivos livro/capitulo-*.md.
Sai com código 1 se algum capítulo tiver problema.

As respostas não ficam no livro: o gabarito de livro/capitulo-NN-tema.md fica
em gabaritos/capitulo-NN-tema.md (mesmo nome de arquivo).

O que é conferido (modelo de 11 itens do sumário):
  * as seções do modelo, nesta ordem: objetivos, situação-problema, testes de
    mesa, erros comuns, para pensar, exercícios sugeridos, seção Treino
    olímpico e resumo;
  * nenhuma seção de gabarito dentro do capítulo;
  * de 3 a 5 objetivos de aprendizagem;
  * pelo menos 2 tabelas de teste de mesa (coluna 'Passo');
  * pelo menos 12 exercícios, nos três níveis (fixação, aplicação, desafio),
    rotulados **Exercício C.N** (C = número do capítulo) e todos com resposta
    no arquivo de gabarito, com o mesmo rótulo;
  * 2 ou 3 problemas no Treino olímpico, cada um com tarefa, entrada, saída,
    restrições e tabela de exemplos, e com solução e teste de mesa no gabarito;
  * os blocos de código do arquivo de gabarito, com as mesmas regras;
  * blocos ```portugol (menos os marcados ```portugol erro) com a estrutura programa { funcao inicio() { ... } },
    chaves e aspas balanceadas e sem sintaxe de outras linguagens;
  * blocos ```portugol trecho (pedaço de um programa, repetido para ser
    explicado): linhas idênticas e seguidas às do último programa completo
    que aparece antes dele;
  * blocos de código com a linguagem indicada.
"""

import re
import sys
from pathlib import Path

SECOES = [
    ("Objetivos de aprendizagem", r"^## Objetivos de aprendizagem"),
    ("Situação-problema", r"^## Situação-problema"),
    ("Testes de mesa", r"^## Testes? de mesa"),
    ("Erros comuns", r"^## Erros comuns"),
    ("Para pensar", r"^## Para pensar"),
    ("Exercícios sugeridos", r"^## Exercícios"),
    ("Treino olímpico", r"^## Treino olímpico"),
    ("Resumo do capítulo", r"^## Resumo"),
]

PASTA_GABARITOS = Path(__file__).resolve().parent.parent / "gabaritos"

NIVEIS = ["Fixação", "Aplicação", "Desafio"]
MIN_EXERCICIOS = 12
MIN_TESTES_DE_MESA = 2
PROBLEMAS_OLIMPIADA = (2, 3)
CAMPOS_OLIMPIADA = ("Tarefa:", "Entrada:", "Saída:", "Restrições:")

# Sintaxe que não existe no Portugol Studio (VisuAlg, C, Java, JavaScript).
PROIBIDOS_PORTUGOL = [
    (r"<-", "atribuição com <- (use =)"),
    (r"\bfimse\b|\bfimenquanto\b|\bfimpara\b|\bentao\b", "palavra do VisuAlg"),
    (r"&&|\|\|", "operador lógico de C/Java (use e, ou)"),
    (r"\bvar\b|\blet\b", "declaração de JavaScript (var/let)"),
    (r"\bconsole\.log\b|\bprintf\b|\bSystem\.out\b", "comando de saída de outra linguagem"),
    (r"\bsenão\b|\bfunção\b|\binício\b|\blógico\b", "palavra-chave com acento"),
]


def blocos_de_codigo(texto):
    """Devolve (linguagem, conteúdo, linha, marcas) para cada bloco cercado por ```.

    As marcas são as palavras depois da linguagem. Um bloco ```portugol erro
    mostra um código errado de propósito e não passa pela conferência de sintaxe.
    """
    blocos = []
    linhas = texto.splitlines()
    i = 0
    while i < len(linhas):
        m = re.match(r"^```(\S*)(.*)$", linhas[i])
        if m:
            lang, marcas, inicio = m.group(1), m.group(2).split(), i + 1
            i += 1
            corpo = []
            while i < len(linhas) and not linhas[i].startswith("```"):
                corpo.append(linhas[i])
                i += 1
            blocos.append((lang, "\n".join(corpo), inicio, marcas))
        i += 1
    return blocos


def sem_textos_e_comentarios(codigo):
    codigo = re.sub(r"/\*.*?\*/", "", codigo, flags=re.S)
    codigo = re.sub(r'"(?:\\.|[^"\\])*"', '""', codigo)
    codigo = re.sub(r"'(?:\\.|[^'\\])'", "''", codigo)
    return re.sub(r"//[^\n]*", "", codigo)


def verificar_portugol(codigo, linha):
    erros = []
    if codigo.count('"') % 2:
        erros.append(f"linha {linha}: aspas desbalanceadas no bloco portugol")
    limpo = sem_textos_e_comentarios(codigo)
    if limpo.count("{") != limpo.count("}"):
        erros.append(f"linha {linha}: chaves desbalanceadas no bloco portugol")
    if limpo.count("(") != limpo.count(")"):
        erros.append(f"linha {linha}: parênteses desbalanceados no bloco portugol")
    programa_completo = re.search(r"^\s*programa\s*(\{|$)", limpo, re.M)
    if programa_completo and not re.search(r"funcao\s+inicio\s*\(\s*\)", limpo):
        erros.append(f"linha {linha}: programa sem funcao inicio()")
    for padrao, msg in PROIBIDOS_PORTUGOL:
        if re.search(padrao, limpo):
            erros.append(f"linha {linha}: {msg} em bloco portugol")
    for usado in re.findall(r"\b(\w+)\s*\.\s*\w+\s*\(", limpo):
        if not re.search(rf"inclua\s+biblioteca\s+\w+\s*-->\s*{usado}\b", limpo):
            erros.append(f"linha {linha}: biblioteca '{usado}' usada sem 'inclua biblioteca'")
    return erros


def secao(texto, titulo_regex):
    """Texto de uma seção ## até a próxima seção ##."""
    m = re.search(titulo_regex, texto, re.M)
    if not m:
        return ""
    resto = texto[m.end():]
    fim = re.search(r"^## ", resto, re.M)
    return resto[: fim.start()] if fim else resto


def caminho_do_gabarito(caminho):
    return PASTA_GABARITOS / Path(caminho).name


def trecho_no_programa(trecho, programa):
    """True se as linhas do trecho aparecem, iguais e seguidas, no programa."""
    t, p = trecho.split("\n"), programa.split("\n")
    return any(p[i:i + len(t)] == t for i in range(len(p) - len(t) + 1))


def verificar_blocos(texto, prefixo=""):
    erros = []
    ultimo_programa = None
    for lang, codigo, linha, marcas in blocos_de_codigo(texto):
        if not lang:
            erros.append(f"{prefixo}linha {linha}: bloco de código sem linguagem indicada")
        elif lang == "portugol" and "trecho" in marcas:
            if ultimo_programa is None or not trecho_no_programa(codigo, ultimo_programa):
                erros.append(f"{prefixo}linha {linha}: trecho diferente do programa completo "
                             "que vem antes dele")
        elif lang == "portugol" and "erro" not in marcas:
            erros.extend(prefixo + e for e in verificar_portugol(codigo, linha))
        if lang == "portugol" and "trecho" not in marcas and "programa" in codigo:
            ultimo_programa = codigo
    return erros


def verificar(caminho, caminho_gabarito=None):
    texto = Path(caminho).read_text(encoding="utf-8")
    erros = []

    if re.search(r"^## Gabarito", texto, re.M):
        erros.append("o capítulo tem seção de gabarito; as respostas ficam em gabaritos/")
    arq_gabarito = Path(caminho_gabarito) if caminho_gabarito else caminho_do_gabarito(caminho)
    if arq_gabarito.exists():
        gabarito = arq_gabarito.read_text(encoding="utf-8")
        erros.extend(verificar_blocos(gabarito, prefixo="gabarito, "))
    else:
        gabarito = ""
        erros.append(f"falta o arquivo de gabarito {arq_gabarito}")

    if not re.match(r"# Capítulo \d+ – ", texto):
        erros.append("o arquivo deve começar com '# Capítulo N – Título'")

    posicoes = []
    for nome, regex in SECOES:
        m = re.search(regex, texto, re.M)
        if not m:
            erros.append(f"falta a seção '{nome}'")
        else:
            posicoes.append((m.start(), nome))
    ordem = [n for _, n in sorted(posicoes)]
    esperada = [n for n, _ in SECOES if n in ordem]
    if ordem != esperada:
        erros.append(f"seções fora da ordem do modelo: {ordem}")

    objetivos = re.findall(r"^\d+\.\s", secao(texto, SECOES[0][1]), re.M)
    if not 3 <= len(objetivos) <= 5:
        erros.append(f"são {len(objetivos)} objetivos de aprendizagem (o modelo pede 3 a 5)")

    exercicios = secao(texto, r"^## Exercícios")
    for nivel in NIVEIS:
        if not re.search(rf"^### {nivel}", exercicios, re.M):
            erros.append(f"falta o nível de exercícios '{nivel}'")
    cap = re.match(r"# Capítulo (\d+) ", texto)
    cap = cap.group(1) if cap else r"\d+"
    rotulos = re.findall(r"^\*\*Exercício (\d+)\.(\d+)\*\*", exercicios, re.M)
    for c, n in rotulos:
        if c != cap:
            erros.append(f"Exercício {c}.{n} com número de outro capítulo (este é o {cap})")
    numeros = [int(n) for _, n in rotulos]
    if len(numeros) < MIN_EXERCICIOS:
        erros.append(f"são {len(numeros)} exercícios (mínimo {MIN_EXERCICIOS})")
    if numeros != list(range(1, len(numeros) + 1)):
        erros.append(f"numeração dos exercícios fora de sequência: {numeros}")

    sem_resposta = [n for n in numeros if not re.search(rf"^\*\*Exercício {cap}\.{n}\*\*", gabarito, re.M)]
    if sem_resposta:
        erros.append(f"exercícios sem resposta no gabarito: {sem_resposta}")

    tabelas = re.findall(r"^\|\s*Passo\s*\|", secao(texto, r"^## Testes? de mesa"), re.M)
    if len(tabelas) < MIN_TESTES_DE_MESA:
        erros.append(f"a seção 'Testes de mesa' tem {len(tabelas)} tabela(s) com coluna 'Passo' "
                     f"(mínimo {MIN_TESTES_DE_MESA})")

    erros.extend(verificar_blocos(texto))

    erros.extend(verificar_olimpiada(secao(texto, SECOES[6][1]), gabarito))

    return erros


def verificar_olimpiada(texto, gabarito):
    erros = []
    partes = re.split(r"(?m)^### Problema (\d+)", texto)
    problemas = list(zip(partes[1::2], partes[2::2]))
    minimo, maximo = PROBLEMAS_OLIMPIADA
    if not minimo <= len(problemas) <= maximo:
        erros.append(f"são {len(problemas)} problemas no Treino olímpico "
                     f"(o modelo pede {minimo} ou {maximo})")
    for numero, corpo in problemas:
        for campo in CAMPOS_OLIMPIADA:
            if campo not in corpo:
                erros.append(f"problema {numero} de olimpíada sem o campo '{campo}'")
        if not re.search(r"^\|\s*Exemplo\s*\|", corpo, re.M):
            erros.append(f"problema {numero} de olimpíada sem tabela de exemplos")
        m = re.search(rf"^\*\*Problema {numero}\.\*\*(.*?)(?=^\*\*Problema \d+\.\*\*|\Z)",
                      gabarito, re.M | re.S)
        if not m:
            erros.append(f"problema {numero} de olimpíada sem solução no gabarito")
        elif not re.search(r"^\|\s*Passo\s*\|", m.group(1), re.M):
            erros.append(f"problema {numero} de olimpíada sem teste de mesa no gabarito")
    return erros


def main(args):
    arquivos = args or sorted(str(p) for p in Path("livro").glob("capitulo-*.md"))
    if not arquivos:
        print("Nenhum capítulo encontrado.")
        return 1
    falhou = False
    for arq in arquivos:
        erros = verificar(arq)
        if erros:
            falhou = True
            print(f"FALHOU  {arq}")
            for e in erros:
                print(f"  - {e}")
        else:
            print(f"OK      {arq}")
    return 1 if falhou else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
