/*
 * Exercício 20 — Saldo da cantina
 * O cartão da cantina pode ter saldo positivo ou estar zerado/negativo.
 * Leia o saldo (inteiro, em reais) e diga se ainda há crédito.
 */
programa
{
	funcao inicio()
	{
		inteiro saldo

		escreva("Digite o saldo do cartão: ")
		leia(saldo)
		se (saldo > 0) {
			escreva("Você ainda tem crédito.")
		} senao {
			escreva("Sem crédito: o saldo está zerado ou negativo.")
		}
	}
}
