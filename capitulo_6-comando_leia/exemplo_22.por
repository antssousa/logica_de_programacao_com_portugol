/*
 * Exemplo 22 — Três formas de atribuir valores
 * Revisão do capítulo anterior: valor fixo, valor de outra variável e
 * resultado de uma conta. No fim, o programa calcula quanto a turma paga
 * pelas cópias da apostila.
 */
programa
{
	funcao inicio()
	{
		// 1) Atribuição por valor fixo
		cadeia escola = "Escola Estadual Monteiro Lobato"
		real mediaAprovacao = 7.0

		// 2) Atribuição pelo valor de outra variável
		inteiro qtdAlunos = 30, qtdProvasImpressas
		qtdProvasImpressas = qtdAlunos

		// 3) Atribuição pelo resultado de uma operação
		real precoCopia = 0.25, total, qtdCopias
		qtdCopias = 40.0
		total = precoCopia * qtdCopias
		escreva("A turma deve pagar R$ ", total)
	}
}
