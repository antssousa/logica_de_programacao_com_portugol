/*
 * Exercício 13 — Número secreto
 * Na brincadeira do intervalo, o número secreto é 5. Leia um palpite
 * entre 1 e 10 e mostre "Você acertou!" somente se o palpite for igual
 * ao número secreto.
 */
programa
{
	funcao inicio()
	{
		inteiro palpite

		escreva("Digite um número entre 1 e 10: ")
		leia(palpite)
		se (palpite == 5) {
			escreva("Você acertou!")
		}
	}
}
