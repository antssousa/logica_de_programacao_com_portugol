/*
 * Exercício 55 — Reajuste de preços da cantina
 * Leia o preço atual do salgado e do suco, o valor do reajuste e qual
 * item será reajustado (S para salgado ou J para suco). Uma função
 * recebe o preço por referência e soma o reajuste a ele. Mostre os dois
 * preços finais, arredondados com 2 casas.
 */
programa
{
	inclua biblioteca Matematica --> mat

	funcao reajustarPreco(real &preco, real reajuste) {
		preco = preco + reajuste
	}

	funcao inicio()
	{
		real precoSalgado, precoSuco, reajuste
		caracter item

		escreva("Digite o preço atual do salgado: R$ ")
		leia(precoSalgado)
		escreva("Digite o preço atual do suco: R$ ")
		leia(precoSuco)
		escreva("Digite o valor do reajuste: R$ ")
		leia(reajuste)
		escreva("S - Salgado\nJ - Suco\nEscolha o item a reajustar: ")
		leia(item)
		se (item == 'S') {
			reajustarPreco(precoSalgado, reajuste)
		} senao se (item == 'J') {
			reajustarPreco(precoSuco, reajuste)
		} senao {
			escreva("\nItem inválido, nenhum preço foi alterado.")
		}
		escreva("\nPreço do salgado: R$ ", mat.arredondar(precoSalgado, 2))
		escreva("\nPreço do suco: R$ ", mat.arredondar(precoSuco, 2))
	}
}
