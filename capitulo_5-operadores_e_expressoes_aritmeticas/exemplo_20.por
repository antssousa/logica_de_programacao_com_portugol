/*
 * Exemplo 20 — As quatro operações com números reais
 * A Bia testa os operadores +, -, * e / com duas variáveis do tipo real
 * e mostra cada resultado em uma linha.
 */
programa
{
	funcao inicio()
	{
		real numero1 = 20.0, numero2 = 5.0, adicao, subtracao, multiplicacao, divisao

		adicao = numero1 + numero2
		subtracao = numero1 - numero2
		multiplicacao = numero1 * numero2
		divisao = numero1 / numero2

		escreva("Adição: ", adicao, "\n")
		escreva("Subtração: ", subtracao, "\n")
		escreva("Multiplicação: ", multiplicacao, "\n")
		escreva("Divisão: ", divisao, "\n")
	}
}
