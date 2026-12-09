/*
 * Exemplo 79 — Variável global
 * Para que a notaAjustada seja vista em todo o programa, ela é
 * declarada fora das funções. Assim, inicio() altera o valor e a função
 * imprimirNotaAjustada() consegue mostrá-lo.
 */
programa
{
	inteiro notaAjustada

	funcao inicio()
	{
		inteiro nota = 6

		se (nota == 6) {
			notaAjustada = 7
		}
		imprimirNotaAjustada()
	}

	funcao imprimirNotaAjustada() {
		escreva("A nota ajustada é: ", notaAjustada)
	}
}
