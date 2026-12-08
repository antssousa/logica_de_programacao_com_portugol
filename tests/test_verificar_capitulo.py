"""Testes do verificador do modelo de capítulo.

Rodar com: python3 -m unittest discover -s tests
"""

import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import verificar_capitulo as vc  # noqa: E402

CAPITULO_MINIMO = """# Capítulo 9 – Exemplo

## Objetivos de aprendizagem

1. Um.
2. Dois.
3. Três.

## Situação-problema

Texto.

## Teste de mesa

| Passo | x |
| --- | --- |
| 1 | 2 |

## Erros comuns

Texto.

## Para pensar

Texto.

## Exercícios

### Fixação

**1.** a
**2.** b
**3.** c

### Aplicação

**4.** d
**5.** e
**6.** f

### Desafio

**7.** g

### Problemas no estilo olimpíada

**8.** h

- **Entrada:** um inteiro.
- **Saída:** um inteiro.
- **Restrições:** 0 a 10.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `1` | `1` |

## Resumo do capítulo

- Texto.

## Gabarito comentado

**1.** a
**2.** b
**3.** c
**4.** d
**5.** e
**6.** f
**7.** g
**8.** h
"""

PROGRAMA_OK = """```portugol
programa
{
\tinclua biblioteca Matematica --> mat

\tfuncao inicio()
\t{
\t\treal x = mat.raiz(16.0, 2.0)
\t\tescreva("Resultado: {", x, "}\\n")
\t}
}
```
"""


def verificar_texto(texto):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(texto)
    try:
        return vc.verificar(f.name)
    finally:
        Path(f.name).unlink()


class TestModeloDeCapitulo(unittest.TestCase):
    def test_capitulo_minimo_passa(self):
        self.assertEqual(verificar_texto(CAPITULO_MINIMO), [])

    def test_capitulos_do_livro_passam(self):
        capitulos = sorted((RAIZ / "livro").glob("capitulo-*.md"))
        self.assertTrue(capitulos, "nenhum capítulo encontrado em livro/")
        for cap in capitulos:
            with self.subTest(capitulo=cap.name):
                self.assertEqual(vc.verificar(cap), [])

    def test_falta_secao(self):
        texto = CAPITULO_MINIMO.replace("## Erros comuns", "## Outra coisa")
        self.assertIn("falta a seção 'Erros comuns'", verificar_texto(texto))

    def test_secoes_fora_de_ordem(self):
        texto = CAPITULO_MINIMO.replace("## Para pensar\n\nTexto.\n\n", "")
        texto = texto.replace("## Objetivos", "## Para pensar\n\nTexto.\n\n## Objetivos")
        self.assertTrue(any("fora da ordem" in e for e in verificar_texto(texto)))

    def test_poucos_exercicios(self):
        texto = CAPITULO_MINIMO.replace("**8.** h\n\n- **Entrada", "- **Entrada")
        self.assertIn("são 7 exercícios (mínimo 8)", verificar_texto(texto))

    def test_falta_nivel_desafio(self):
        texto = CAPITULO_MINIMO.replace("### Desafio", "### Extra")
        self.assertIn("falta o nível de exercícios 'Desafio'", verificar_texto(texto))

    def test_exercicio_sem_gabarito(self):
        texto = CAPITULO_MINIMO.rstrip().rsplit("\n", 1)[0] + "\n"
        self.assertIn("exercícios sem resposta no gabarito: [8]", verificar_texto(texto))

    def test_falta_nivel_olimpiada(self):
        texto = CAPITULO_MINIMO.replace("### Problemas no estilo olimpíada", "### Mais")
        self.assertIn("falta o nível de exercícios 'Problemas no estilo olimpíada'",
                      verificar_texto(texto))

    def test_olimpiada_sem_restricoes(self):
        texto = CAPITULO_MINIMO.replace("- **Restrições:** 0 a 10.\n", "")
        self.assertIn("problemas de olimpíada sem o campo 'Restrições:'",
                      verificar_texto(texto))

    def test_olimpiada_sem_exemplos(self):
        texto = CAPITULO_MINIMO.replace("| Exemplo |", "| Caso |")
        self.assertIn("problemas de olimpíada sem tabela de exemplos", verificar_texto(texto))

    def test_objetivos_demais(self):
        texto = CAPITULO_MINIMO.replace("3. Três.", "3. Três.\n4. A.\n5. B.\n6. C.")
        self.assertTrue(any("6 objetivos" in e for e in verificar_texto(texto)))

    def test_teste_de_mesa_sem_tabela(self):
        texto = CAPITULO_MINIMO.replace("| Passo | x |", "| Linha | x |")
        self.assertTrue(any("Teste de mesa" in e for e in verificar_texto(texto)))


class TestBlocosPortugol(unittest.TestCase):
    def erros(self, bloco):
        (lang, codigo, linha), = vc.blocos_de_codigo(bloco)
        return vc.verificar_portugol(codigo, linha)

    def test_programa_correto(self):
        self.assertEqual(self.erros(PROGRAMA_OK), [])

    def test_chave_faltando(self):
        bloco = PROGRAMA_OK.replace("\t}\n}", "\t}")
        self.assertTrue(any("chaves" in e for e in self.erros(bloco)))

    def test_sintaxe_visualg(self):
        bloco = PROGRAMA_OK.replace("real x = mat", "real x <- mat")
        self.assertTrue(any("<-" in e for e in self.erros(bloco)))

    def test_operador_de_c(self):
        bloco = PROGRAMA_OK.replace("real x = mat.raiz(16.0, 2.0)",
                                    "logico ok = verdadeiro && falso")
        self.assertTrue(any("operador lógico" in e for e in self.erros(bloco)))

    def test_biblioteca_sem_inclua(self):
        bloco = PROGRAMA_OK.replace("\tinclua biblioteca Matematica --> mat\n", "")
        self.assertTrue(any("'mat'" in e for e in self.erros(bloco)))

    def test_palavra_com_acento(self):
        bloco = PROGRAMA_OK.replace("funcao inicio", "função inicio")
        self.assertTrue(any("acento" in e for e in self.erros(bloco)))

    def test_programa_sem_inicio(self):
        bloco = PROGRAMA_OK.replace("funcao inicio()", "funcao comecar()")
        self.assertIn("programa sem funcao inicio()", " ".join(self.erros(bloco)))

    def test_bloco_sem_linguagem(self):
        texto = CAPITULO_MINIMO + "\n```\nalgo\n```\n"
        self.assertTrue(any("sem linguagem" in e for e in verificar_texto(texto)))


if __name__ == "__main__":
    unittest.main()
