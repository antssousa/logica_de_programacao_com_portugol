/*
 * Exercício 41 — Meta de 100 reais, só valores positivos
 * Melhore o Exercício 38: não aceite contribuição zero ou negativa
 * (peça de novo com faca...enquanto). Mostre quantas contribuições
 * foram necessárias para chegar a 100.
 */
programa
{
	funcao inicio()
	{
		inteiro contribuicao, soma, quantidadeContribuicoes

		soma = 0
		quantidadeContribuicoes = 0
		enquanto (soma < 100) {
			faca {
				escreva("Digite o valor da contribuição (maior que zero): ")
				leia(contribuicao)
			} enquanto (contribuicao <= 0)
			soma = soma + contribuicao
			quantidadeContribuicoes++
		}
		escreva("Contribuições necessárias para chegar a 100: ", quantidadeContribuicoes)
	}
}
