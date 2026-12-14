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

PROBLEMA = """### Problema {n} – Exemplo

- **Tarefa:** algo.
- **Entrada:** um inteiro.
- **Saída:** um inteiro.
- **Restrições:** 0 a 10.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `1` | `1` |

"""

SOLUCAO = """**Problema {n}.** Resposta.

| Passo | x |
| --- | --- |
| 1 | 1 |

"""

TABELA = "| Passo | x |\n| --- | --- |\n| 1 | 2 |\n\n"

CAPITULO_MINIMO = (
    "# Capítulo 9 – Exemplo\n\n"
    "## Objetivos de aprendizagem\n\n1. Um.\n2. Dois.\n3. Três.\n\n"
    "## Situação-problema\n\nTexto.\n\n"
    "## Testes de mesa\n\n" + TABELA + TABELA +
    "## Erros comuns\n\nTexto.\n\n"
    "## Para pensar\n\nTexto.\n\n"
    "## Exercícios sugeridos\n\n"
    "### Fixação\n\n" + "".join(f"**Exercício 9.{i}** e\n" for i in range(1, 5)) +
    "\n### Aplicação\n\n" + "".join(f"**Exercício 9.{i}** e\n" for i in range(5, 9)) +
    "\n### Desafio\n\n" + "".join(f"**Exercício 9.{i}** e\n" for i in range(9, 13)) +
    "\n## Treino olímpico\n\n" + PROBLEMA.format(n=1) + PROBLEMA.format(n=2) +
    "## Resumo do capítulo\n\n- Texto.\n\n"
    "## Gabarito comentado\n\n" + "".join(f"**Exercício 9.{i}** r\n" for i in range(1, 13)) +
    "\n" + SOLUCAO.format(n=1) + SOLUCAO.format(n=2)
)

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
    """Confere um capítulo de teste.

    Para facilitar os testes, o texto traz o gabarito no fim, depois de
    '## Gabarito comentado'. Essa parte vai para um arquivo separado, como no
    livro, em que as respostas ficam em gabaritos/.
    """
    capitulo, _, gabarito = texto.partition("## Gabarito comentado\n")
    with tempfile.TemporaryDirectory() as pasta:
        cap = Path(pasta) / "capitulo.md"
        gab = Path(pasta) / "gabarito.md"
        cap.write_text(capitulo, encoding="utf-8")
        gab.write_text("# Gabarito\n\n" + gabarito, encoding="utf-8")
        return vc.verificar(cap, gab)


