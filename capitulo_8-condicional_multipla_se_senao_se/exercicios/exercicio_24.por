/*
 * Exercício 24 — Palavras para a redação
 * Para ajudar na aula de redação, leia uma vogal minúscula e mostre
 * cinco palavras que começam com ela. Para outro caractere, mostre
 * "Vogal inexistente.".
 */
programa
{
	funcao inicio()
	{
		caracter vogal

		escreva("Digite uma vogal minúscula: ")
		leia(vogal)
		se (vogal == 'a') {
			escreva("Amizade, Aprender, Atenção, Ânimo, Argumento.")
		} senao se (vogal == 'e') {
			escreva("Escola, Esforço, Exemplo, Estudo, Empatia.")
		} senao se (vogal == 'i') {
			escreva("Ideia, Igualdade, Imaginação, Interesse, Início.")
		} senao se (vogal == 'o') {
			escreva("Objetivo, Opinião, Organização, Orgulho, Ousadia.")
		} senao se (vogal == 'u') {
			escreva("União, Universo, Útil, Uniforme, Urgente.")
		} senao {
			escreva("Vogal inexistente.")
		}
	}
}
