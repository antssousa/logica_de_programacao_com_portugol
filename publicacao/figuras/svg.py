# Pequena biblioteca para desenhar as figuras do livro em SVG.
# Tudo em preto, branco e cinza (o miolo é impresso em P&B).
# Escala: 5 unidades = 1 mm. Largura padrão 585 = 117 mm (largura útil da página).
import re
from xml.sax.saxutils import escape

PRETO = "#000"
CINZA_ESCURO = "#777"
CINZA = "#bbb"
CINZA_CLARO = "#e6e6e6"
BRANCO = "#fff"
SANS = "DejaVu Sans, Liberation Sans, sans-serif"
MONO = "DejaVu Sans Mono, Liberation Mono, monospace"


class Fig:
    def __init__(self, w=585, h=200, mm=0.2):
        # mm: milímetros por unidade no tamanho impresso (0.2 = 585 unidades em 117 mm)
        self.w, self.h, self.mm = w, h, mm
        self.els = []

    # --- primitivas ---
    def add(self, s):
        self.els.append(s)

    def rect(self, x, y, w, h, fill=BRANCO, sw=1.5, rx=0, dash=False, stroke=PRETO):
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, cx, cy, r, fill=BRANCO, sw=1.5, stroke=PRETO, dash=False):
        d = ' stroke-dasharray="5 3"' if dash else ""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def ellipse(self, cx, cy, rx, ry, fill=BRANCO, sw=1.5):
        self.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{PRETO}" stroke-width="{sw}"/>')

    def poly(self, pts, fill=BRANCO, sw=1.5, close=True, dash=False):
        p = " ".join(f"{x},{y}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        f = fill if close else "none"
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<{tag} points="{p}" fill="{f}" stroke="{PRETO}" stroke-width="{sw}" stroke-linejoin="round"{d}/>')

    def path(self, d, fill="none", sw=1.5, arrow=False, dash=False, stroke=PRETO):
        m = ' marker-end="url(#seta)"' if arrow else ""
        ds = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{m}{ds}/>')

    def line(self, x1, y1, x2, y2, sw=1.5, arrow=False, dash=False, stroke=PRETO):
        self.path(f"M{x1},{y1} L{x2},{y2}", sw=sw, arrow=arrow, dash=dash, stroke=stroke)

    def arrow(self, x1, y1, x2, y2, sw=1.5, dash=False):
        self.line(x1, y1, x2, y2, sw=sw, arrow=True, dash=dash)

    def text(self, x, y, s, size=15, anchor="middle", bold=False, mono=False, fill=PRETO, italic=False):
        fam = MONO if mono else SANS
        # espaços seguidos (recuo de código, separações) não podem ser colapsados
        s = re.sub(r"(?<= ) | (?= )|^ ", "\u00a0", s)
        b = ' font-weight="bold"' if bold else ""
        it = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b}{it}>{escape(s)}</text>')

    def lines(self, x, y, linhas, size=15, gap=None, **kw):
        gap = gap or size * 1.3
        for i, s in enumerate(linhas):
            self.text(x, y + i * gap, s, size=size, **kw)

    def badge(self, x, y, n, r=11):
        """Círculo preto com número branco (para numerar áreas e passos)."""
        self.circle(x, y, r, fill=PRETO)
        self.text(x, y + 5, str(n), size=14, bold=True, fill=BRANCO)

    def box(self, x, y, w, h, s, fill=BRANCO, size=15, mono=False, bold=False, rx=0, dash=False, sw=1.5):
        self.rect(x, y, w, h, fill=fill, rx=rx, dash=dash, sw=sw)
        if isinstance(s, str):
            s = [s]
        gap = size * 1.25
        y0 = y + h / 2 - (len(s) - 1) * gap / 2 + size * 0.35
        for i, t in enumerate(s):
            self.text(x + w / 2, y0 + i * gap, t, size=size, mono=mono, bold=bold)

    def brace_h(self, x1, x2, y, down=True, sw=1.3):
        """Chave horizontal entre x1 e x2; a ponta aponta para baixo (down) ou para cima."""
        k = 8 if down else -8
        xm = (x1 + x2) / 2
        self.path(f"M{x1},{y} q0,{k} {k if k>0 else -k},{k} L{xm-8},{y+k} q8,0 8,{k} q0,{-k} 8,{-k} L{x2-8},{y+k} q8,0 8,{-k}", sw=sw)

    # --- saída ---
    def svg(self):
        defs = (
            '<defs>'
            '<marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker>'
            '<pattern id="hachura" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="8" height="8" fill="#fff"/><line x1="0" y1="0" x2="0" y2="8" stroke="#000" stroke-width="1.6"/></pattern>'
            '<pattern id="pontos" width="7" height="7" patternUnits="userSpaceOnUse">'
            '<rect width="7" height="7" fill="#fff"/><circle cx="3.5" cy="3.5" r="1.2" fill="#000"/></pattern>'
            '</defs>'
        )
        corpo = "\n".join(self.els)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w*self.mm:.1f}mm" height="{self.h*self.mm:.1f}mm" font-family="{SANS}" xml:space="preserve">\n'
            f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>\n{defs}\n{corpo}\n</svg>\n'
        )