class TestModeloDeCapitulo(unittest.TestCase):
    def test_capitulo_minimo_passa(self):
        self.assertEqual(verificar_texto(CAPITULO_MINIMO), [])

    def test_capitulos_do_livro_passam(self):
        capitulos = sorted((RAIZ / "livro").glob("capitulo-*.md"))
        self.assertTrue(capitulos, "nenhum capítulo encontrado em livro/")
        for cap in capitulos:
            with self.subTest(capitulo=cap.name):
                self.assertEqual(vc.verificar(cap), [])

    def test_gabarito_dentro_do_capitulo(self):
        with tempfile.TemporaryDirectory() as pasta:
            cap = Path(pasta) / "capitulo.md"
            gab = Path(pasta) / "gabarito.md"
            cap.write_text(CAPITULO_MINIMO, encoding="utf-8")
            gab.write_text(CAPITULO_MINIMO.partition("## Gabarito comentado\n")[2],
                           encoding="utf-8")
            erros = vc.verificar(cap, gab)
        self.assertTrue(any("seção de gabarito" in e for e in erros))

    def test_sem_arquivo_de_gabarito(self):
        with tempfile.TemporaryDirectory() as pasta:
            cap = Path(pasta) / "capitulo.md"
            cap.write_text(CAPITULO_MINIMO.partition("## Gabarito comentado\n")[0],
                           encoding="utf-8")
            erros = vc.verificar(cap, Path(pasta) / "nao-existe.md")
        self.assertTrue(any("falta o arquivo de gabarito" in e for e in erros))

    def test_gabaritos_existem_para_todos_os_capitulos(self):
        for cap in sorted((RAIZ / "livro").glob("capitulo-*.md")):
            with self.subTest(capitulo=cap.name):
                self.assertTrue((RAIZ / "gabaritos" / cap.name).exists())

    def test_falta_secao(self):
        texto = CAPITULO_MINIMO.replace("## Erros comuns", "## Outra coisa")
        self.assertIn("falta a seção 'Erros comuns'", verificar_texto(texto))

    def test_secoes_fora_de_ordem(self):
        texto = CAPITULO_MINIMO.replace("## Para pensar\n\nTexto.\n\n", "")
        texto = texto.replace("## Objetivos", "## Para pensar\n\nTexto.\n\n## Objetivos")
        self.assertTrue(any("fora da ordem" in e for e in verificar_texto(texto)))

    def test_poucos_exercicios(self):
        texto = CAPITULO_MINIMO.replace("**Exercício 9.12** e\n", "")
        self.assertIn("são 11 exercícios (mínimo 12)", verificar_texto(texto))

    def test_falta_nivel_desafio(self):
        texto = CAPITULO_MINIMO.replace("### Desafio", "### Extra")
        self.assertIn("falta o nível de exercícios 'Desafio'", verificar_texto(texto))

    def test_exercicio_com_numero_de_outro_capitulo(self):
        texto = CAPITULO_MINIMO.replace("**Exercício 9.3** e\n", "**Exercício 8.3** e\n", 1)
        self.assertIn("Exercício 8.3 com número de outro capítulo (este é o 9)", verificar_texto(texto))

    def test_exercicio_sem_gabarito(self):
        texto = CAPITULO_MINIMO.replace("**Exercício 9.12** r\n", "")
        self.assertIn("exercícios sem resposta no gabarito: [12]", verificar_texto(texto))

    def test_falta_secao_olimpiada(self):
        texto = CAPITULO_MINIMO.replace("## Treino olímpico", "## Outros")
        self.assertIn("falta a seção 'Treino olímpico'", verificar_texto(texto))

    def test_um_problema_so(self):
        texto = CAPITULO_MINIMO.replace(PROBLEMA.format(n=2), "")
        self.assertTrue(any("são 1 problemas" in e for e in verificar_texto(texto)))

    def test_problemas_demais(self):
        extra = PROBLEMA.format(n=3) + PROBLEMA.format(n=4)
        texto = CAPITULO_MINIMO.replace("## Resumo", extra + "## Resumo")
        self.assertTrue(any("são 4 problemas" in e for e in verificar_texto(texto)))

    def test_olimpiada_sem_restricoes(self):
        texto = CAPITULO_MINIMO.replace("- **Restrições:** 0 a 10.\n", "", 1)
        self.assertIn("problema 1 de olimpíada sem o campo 'Restrições:'",
                      verificar_texto(texto))

    def test_olimpiada_sem_tarefa(self):
        texto = CAPITULO_MINIMO.replace("- **Tarefa:** algo.\n", "")
        self.assertIn("problema 2 de olimpíada sem o campo 'Tarefa:'", verificar_texto(texto))

    def test_olimpiada_sem_exemplos(self):
        texto = CAPITULO_MINIMO.replace("| Exemplo |", "| Caso |", 1)
        self.assertIn("problema 1 de olimpíada sem tabela de exemplos", verificar_texto(texto))

    def test_olimpiada_sem_solucao(self):
        texto = CAPITULO_MINIMO.replace(SOLUCAO.format(n=2), "")
        self.assertIn("problema 2 de olimpíada sem solução no gabarito", verificar_texto(texto))

    def test_olimpiada_solucao_sem_teste_de_mesa(self):
        texto = CAPITULO_MINIMO.replace(SOLUCAO.format(n=1), "**Problema 1.** Resposta.\n\n")
        self.assertIn("problema 1 de olimpíada sem teste de mesa no gabarito",
                      verificar_texto(texto))

    def test_objetivos_demais(self):
        texto = CAPITULO_MINIMO.replace("3. Três.", "3. Três.\n4. A.\n5. B.\n6. C.")
        self.assertTrue(any("6 objetivos" in e for e in verificar_texto(texto)))

    def test_um_teste_de_mesa_so(self):
        texto = CAPITULO_MINIMO.replace(TABELA + TABELA, TABELA)
        self.assertTrue(any("tem 1 tabela(s)" in e for e in verificar_texto(texto)))


class TestBlocosPortugol(unittest.TestCase):
    def erros(self, bloco):
        (lang, codigo, linha, marcas), = vc.blocos_de_codigo(bloco)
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

    def test_bloco_marcado_como_erro_nao_e_conferido(self):
        errado = PROGRAMA_OK.replace("\t}\n}", "\t}").replace("```portugol", "```portugol erro")
        self.assertEqual(verificar_texto(CAPITULO_MINIMO + "\n" + errado), [])
        sem_marca = PROGRAMA_OK.replace("\t}\n}", "\t}")
        self.assertTrue(any("chaves" in e for e in verificar_texto(CAPITULO_MINIMO + "\n" + sem_marca)))

    def test_bloco_sem_linguagem(self):
        texto = CAPITULO_MINIMO + "\n```\nalgo\n```\n"
        self.assertTrue(any("sem linguagem" in e for e in verificar_texto(texto)))



class TestTrechos(unittest.TestCase):
    TRECHO_OK = "```portugol trecho\n\t\treal x = mat.raiz(16.0, 2.0)\n```\n"

    def test_trecho_igual_ao_programa(self):
        self.assertEqual(vc.verificar_blocos(PROGRAMA_OK + "\n" + self.TRECHO_OK), [])

    def test_trecho_diferente(self):
        trecho = self.TRECHO_OK.replace("16.0", "25.0")
        erros = vc.verificar_blocos(PROGRAMA_OK + "\n" + trecho)
        self.assertTrue(any("trecho diferente" in e for e in erros))

    def test_trecho_com_recuo_diferente(self):
        trecho = self.TRECHO_OK.replace("\t\treal", "\treal")
        erros = vc.verificar_blocos(PROGRAMA_OK + "\n" + trecho)
        self.assertTrue(any("trecho diferente" in e for e in erros))

    def test_trecho_sem_programa_antes(self):
        erros = vc.verificar_blocos(self.TRECHO_OK)
        self.assertTrue(any("trecho diferente" in e for e in erros))


if __name__ == "__main__":
    unittest.main()
