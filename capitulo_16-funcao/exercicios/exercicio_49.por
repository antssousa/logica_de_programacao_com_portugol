/*
 * Exercício 49 — Função que classifica a letra
 * Escreva uma função que leia uma letra minúscula e retorne o texto
 * "é uma vogal" ou "não é uma vogal". Em inicio(), mostre a resposta.
 */
programa
{
	funcao cadeia verificaLetra() {
		caracter letra

		escreva("Digite uma letra minúscula: ")
		leia(letra)
		se (letra == 'a' ou letra == 'e' ou letra == 'i' ou letra == 'o' ou letra == 'u') {
			retorne "é uma vogal"
		} senao {
			retorne "não é uma vogal"
		}
	}

	funcao inicio()
	{
		cadeia resposta

		resposta = verificaLetra()
		escreva("A letra digitada ", resposta)
	}
}
