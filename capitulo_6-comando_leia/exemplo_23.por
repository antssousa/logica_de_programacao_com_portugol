/*
 * Exemplo 23 — Lendo valores do teclado
 * O mesmo cálculo das cópias do Exemplo 22, mas agora o preço da cópia e
 * a quantidade são digitados por quem usa o programa.
 */
programa
{
	funcao inicio()
	{
		real precoCopia, total, qtdCopias

		leia(precoCopia)
		leia(qtdCopias)
		total = precoCopia * qtdCopias
		escreva("A turma deve pagar R$ ", total)
	}
}
