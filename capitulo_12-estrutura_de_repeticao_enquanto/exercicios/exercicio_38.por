/*
 * Exercício 38 — Meta de 100 reais
 * A turma quer juntar R$ 100,00 para a festa. Leia as contribuições
 * (valores inteiros) até que a soma chegue a 100 e mostre quantas
 * contribuições foram necessárias.
 */
programa
{
	funcao inicio()
	{
		inteiro contribuicao, soma, quantidadeContribuicoes

		soma = 0
		quantidadeContribuicoes = 0
		enquanto (soma < 100) {
			escreva("Digite o valor da contribuição: ")
			leia(contribuicao)
			soma = soma + contribuicao
			quantidadeContribuicoes++
		}
		escreva("Contribuições necessárias para chegar a 100: ", quantidadeContribuicoes)
	}
}
