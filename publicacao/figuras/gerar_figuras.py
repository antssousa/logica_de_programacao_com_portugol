#!/usr/bin/env python3
"""Gera as figuras do livro em SVG, em livro/figuras/.

Uso, na raiz do repositório:  python3 publicacao/figuras/gerar_figuras.py
Cada função fig_* desenha uma figura; o nome do arquivo vem do nome da função.
A captura da página do capítulo 20 (PNG) é feita por capturar_cap20.mjs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg import Fig, PRETO, CINZA, CINZA_CLARO, CINZA_ESCURO, BRANCO  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAIDA = os.path.join(RAIZ, "livro", "figuras")
FIGURAS = {}


def figura(nome):
    def reg(fn):
        FIGURAS[nome] = fn
        return fn
    return reg


# ---------------------------------------------------------------- capítulo 1
@figura("cap01-simbolos-fluxograma")
def simbolos():
    f = Fig(585, 160)
    cy = 55
    # Terminal
    f.rect(10, cy - 22, 100, 44, rx=22)
    f.text(60, cy + 5, "Início")
    # Entrada/Saída
    f.poly([(140, cy + 22), (155, cy - 22), (245, cy - 22), (230, cy + 22)])
    f.text(192, cy + 5, "Ler nota")
    # Processamento
    f.rect(270, cy - 22, 100, 44)
    f.text(320, cy + 5, "soma ← a + b", size=13)
    # Decisão
    f.poly([(445, cy - 30), (495, cy), (445, cy + 30), (395, cy)])
    f.text(445, cy + 5, "media ≥ 7?", size=12)
    # Seta
    f.arrow(520, cy, 575, cy, sw=2)
    nomes = [(60, "Terminal", ["início e fim"]), (192, "Entrada/Saída", ["ler ou mostrar"]),
             (320, "Processamento", ["conta ou", "atribuição"]), (445, "Decisão", ["pergunta de", "sim ou não"]),
             (547, "Fluxo", ["próximo", "passo"])]
    for x, n, d in nomes:
        f.text(x, 112, n, size=13, bold=True)
        f.lines(x, 131, d, size=12, gap=15)
    return f


# ---------------------------------------------------------------- capítulo 2
@figura("cap02-tela-portugol-studio")
def tela_ps():
    f = Fig(585, 360)
    # janela
    f.rect(5, 5, 575, 350, rx=6, sw=2)
    f.rect(5, 5, 575, 26, fill=CINZA_CLARO, rx=6, sw=2)
    f.text(292, 23, "Portugol Studio", size=13)
    # abas
    f.rect(52, 36, 150, 24, fill=BRANCO)
    f.text(127, 53, "cabecalho_boletim.por", size=11, mono=True)
    f.rect(206, 36, 30, 24, fill=CINZA_CLARO)
    f.text(221, 53, "+", size=15, bold=True)
    # barra de botões (coluna à esquerda)
    f.rect(10, 64, 38, 190, fill=CINZA_CLARO)
    f.poly([(22, 76), (22, 96), (39, 86)], fill=PRETO)  # executar
    f.rect(19, 108, 20, 20, fill=BRANCO)
    f.text(29, 123, "»", size=14, bold=True)  # depurar
    f.rect(21, 140, 16, 16, fill=PRETO)  # parar
    f.rect(19, 170, 20, 20, fill=BRANCO)
    f.rect(23, 170, 12, 7, fill=CINZA)  # disquete
    f.rect(19, 202, 20, 20, fill=BRANCO)
    f.text(29, 217, "…", size=13)
    # editor
    f.rect(52, 64, 370, 190, fill=BRANCO)
    f.rect(52, 64, 26, 190, fill=CINZA_CLARO)
    cod = ["programa {", "    funcao inicio() {", '        escreva("Turma 1A\\n")', "    }", "}"]
    for i, l in enumerate(cod):
        f.text(65, 86 + i * 20, str(i + 1), size=11, mono=True)
        f.text(86, 86 + i * 20, l, size=13, mono=True, anchor="start")
    # árvore de símbolos
    f.rect(426, 64, 148, 190, fill=BRANCO)
    f.text(500, 82, "Símbolos", size=12, bold=True)
    f.line(426, 90, 574, 90, sw=1)
    f.text(440, 110, "▾ programa", size=12, anchor="start")
    f.text(456, 130, "• inicio()", size=12, anchor="start")
    # console
    f.rect(10, 258, 564, 92, fill=BRANCO)
    f.rect(10, 258, 80, 22, fill=CINZA_CLARO)
    f.text(50, 274, "Console", size=12)
    f.rect(90, 258, 92, 22, fill=BRANCO)
    f.text(136, 274, "Mensagens", size=12)
    f.text(22, 302, "Turma 1A", size=13, mono=True, anchor="start")
    f.text(22, 322, "Programa finalizado.", size=13, mono=True, anchor="start")
    # números das áreas
    f.badge(240, 160, 1, r=13)
    f.badge(29, 245, 2, r=13)
    f.badge(540, 305, 3, r=13)
    f.badge(500, 200, 4, r=13)
    return f


@figura("cap02-estrutura-programa")
def estrutura():
    f = Fig(585, 250)
    f.rect(10, 10, 300, 230, fill=CINZA_CLARO, rx=4)
    f.text(24, 36, "programa {", size=15, mono=True, anchor="start", bold=True)
    f.rect(36, 52, 254, 150, fill=BRANCO, rx=4)
    f.text(54, 78, "funcao inicio() {", size=15, mono=True, anchor="start", bold=True)
    f.rect(62, 94, 206, 80, fill=BRANCO, dash=True, rx=4)
    f.lines(165, 124, ["comandos, executados", "de cima para baixo"], size=13, italic=True)
    f.text(54, 192, "}", size=15, mono=True, anchor="start", bold=True)
    f.text(24, 228, "}", size=15, mono=True, anchor="start", bold=True)
    # legendas
    f.arrow(395, 32, 314, 32)
    f.lines(402, 28, ["o prédio: tudo o", "que faz parte", "do programa"], size=13, anchor="start")
    f.arrow(395, 110, 294, 110)
    f.lines(402, 106, ["a sala onde a", "execução começa"], size=13, anchor="start")
    f.arrow(395, 176, 272, 150)
    f.lines(402, 172, ["recuo: um passo", "para dentro a", "cada bloco"], size=13, anchor="start")
    return f


# ---------------------------------------------------------------- capítulo 3
def gaveta(f, x, y, w, nome, tipo, valor, aberta=True, h=56):
    """Gaveta de frente, com a bandeja puxada para cima mostrando o valor."""
    if aberta:
        f.poly([(x + 10, y - 40), (x + w - 10, y - 40), (x + w, y), (x, y)], fill=CINZA_CLARO)
        if valor is not None:
            f.rect(x + w / 2 - 45, y - 34, 90, 26, fill=BRANCO, rx=3)
            f.text(x + w / 2, y - 16, valor, size=14, mono=True)
    f.rect(x, y, w, h, fill=BRANCO, sw=2)
    f.rect(x + w / 2 - 50, y + 8, 100, 24, fill=BRANCO, sw=1.2)
    f.text(x + w / 2, y + 25, nome, size=14, mono=True, bold=True)
    f.text(x + w / 2, y + 48, tipo, size=12, italic=True)


@figura("cap03-armario-gavetas")
def armario():
    f = Fig(585, 190)
    f.rect(20, 60, 545, 110, fill=CINZA_CLARO, sw=2)
    dados = [("nome", "cadeia", '"Beatriz"'), ("idade", "inteiro", "15"), ("nota1", "real", "6.5")]
    for i, (n, t, v) in enumerate(dados):
        gaveta(f, 40 + i * 178, 82, 150, n, t, v)
    f.text(292, 186, "etiqueta = nome  ·  tipo = o que a gaveta aceita  ·  dentro = o valor", size=12)
    return f


@figura("cap03-atribuicao")
def atribuicao():
    f = Fig(585, 190)
    quadros = [("real nota1", None, None), ("nota1 = 6.5", "6.5", None), ("nota1 = 7.0", "7.0", "6.5")]
    for i, (cmd, val, velho) in enumerate(quadros):
        x = 12 + i * 178
        f.badge(x + 10, 18, i + 1)
        f.text(x + 28, 23, cmd, size=14, mono=True, anchor="start")
        gaveta(f, x, 100, 140, "nota1", "real", val if val else "sem valor")
        if velho:
            # o valor antigo vai para o lixo
            f.path(f"M{x+120},{70} C{x+165},{60} {x+175},{95} {x+172},{120}", arrow=True, dash=True)
            f.poly([(x + 150, 124), (x + 200, 124), (x + 194, 172), (x + 156, 172)], fill=CINZA_CLARO)
            f.line(x + 146, 124, x + 204, 124, sw=2.5)
            f.text(x + 175, 152, velho, size=13, mono=True)
            f.line(x + 160, 147, x + 190, 147, sw=1.8)
    f.text(292, 186, "a gaveta guarda só o último valor; o anterior é descartado", size=12, italic=True)
    return f


def copo(f, x, y, nome, valor, nivel=0.6, w=70, h=90):
    """Copo (trapézio) com líquido cinza até 'nivel' e o valor escrito."""
    topo, base = w, w * 0.75
    dx = (topo - base) / 2
    if valor:
        ly = y + h * (1 - nivel)
        k = (ly - y) / h
        f.poly([(x + dx * k, ly), (x + topo - dx * k, ly), (x + topo - dx, y + h), (x + dx, y + h)], fill=CINZA, sw=0)
        f.text(x + topo / 2, y + h - 18, valor, size=15, mono=True, bold=True)
    f.poly([(x, y), (x + topo, y), (x + topo - dx, y + h), (x + dx, y + h)], fill="none", close=True, sw=2)
    f.text(x + topo / 2, y + h + 22, nome, size=14, mono=True, bold=True)


@figura("cap03-troca-copos")
def troca():
    f = Fig(585, 255)
    xs = {"nota1": 60, "nota2": 250, "aux": 440}
    copo(f, xs["nota1"], 70, "nota1", "9.0")
    copo(f, xs["nota2"], 70, "nota2", "6.0")
    copo(f, xs["aux"], 70, "aux", None)
    # 1: nota1 -> aux (por cima)
    f.path("M95,62 C120,10 440,10 475,62", arrow=True)
    f.badge(285, 22, 1)
    # 2: nota2 -> nota1 (por baixo)
    f.path("M285,188 C270,215 110,215 95,188", arrow=True)
    f.badge(190, 210, 2)
    # 3: aux -> nota2
    f.path("M475,188 C460,215 300,215 285,188", arrow=True)
    f.badge(380, 210, 3)
    f.text(292, 245, "1: aux = nota1     2: nota1 = nota2     3: nota2 = aux", size=13, mono=True)
    return f


# ---------------------------------------------------------------- capítulo 4
def fatia(f, cx, cy, a_ini, r=44, fill=CINZA_CLARO):
    """Uma fatia de uma pizza de 7 (setor de 360/7 graus) com centro em (cx, cy)."""
    import math
    passo = 360 / 7
    a1, a2 = math.radians(a_ini), math.radians(a_ini + passo - 3)
    p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
    p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
    f.path(f"M{cx},{cy} L{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 1 {p2[0]:.1f},{p2[1]:.1f} Z", fill=fill, sw=1.5)
    am = math.radians(a_ini + passo / 2)
    for k, d in enumerate((0.45, 0.75)):
        f.circle(cx + r * d * math.cos(am), cy + r * d * math.sin(am), 3.2, fill=CINZA_ESCURO, sw=0.8)


@figura("cap04-pizza-divisao")
def pizza():
    f = Fig(585, 210)
    f.text(292, 22, "inteiro fatias = 7      inteiro pessoas = 2", size=14, mono=True)
    passo = 360 / 7
    for i, nome in enumerate(["pessoa 1", "pessoa 2"]):
        cx = 110 + i * 190
        f.circle(cx, 105, 60, fill=BRANCO, sw=2)
        for k in range(3):
            fatia(f, cx, 105, -90 + k * passo)
        f.text(cx, 186, nome, size=14)
    fatia(f, 470, 125, -90 - passo / 2 + 1.5, r=60)
    f.rect(425, 45, 110, 110, fill="none", dash=True, rx=6)
    f.text(480, 186, "sobra", size=14)
    f.text(205, 208, "porPessoa = 7 / 2 = 3", size=14, mono=True, bold=True)
    f.text(480, 208, "sobra = 7 % 2 = 1", size=14, mono=True, bold=True)
    return f


# ---------------------------------------------------------------- capítulo 7
@figura("cap07-regua-faixas")
def regua():
    f = Fig(585, 158)
    x0, x1 = 30, 555
    u = (x1 - x0) / 10
    faixas = [(0, 5, "url(#pontos)", "Reprovado", "media < 5"),
              (5, 7, "url(#hachura)", "Recuperação", "5 ≤ media < 7"),
              (7, 10, CINZA, "Aprovado", "media ≥ 7")]
    for a, b, fill, nome, cond in faixas:
        f.rect(x0 + a * u, 30, (b - a) * u, 40, fill=fill, sw=1.5)
        cx = x0 + (a + b) / 2 * u
        f.text(cx, 20, nome, size=14, bold=True)
        f.text(cx, 125, cond, size=13, mono=True)
    for n in range(11):
        x = x0 + n * u
        f.line(x, 70, x, 80, sw=1.2)
        f.text(x, 98, str(n), size=13)
    f.text(292, 148, "5 já é Recuperação e 7 já é Aprovado: os limites usam >=", size=12, italic=True)
    return f


def interruptor(f, x, y, rotulo, fechado=False, rot_y=None):
    f.circle(x, y, 3.5, fill=PRETO)
    f.circle(x + 44, y, 3.5, fill=PRETO)
    if fechado:
        f.line(x, y, x + 44, y, sw=2.5)
    else:
        f.line(x, y, x + 40, y - 20, sw=2.5)
    f.text(x + 22, rot_y if rot_y else y - 30, rotulo, size=12, mono=True)


def lampada(f, x, y):
    f.circle(x, y, 15, fill=BRANCO, sw=2)
    f.line(x - 10, y - 10, x + 10, y + 10, sw=1.5)
    f.line(x - 10, y + 10, x + 10, y - 10, sw=1.5)


def bateria(f, x, y):
    f.line(x, y - 16, x, y + 16, sw=2)
    f.line(x + 8, y - 9, x + 8, y + 9, sw=4)


@figura("cap07-interruptores")
def interruptores():
    f = Fig(585, 265)
    y = 105
    # ---- e: série
    f.text(130, 20, "e: em série", size=15, bold=True)
    bateria(f, 20, y)
    f.path(f"M28,{y} L40,{y}")
    interruptor(f, 40, y, "media >= 5")
    f.path(f"M84,{y} L130,{y}")
    interruptor(f, 130, y, "media < 7")
    f.path(f"M174,{y} L220,{y} L220,{y+30}")
    lampada(f, 220, y + 45)
    f.path(f"M220,{y+60} L220,{y+95} L20,{y+95} L20,{y+16}")
    f.lines(125, 225, ["só acende com os", "DOIS fechados"], size=12)
    # ---- ou: paralelo
    f.text(440, 20, "ou: em paralelo", size=15, bold=True)
    bx = 320
    bateria(f, bx, y)
    f.path(f"M{bx+8},{y} L{bx+30},{y} L{bx+30},{y-30} L{bx+50},{y-30}")
    f.path(f"M{bx+30},{y} L{bx+30},{y+35} L{bx+50},{y+35}")
    interruptor(f, bx + 50, y - 30, "turno == 'M'", rot_y=y - 60)
    interruptor(f, bx + 50, y + 35, "turno == 'T'", rot_y=y + 62)
    f.path(f"M{bx+94},{y-30} L{bx+135},{y-30} L{bx+135},{y+35} L{bx+94},{y+35}")
    f.path(f"M{bx+135},{y} L{bx+200},{y} L{bx+200},{y+30}")
    lampada(f, bx + 200, y + 45)
    f.path(f"M{bx+200},{y+60} L{bx+200},{y+95} L{bx},{y+95} L{bx},{y+16}")
    f.lines(430, 225, ["basta UM fechado", "para acender"], size=12)
    f.text(292, 260, "fechado = condição verdadeira   ·   aberto = falsa", size=12, italic=True)
    return f


# ---------------------------------------------------------------- capítulo 8
@figura("cap08-cascata-sem-pare")
def cascata():
    f = Fig(585, 330)
    blocos = [("caso 1:", 'escreva("Medalha de ouro")', False, "Medalha de ouro"),
              ("caso 2:", 'escreva("Medalha de prata")', False, "Medalha de prata"),
              ("caso 3:", 'escreva("Medalha de bronze")', True, "Medalha de bronze"),
              ("caso contrario:", 'escreva("Certificado...")', False, None)]
    f.text(20, 22, "escolha (lugar)   com lugar = 1", size=14, mono=True, anchor="start", bold=True)
    y = 40
    for i, (c, cmd, pare, saida) in enumerate(blocos):
        h = 62 if pare else 44
        cinza = BRANCO if saida else CINZA_CLARO
        f.rect(60, y, 300, h, fill=cinza)
        f.text(72, y + 18, c, size=13, mono=True, anchor="start", bold=True)
        f.text(88, y + 36, cmd, size=12, mono=True, anchor="start")
        if pare:
            f.rect(60, y + h - 16, 300, 16, fill=PRETO)
            f.text(210, y + h - 3, "pare", size=13, mono=True, bold=True, fill=BRANCO)
            f.path(f"M360,{y+h-8} L430,{y+h-8} L430,{y+h+64}", arrow=True, sw=2)
            f.text(438, y + h + 44, "sai do escolha", size=12, anchor="start")
        if saida:
            f.text(560, y + 28, saida, size=12, anchor="end", italic=True)
        y += h + 14
    # seta da execução descendo
    f.arrow(30, 30, 58, 58, sw=2)
    f.path("M40,62 L40,200", sw=2.5, arrow=True)
    f.lines(20, 306, ["Sem pare, a execução não testa os outros casos:", "ela desce até o primeiro pare ou até o fim do escolha."], size=12, anchor="start")
    return f


# ---------------------------------------------------------------- capítulo 9
@figura("cap09-contador-acumulador")
def cont_acum():
    f = Fig(585, 260)
    # contador (catraca de mão)
    f.text(140, 20, "Contador: alunosLidos", size=14, bold=True)
    f.rect(85, 36, 110, 80, rx=16, fill=CINZA_CLARO, sw=2)
    f.rect(100, 50, 80, 36, fill=BRANCO)
    f.text(140, 76, "0 0 5", size=20, mono=True, bold=True)
    f.circle(140, 102, 8, fill=CINZA_ESCURO)
    f.text(140, 134, "+1 a cada volta", size=13, italic=True)
    # acumulador (cofrinho)
    f.text(440, 20, "Acumulador: soma", size=14, bold=True)
    f.ellipse(440, 84, 70, 44, fill=CINZA_CLARO, sw=2)
    f.rect(420, 40, 40, 6, fill=PRETO)
    for k, v in enumerate(["8.0", "6.5", "9.0"]):
        f.circle(300 + k * 36, 44, 15, fill=BRANCO)
        f.text(300 + k * 36, 48, v, size=10, mono=True)
    f.arrow(390, 44, 416, 44)
    f.text(440, 92, "36.0", size=18, mono=True, bold=True)
    f.text(440, 148, "+ a nota de cada volta", size=13, italic=True)
    # tabela volta a volta
    notas = ["8.0", "6.5", "9.0", "7.0", "5.5"]
    somas = ["8.0", "14.5", "23.5", "30.5", "36.0"]
    y = 168
    f.rect(20, y, 545, 84, fill=BRANCO)
    f.text(70, y + 18, "volta", size=12, bold=True)
    f.text(70, y + 40, "alunosLidos", size=11, mono=True)
    f.text(70, y + 60, "nota", size=11, mono=True)
    f.text(70, y + 78, "soma", size=11, mono=True)
    f.line(120, y, 120, y + 84, sw=1)
    f.line(20, y + 24, 565, y + 24, sw=1)
    f.text(160, y + 18, "antes", size=12, bold=True)
    f.text(160, y + 40, "0", size=12, mono=True)
    f.text(160, y + 60, "-", size=12, mono=True)
    f.text(160, y + 78, "0.0", size=12, mono=True)
    for i in range(5):
        x = 238 + i * 70
        f.text(x, y + 18, str(i + 1), size=12, bold=True)
        f.text(x, y + 40, str(i + 1), size=12, mono=True)
        f.text(x, y + 60, notas[i], size=12, mono=True)
        f.text(x, y + 78, somas[i], size=12, mono=True)
    return f


# ---------------------------------------------------------------- capítulo 10
def losango(f, cx, cy, txt, w=120, h=56):
    f.poly([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)])
    f.text(cx, cy + 5, txt, size=13)


@figura("cap10-enquanto-x-faca")
def enq_faca():
    f = Fig(585, 330)
    # enquanto
    cx = 140
    f.text(cx, 20, "enquanto", size=15, bold=True, mono=True)
    f.arrow(cx, 30, cx, 58)
    losango(f, cx, 86, "condição?")
    f.arrow(cx, 114, cx, 150)
    f.text(cx + 8, 136, "sim", size=12, anchor="start")
    f.box(cx - 60, 150, 120, 44, "bloco", fill=CINZA_CLARO)
    f.path(f"M{cx-60},172 L{cx-95},172 L{cx-95},86 L{cx-62},86", arrow=True)
    f.path(f"M{cx+60},86 L{cx+100},86 L{cx+100},230 L{cx+4},230", arrow=True)
    f.text(cx + 108, 80, "não", size=12, anchor="start")
    f.text(cx, 250, "continua o programa", size=12)
    f.lines(cx, 285, ["testa ANTES:", "o bloco pode executar zero vezes"], size=12, bold=False)
    # faca-enquanto
    cx = 440
    f.text(cx, 20, "faca-enquanto", size=15, bold=True, mono=True)
    f.arrow(cx, 30, cx, 58)
    f.box(cx - 60, 58, 120, 44, "bloco", fill=CINZA_CLARO)
    f.arrow(cx, 102, cx, 138)
    losango(f, cx, 166, "condição?")
    f.path(f"M{cx-60},166 L{cx-95},166 L{cx-95},80 L{cx-62},80", arrow=True)
    f.text(cx - 100, 160, "sim", size=12, anchor="end")
    f.arrow(cx, 194, cx, 230)
    f.text(cx + 8, 216, "não", size=12, anchor="start")
    f.text(cx, 250, "continua o programa", size=12)
    f.lines(cx, 285, ["testa DEPOIS:", "o bloco executa pelo menos uma vez"], size=12)
    f.line(292, 15, 292, 310, sw=1, dash=True)
    return f


# ---------------------------------------------------------------- capítulo 11
@figura("cap11-lacos-aninhados")
def aninhados():
    import math
    f = Fig(585, 236)
    # relógio
    cx, cy, r = 105, 110, 85
    f.circle(cx, cy, r, sw=2.5)
    for k in range(60):
        a = math.radians(k * 6 - 90)
        r1 = r - (10 if k % 5 == 0 else 5)
        f.line(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a), sw=2 if k % 5 == 0 else 0.8)
    f.line(cx, cy, cx + 38 * math.cos(math.radians(-30)), cy + 38 * math.sin(math.radians(-30)), sw=6)
    f.line(cx, cy, cx, cy - 70, sw=2.5)
    f.circle(cx, cy, 5, fill=PRETO)
    f.text(cx, 212, "hora = laço de fora", size=12, bold=True)
    f.text(cx, 228, "minutos = laço de dentro", size=12)
    # grade da tabuada
    x0, y0 = 205, 40
    f.text(395, 22, "para cada i, j vai de 1 a 5", size=13, italic=True)
    for j in range(5):
        f.text(x0 + 70 + j * 50, y0 + 12, f"j={j+1}", size=12, mono=True)
    for i in range(3):
        y = y0 + 24 + i * 50
        f.text(x0 + 20, y + 28, f"i={i+1}", size=13, mono=True, bold=True)
        for j in range(5):
            f.box(x0 + 48 + j * 50, y, 44, 40, str((i + 1) * (j + 1)), size=14, mono=True,
                  fill=CINZA_CLARO if i == 1 else BRANCO)
        f.arrow(x0 + 50, y + 46, x0 + 290, y + 46, sw=1)
        if i < 2:
            f.path(f"M{x0+296},{y+20} C{x0+330},{y+30} {x0+330},{y+60} {x0+296},{y+68}", arrow=True, sw=1.2)
    f.text(x0 + 332, y0 + 92, "\\n", size=11, mono=True, anchor="start")
    f.text(x0 + 332, y0 + 106, "i++", size=11, mono=True, anchor="start")
    f.text(x0 + 332, y0 + 120, "j = 1", size=11, mono=True, anchor="start")
    return f


# ---------------------------------------------------------------- capítulo 12
@figura("cap12-escaninhos")
def escaninhos():
    f = Fig(585, 200)
    f.rect(120, 30, 345, 160, fill=CINZA_CLARO, sw=2.5)
    f.rect(232, 8, 120, 26, fill=BRANCO, sw=1.5)
    f.text(292, 27, "provas", size=15, mono=True, bold=True)
    for k in range(8):
        lin, col = divmod(k, 4)
        x, y = 135 + col * 80, 45 + lin * 72
        if k == 7:
            f.rect(x, y, 70, 60, fill=PRETO)
            f.poly([(x + 70, y), (x + 98, y + 8), (x + 98, y + 68), (x + 70, y + 60)], fill=BRANCO)
            f.rect(x + 10, y + 20, 50, 34, fill=BRANCO, sw=1)
            f.text(x + 35, y + 42, "prova", size=11)
        else:
            f.rect(x, y, 70, 60, fill=BRANCO)
            f.circle(x + 58, y + 32, 3, fill=PRETO)
        f.text(x + 14, y + 18, str(k), size=14, bold=True, fill=BRANCO if k == 7 else PRETO)
    f.lines(20, 90, ["um nome só,", "várias portinhas", "numeradas"], size=12, anchor="start")
    f.text(478, 110, "provas[7]", size=13, mono=True, anchor="start", bold=True)
    return f


def celulas(f, x, y, valores, w=70, h=40, fill=BRANCO, size=15, mono=True):
    for i, v in enumerate(valores):
        fl = fill[i] if isinstance(fill, list) else fill
        f.box(x + i * w, y, w, h, v, fill=fl, size=size, mono=mono)


@figura("cap12-vetor-indices")
def vetor_indices():
    f = Fig(585, 170)
    x0 = 110
    f.text(x0 - 12, 72, "notas", size=15, mono=True, bold=True, anchor="end")
    celulas(f, x0, 46, ["8.5", "6.0", "9.5", "7.0"], w=80, h=44)
    f.rect(x0 + 320, 46, 80, 44, fill="none", dash=True)
    f.line(x0 + 325, 50, x0 + 395, 86, sw=2)
    f.line(x0 + 325, 86, x0 + 395, 50, sw=2)
    for i in range(5):
        f.text(x0 + 40 + i * 80, 110, str(i), size=14, mono=True, bold=i < 4)
    f.text(x0 - 12, 110, "índice", size=12, anchor="end", italic=True)
    f.brace_h(x0, x0 + 320, 122)
    f.text(x0 + 160, 152, "real notas[4]: tamanho 4, índices de 0 a 3", size=13)
    f.lines(x0 + 360, 18, ["notas[4]", "não existe"], size=12, mono=False)
    f.text(x0 + 40, 28, "notas[0]", size=12, mono=True)
    f.text(x0 + 280, 28, "notas[3]", size=12, mono=True)
    return f


@figura("cap12-vetores-paralelos")
def paralelos():
    f = Fig(585, 170)
    x0 = 150
    f.rect(x0 + 2 * 90, 12, 90, 130, fill=CINZA_CLARO, sw=0)
    for i in range(4):
        f.text(x0 + 45 + i * 90, 30, str(i), size=14, mono=True, bold=True)
    f.text(x0 - 12, 30, "índice", size=12, anchor="end", italic=True)
    f.text(x0 - 12, 66, "nomes", size=15, mono=True, bold=True, anchor="end")
    celulas(f, x0, 42, ["Bia", "Caio", "Davi", "Eva"], w=90, h=40, fill=[BRANCO, BRANCO, CINZA, BRANCO], mono=False)
    f.text(x0 - 12, 120, "gols", size=15, mono=True, bold=True, anchor="end")
    celulas(f, x0, 96, ["7", "3", "9", "5"], w=90, h=40, fill=[BRANCO, BRANCO, CINZA, BRANCO])
    f.text(x0 + 225, 164, "nomes[2] e gols[2]: o mesmo jogador", size=13)
    return f


# ---------------------------------------------------------------- capítulo 13
NOTAS = [["8.0", "9.0", "7.5", "9.5"], ["5.0", "6.5", "7.0", "8.0"], ["7.0", "7.0", "8.0", "6.0"]]


@figura("cap13-matriz-linha-coluna")
def matriz():
    f = Fig(585, 262)
    x0, y0, w, h = 175, 50, 72, 40
    for c in range(4):
        f.text(x0 + w / 2 + c * w, y0 - 24, f"coluna {c}", size=12)
        f.text(x0 + w / 2 + c * w, y0 - 8, f"{c+1}º bim.", size=11, italic=True)
    nomes = ["Bia", "Caio", "Davi"]
    for l in range(3):
        f.text(x0 - 10, y0 + 18 + l * h, f"linha {l}", size=12, anchor="end")
        f.text(x0 - 10, y0 + 33 + l * h, nomes[l], size=11, anchor="end", italic=True)
        for c in range(4):
            alvo = (l, c) == (1, 2)
            linha_ou_col = l == 1 or c == 2
            fill = CINZA if alvo else (CINZA_CLARO if linha_ou_col else BRANCO)
            f.box(x0 + c * w, y0 + l * h, w, h, NOTAS[l][c], fill=fill, mono=True, bold=alvo, sw=3.5 if alvo else 1.5)
    f.path(f"M{x0+2*w+w/2},{y0+3*h+6} L{x0+2*w+w/2},{y0+3*h+40}", sw=1.5)
    f.text(x0 + 2 * w + w / 2, y0 + 3 * h + 62, "notas[1][2] = 7.0", size=15, mono=True, bold=True)
    f.text(x0 + 2 * w + w / 2, y0 + 3 * h + 82, "primeiro a linha, depois a coluna", size=12, italic=True)
    return f


@figura("cap13-totais")
def totais():
    f = Fig(585, 248)
    x0, y0, w, h = 120, 30, 70, 36
    for c in range(4):
        f.text(x0 + w / 2 + c * w, y0 - 10, f"{c}", size=12, mono=True)
    f.text(x0 + 4 * w + 60, y0 - 10, "soma da linha", size=11, bold=True)
    for l in range(3):
        f.text(x0 - 10, y0 + 24 + l * h, f"{l}", size=12, mono=True, anchor="end")
        celulas(f, x0, y0 + l * h, NOTAS[l], w=w, h=h, size=14)
        s = sum(float(v) for v in NOTAS[l])
        f.box(x0 + 4 * w + 22, y0 + l * h, 76, h, f"{s:.1f}", fill=CINZA_CLARO, size=14, mono=True, bold=True)
        f.arrow(x0 + 4 * w + 2, y0 + l * h + h / 2, x0 + 4 * w + 20, y0 + l * h + h / 2, sw=1.2)
    f.text(x0 - 10, y0 + 3 * h + 38, "soma da", size=11, bold=True, anchor="end")
    f.text(x0 - 10, y0 + 3 * h + 52, "coluna", size=11, bold=True, anchor="end")
    for c in range(4):
        s = sum(float(NOTAS[l][c]) for l in range(3))
        f.box(x0 + c * w, y0 + 3 * h + 22, w, h, f"{s:.1f}", fill=CINZA, size=14, mono=True, bold=True)
        f.arrow(x0 + c * w + w / 2, y0 + 3 * h + 2, x0 + c * w + w / 2, y0 + 3 * h + 20, sw=1.2)
    f.lines(292, 215, ["somar cada linha: laço de fora nas linhas, de dentro nas colunas",
                       "somar cada coluna: laço de fora nas colunas, de dentro nas linhas"], size=12)
    return f


@figura("cap13-diagonais")
def diagonais():
    f = Fig(585, 236)
    def grade(x0, y0, titulo, regra, princ):
        w = 56
        f.text(x0 + 1.5 * w, y0 - 14, titulo, size=14, bold=True)
        for l in range(3):
            for c in range(3):
                na = (l == c) if princ else (l + c == 2)
                f.box(x0 + c * w, y0 + l * w, w, w, f"[{l}][{c}]", fill=CINZA if na else BRANCO, size=13, mono=True, bold=na)
        f.text(x0 + 1.5 * w, y0 + 3 * w + 24, regra, size=13, mono=True)
    grade(60, 30, "principal", "linha == coluna", True)
    grade(357, 30, "secundária", "linha + coluna == N - 1", False)
    return f


# ---------------------------------------------------------------- capítulo 14
@figura("cap14-cadeia-indices")
def cadeia():
    f = Fig(585, 150)
    s = "ana beatriz souza"
    w = 32
    x0 = (585 - len(s) * w) / 2
    for i, ch in enumerate(s):
        inicial = i == 0 or s[i - 1] == " " and ch != " "
        fill = CINZA if inicial else (CINZA_CLARO if ch == " " else BRANCO)
        f.box(x0 + i * w, 40, w, 40, "␣" if ch == " " else ch, fill=fill, mono=True, size=16, bold=inicial)
        f.text(x0 + i * w + w / 2, 100, str(i), size=11, mono=True)
    f.text(x0, 28, "nome", size=14, mono=True, bold=True, anchor="start")
    f.text(x0 + len(s) * w, 28, "numero_caracteres(nome) = 17", size=12, mono=True, anchor="end")
    f.text(292, 128, "obter_caracter(nome, i) devolve a letra da posição i (de 0 a 16)", size=12)
    f.text(292, 146, "em cinza: letra logo depois de espaço = inicial → \"ABS\"", size=12)
    return f


# ---------------------------------------------------------------- capítulo 15
@figura("cap15-funcao-maquina")
def maquina():
    f = Fig(585, 230)
    # funil de entrada
    f.text(292, 18, "parâmetros", size=12, italic=True)
    for k, (n, v) in enumerate([("a", "8.0"), ("b", "9.0"), ("c", "7.0")]):
        f.box(190 + k * 74, 26, 64, 28, f"{n} = {v}", size=12, mono=True, rx=4)
        f.arrow(222 + k * 74, 56, 262 + k * 15, 82, sw=1.2)
    f.poly([(220, 76), (365, 76), (320, 100), (265, 100)], fill=CINZA_CLARO)
    # corpo
    f.rect(190, 100, 205, 72, fill=CINZA_CLARO, rx=8, sw=2.5)
    f.text(292, 126, "calcularMedia", size=15, mono=True, bold=True)
    f.text(292, 150, "(a + b + c) / 3", size=13, mono=True)
    f.circle(215, 160, 6, fill=BRANCO)
    f.circle(370, 160, 6, fill=BRANCO)
    # saída
    f.path("M292,172 L292,196 L420,196", arrow=True, sw=2)
    f.box(424, 182, 90, 28, "8.0", size=15, mono=True, bold=True, rx=4)
    f.text(468, 226, "media recebe 8.0", size=12)
    # quem chama
    f.lines(20, 120, ["media = calcularMedia(", "          n1, n2, n3)"], size=12, mono=True, anchor="start")
    f.path("M100,104 C110,60 150,42 186,40", arrow=True, sw=1.2, dash=True)
    f.text(352, 190, "retorne", size=12, mono=True)
    return f


def pote(f, x, y, valor, w=74, h=78, fill=CINZA_CLARO, riscado=None):
    f.rect(x + 6, y - 10, w - 12, 12, fill=CINZA, rx=3)
    f.rect(x, y, w, h, fill=fill, rx=10, sw=2)
    if riscado:
        f.text(x + w / 2, y + 30, riscado, size=15, mono=True)
        f.line(x + w / 2 - 14, y + 25, x + w / 2 + 14, y + 25, sw=2)
        f.text(x + w / 2, y + 60, valor, size=18, mono=True, bold=True)
    else:
        f.text(x + w / 2, y + 48, valor, size=18, mono=True, bold=True)


@figura("cap15-valor-referencia")
def valor_ref():
    f = Fig(585, 290)
    f.line(292, 10, 292, 280, sw=1, dash=True)
    # por valor
    f.text(146, 20, "Por valor", size=15, bold=True)
    f.text(146, 38, "comerPorValor(pote)", size=11, mono=True)
    f.text(60, 70, "inicio", size=12, italic=True)
    pote(f, 22, 92, "10")
    f.text(59, 196, "pote", size=13, mono=True, bold=True)
    f.rect(150, 58, 130, 160, fill="none", dash=True, rx=6)
    f.text(215, 76, "comerPorValor", size=11, italic=True)
    pote(f, 178, 108, "7", fill=BRANCO, riscado="10")
    f.text(215, 206, "biscoitos", size=12, mono=True, bold=True)
    f.path("M98,130 C125,130 150,140 176,140", arrow=True, sw=1.5)
    f.text(135, 122, "cópia", size=11, italic=True)
    f.lines(146, 244, ["a função come da cópia:", "pote continua com 10"], size=12)
    # por referência
    f.text(438, 20, "Por referência", size=15, bold=True)
    f.text(438, 38, "comerPorReferencia(pote)", size=11, mono=True)
    f.text(360, 70, "inicio", size=12, italic=True)
    pote(f, 320, 92, "7", riscado="10")
    f.text(357, 196, "pote", size=13, mono=True, bold=True)
    f.rect(440, 58, 135, 160, fill="none", dash=True, rx=6)
    f.text(508, 76, "comerPorReferencia", size=11, italic=True)
    f.rect(458, 112, 100, 30, fill=BRANCO, rx=4)
    f.text(508, 132, "&biscoitos", size=12, mono=True, bold=True)
    f.path("M458,127 C430,127 420,130 396,130", arrow=True, sw=2)
    f.lines(508, 170, ["outro nome", "para o pote"], size=11, italic=True)
    f.lines(438, 244, ["a função come do pote de", "verdade: pote fica com 7"], size=12)
    return f


@figura("cap15-pilha-chamadas")
def pilha():
    f = Fig(585, 222)
    estados = [
        ("1", [("inicio", "n1 ?")], ""),
        ("2", [("inicio", "n1 ?"), ("lerNotaValida", "nota = 8.0")], "chama"),
        ("3", [("inicio", "n1 = 8.0")], "retorna 8.0"),
        ("4", [("inicio", "n1, n2, n3"), ("calcularMedia", "a, b, c")], "chama"),
        ("5", [("inicio", "media = 8.0")], "retorna 8.0"),
        ("6", [("inicio", "media = 8.0"), ("mostrarSituacao", "media (cópia)")], "chama"),
    ]
    w, gap = 86, 11
    base = 150
    for k, (n, pilha_, acao) in enumerate(estados):
        x = 8 + k * (w + gap)
        f.line(x - 4, base + 2, x + w + 4, base + 2, sw=3)
        for j, (nome, var) in enumerate(pilha_):
            y = base - (j + 1) * 52
            topo = j == len(pilha_) - 1
            f.rect(x, y, w, 50, fill=CINZA_CLARO if topo else BRANCO, rx=3)
            f.text(x + w / 2, y + 20, nome, size=9 if len(nome) > 13 else (10 if len(nome) > 10 else 11), mono=True, bold=True)
            f.text(x + w / 2, y + 38, var, size=10, mono=True)
        f.badge(x + w / 2, base + 22, n, r=10)
        if acao:
            f.text(x + w / 2 - w / 2 - gap / 2, 16, acao, size=10, italic=True)
            f.arrow(x - gap - 2, 26, x + 6, 26, sw=1.2)
    f.lines(292, 200, ["cada chamada empilha uma caixa com as variáveis locais da função;",
                       "o retorne desempilha e devolve o valor a quem chamou"], size=11)
    return f


# ---------------------------------------------------------------- capítulo 16
@figura("cap16-onde-roda")
def onde_roda():
    f = Fig(585, 250)
    # navegador com console (F12)
    f.text(140, 16, "No navegador (F12 → Console)", size=12, bold=True)
    f.rect(5, 24, 275, 220, rx=6, sw=2)
    f.rect(5, 24, 275, 24, fill=CINZA_CLARO, rx=6, sw=2)
    for k in range(3):
        f.circle(20 + k * 14, 36, 4, fill=BRANCO, sw=1)
    f.rect(70, 29, 190, 14, fill=BRANCO, rx=7, sw=1)
    f.text(140, 112, "(a página)", size=12, italic=True, fill=CINZA_ESCURO)
    f.rect(5, 140, 275, 104, fill=BRANCO)
    f.rect(5, 140, 275, 20, fill=CINZA_CLARO)
    f.text(14, 155, "Elements", size=10, anchor="start")
    f.rect(70, 142, 56, 18, fill=BRANCO, sw=1)
    f.text(98, 155, "Console", size=10, bold=True)
    f.text(134, 155, "Sources", size=10, anchor="start")
    f.text(14, 180, '> console.log("Olá, Turma 1A!")', size=10, mono=True, anchor="start")
    f.text(14, 198, "Olá, Turma 1A!", size=10, mono=True, anchor="start")
    f.text(14, 216, "<· undefined", size=10, mono=True, anchor="start", fill=CINZA_ESCURO)
    f.text(14, 234, ">", size=10, mono=True, anchor="start")
    # VS Code + Node
    f.text(440, 16, "No VS Code, com Node.js", size=12, bold=True)
    f.rect(300, 24, 280, 220, rx=6, sw=2)
    f.rect(300, 24, 280, 24, fill=CINZA_CLARO, rx=6, sw=2)
    f.text(440, 41, "boletim.js", size=11, mono=True)
    f.rect(300, 48, 30, 196, fill=CINZA_CLARO)
    cod = ['const nome = "Bia"', 'console.log("Olá, " + nome)']
    for i, l in enumerate(cod):
        f.text(342, 72 + i * 18, l, size=10, mono=True, anchor="start")
    f.rect(330, 140, 250, 104, fill=BRANCO)
    f.rect(330, 140, 250, 20, fill=CINZA_CLARO)
    f.text(340, 155, "TERMINAL", size=10, anchor="start", bold=True)
    f.text(340, 180, "$ node boletim.js", size=10, mono=True, anchor="start")
    f.text(340, 198, "Olá, Bia", size=10, mono=True, anchor="start")
    f.text(340, 216, "$", size=10, mono=True, anchor="start")
    return f


# ---------------------------------------------------------------- capítulo 18
@figura("cap18-copia-e-compartilhado")
def ref_array():
    f = Fig(585, 230)
    f.line(250, 10, 250, 220, sw=1, dash=True)
    # número copiado
    f.text(125, 20, "Número: cópia", size=14, bold=True)
    f.text(60, 52, "total", size=13, mono=True, bold=True)
    f.box(20, 60, 80, 40, "50", size=16, mono=True)
    f.text(190, 52, "n", size=13, mono=True, bold=True)
    f.rect(150, 60, 80, 40, fill=CINZA_CLARO)
    f.text(176, 86, "50", size=14, mono=True)
    f.line(162, 80, 190, 80, sw=1.8)
    f.text(212, 86, "0", size=16, mono=True, bold=True)
    f.arrow(100, 80, 148, 80)
    f.text(124, 72, "cópia", size=11, italic=True)
    f.lines(125, 140, ["n = 0 muda só a cópia:", "total continua 50"], size=12)
    # array compartilhado
    f.text(420, 20, "Array: o mesmo", size=14, bold=True)
    f.box(270, 56, 80, 32, "notas", size=13, mono=True, bold=True, rx=4)
    f.box(270, 128, 80, 32, "v", size=13, mono=True, bold=True, rx=4)
    f.rect(420, 82, 140, 50, fill=BRANCO, sw=2)
    f.line(490, 82, 490, 132, sw=1.5)
    f.text(442, 104, "8", size=14, mono=True)
    f.line(434, 99, 450, 99, sw=1.8)
    f.text(462, 124, "0", size=17, mono=True, bold=True)
    f.text(525, 114, "6", size=17, mono=True, bold=True)
    f.text(455, 150, "0", size=10, mono=True)
    f.text(525, 150, "1", size=10, mono=True)
    f.path("M350,72 C385,72 395,90 418,98", arrow=True, sw=2)
    f.path("M350,144 C385,144 395,126 418,118", arrow=True, sw=2)
    f.lines(420, 186, ["notas e v são dois nomes para o mesmo array:", "v[0] = 0 muda o array de verdade"], size=12)
    return f


# ---------------------------------------------------------------- capítulo 19
@figura("cap19-arvore-dom")
def dom():
    f = Fig(585, 330)
    itens = [  # (nível, texto, destaque, y_alvo_na_página)
        (0, "document", False, None),
        (1, "html", False, None),
        (2, "head", False, None),
        (3, "meta", False, None),
        (3, "title", False, None),
        (2, "body", False, None),
        (3, "h1", False, None),
        (3, "p", False, None),
        (3, "input #alunos", True, 124),
        (3, "p", False, None),
        (3, "input #lugares", True, 186),
        (3, "button #calcular", True, 222),
        (3, "div #resultado", True, 262),
    ]
    y0, dy = 20, 23
    pais = {}
    for k, (n, t, dest, alvo) in enumerate(itens):
        y = y0 + k * dy
        x = 15 + n * 26
        pais[n] = (x, y)
        if n > 0:
            px, py = pais[n - 1]
            f.path(f"M{px+6},{py+6} L{px+6},{y-4} L{x-3},{y-4}", sw=1)
        wbox = 9 * len(t) + 14
        f.rect(x, y - 15, wbox, 20, fill=CINZA_CLARO if dest else BRANCO, rx=3, sw=1.2)
        f.text(x + 7, y, t, size=12, mono=True, anchor="start", bold=dest)
        if alvo:
            f.path(f"M{x+wbox+2},{y-5} C{x+wbox+50},{y-5} {x+wbox+40},{alvo} 333,{alvo}", sw=1.2, dash=True, arrow=True)
    # página desenhada
    f.rect(335, 20, 245, 280, rx=6, sw=2)
    f.rect(335, 20, 245, 22, fill=CINZA_CLARO, rx=6, sw=2)
    f.text(457, 36, "Excursão", size=11)
    f.text(345, 70, "Ônibus da excursão", size=15, bold=True, anchor="start")
    f.text(345, 102, "Quantos alunos vão?", size=11, anchor="start")
    f.rect(345, 112, 130, 22, fill=BRANCO, sw=1.2)
    f.text(352, 128, "90", size=12, mono=True, anchor="start")
    f.text(345, 164, "Quantos lugares tem cada ônibus?", size=11, anchor="start")
    f.rect(345, 174, 130, 22, fill=BRANCO, sw=1.2)
    f.text(352, 190, "40", size=12, mono=True, anchor="start")
    f.rect(345, 210, 80, 24, fill=CINZA_CLARO, rx=4, sw=1.2)
    f.text(385, 227, "Calcular", size=11)
    f.rect(345, 248, 225, 26, fill="none", dash=True, sw=1)
    f.text(352, 266, "São necessários 3 ônibus.", size=11, anchor="start")
    f.text(457, 320, "a página que você vê", size=11, italic=True)
    f.text(110, 320, "o DOM, na memória", size=11, italic=True)
    return f


def mini_pagina(f, x, y, alunos, lugares, resultado, clicado=False, w=170):
    f.rect(x, y, w, 150, rx=5, sw=1.5)
    f.rect(x, y, w, 16, fill=CINZA_CLARO, rx=5, sw=1.5)
    f.rect(x + 10, y + 28, 90, 20, fill=BRANCO, sw=1)
    f.text(x + 16, y + 43, alunos, size=11, mono=True, anchor="start")
    f.rect(x + 10, y + 56, 90, 20, fill=BRANCO, sw=1)
    f.text(x + 16, y + 71, lugares, size=11, mono=True, anchor="start")
    f.rect(x + 10, y + 86, 70, 22, fill=PRETO if clicado else CINZA_CLARO, rx=4, sw=1)
    f.text(x + 45, y + 101, "Calcular", size=10, fill=BRANCO if clicado else PRETO)
    f.rect(x + 8, y + 116, w - 16, 24, fill="none", dash=True, sw=1)
    f.text(x + w / 2, y + 133, resultado, size=10)


@figura("cap19-evento-clique")
def evento():
    f = Fig(585, 250)
    mini_pagina(f, 5, 40, "90", "40", "", clicado=True)
    # cursor
    f.poly([(70, 136), (70, 156), (75, 151), (80, 160), (83, 158), (78, 149), (85, 149)], fill=BRANCO, sw=1.2)
    f.badge(90, 18, 1)
    f.text(110, 23, "clique", size=12, anchor="start", bold=True)
    f.lines(90, 212, ['evento "click"', "no botão"], size=11)
    # função
    f.arrow(180, 115, 212, 115, sw=2)
    f.rect(215, 40, 160, 150, fill=CINZA_CLARO, rx=6, sw=1.5)
    f.badge(295, 18, 2)
    f.text(315, 23, "calcular()", size=12, anchor="start", bold=True, mono=True)
    cod = ["N = Number(", "  campoAlunos.value)", "C = Number(", "  campoLugares.value)", "onibus = 3"]
    for i, l in enumerate(cod):
        f.text(223, 66 + i * 22, l, size=10, mono=True, anchor="start")
    f.lines(295, 212, ["o navegador chama", "a função entregue"], size=11)
    # resultado
    f.arrow(378, 115, 408, 115, sw=2)
    mini_pagina(f, 410, 40, "90", "40", "São necessários 3 ônibus.")
    f.badge(495, 18, 3)
    f.text(515, 23, "DOM", size=12, anchor="start", bold=True)
    f.lines(495, 212, ["resultado.textContent", "muda; a tela redesenha"], size=11)
    f.text(292, 246, 'botao.addEventListener("click", calcular)', size=11, mono=True)
    return f


# ---------------------------------------------------------------- capítulo 20
@figura("cap20-arquitetura")
def arquitetura():
    f = Fig(585, 330)
    def caixa(x, y, w, h, titulo, sub, fill=BRANCO):
        f.rect(x, y, w, h, fill=fill, rx=5)
        f.text(x + w / 2, y + 19, titulo, size=12, mono=True, bold=True)
        if sub:
            f.lines(x + w / 2, y + 36, sub, size=10, gap=13)
    # página
    caixa(10, 10, 565, 50, "a página (HTML)", ["entrada: #nome #n1 #n2 #n3 #freq #lancar   ·   saída: #mensagem #boletim #resumo"], fill=CINZA_CLARO)
    f.arrow(160, 60, 160, 90, sw=2)
    f.text(168, 80, 'clique → addEventListener("click", lancar)', size=10, anchor="start", mono=True)
    caixa(10, 92, 300, 64, "lancar()", ["lê os campos com lerNumero()", "valida (R2): erro → #mensagem e return"])
    f.arrow(160, 156, 160, 180, sw=2)
    caixa(10, 182, 300, 50, "media()  situacao()", ["R3 e R4: traduzidas do Portugol"])
    f.arrow(160, 232, 160, 256, sw=2)
    caixa(10, 258, 300, 64, "nomes  medias  situacoes", ["arrays paralelos, com push", "(vetores do capítulo 12)"])
    # atualizar
    f.path("M310,290 L345,290", arrow=True, sw=2)
    caixa(347, 182, 228, 140, "atualizar()", None)
    caixa(360, 210, 202, 40, "boletim()", ["R5: uma linha por aluno"], fill=CINZA_CLARO)
    caixa(360, 262, 202, 46, "resumo()", ["R6: contadores e maior média"], fill=CINZA_CLARO)
    f.path("M461,182 L461,64", sw=2, arrow=True, dash=True)
    f.lines(470, 112, ["textContent de", "#boletim e #resumo", "(R7)"], size=10, anchor="start")
    return f


def main():
    os.makedirs(SAIDA, exist_ok=True)
    so = set(sys.argv[1:])
    for nome, fn in FIGURAS.items():
        if so and nome not in so:
            continue
        with open(os.path.join(SAIDA, nome + ".svg"), "w", encoding="utf-8") as arq:
            arq.write(fn().svg())
    print(f"{len(FIGURAS)} figuras em {os.path.relpath(SAIDA, RAIZ)}/")


if __name__ == "__main__":
    main()
