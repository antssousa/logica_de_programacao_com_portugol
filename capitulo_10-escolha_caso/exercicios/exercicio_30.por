/*
 * Exercício 30 — Vogal ou não?
 * No jogo de soletrar da aula de Português, leia uma letra minúscula e
 * diga, usando escolha, se ela é uma vogal.
 */
programa
{
	funcao inicio()
	{
		caracter letra

		escreva("Digite uma letra minúscula: ")
		leia(letra)
		escolha (letra) {
			caso 'a':
				escreva("A letra digitada é uma vogal.")
			pare
			caso 'e':
				escreva("A letra digitada é uma vogal.")
			pare
			caso 'i':
				escreva("A letra digitada é uma vogal.")
			pare
			caso 'o':
				escreva("A letra digitada é uma vogal.")
			pare
			caso 'u':
				escreva("A letra digitada é uma vogal.")
			pare
			caso contrario:
				escreva("A letra digitada não é uma vogal.")
		}
	}
}
