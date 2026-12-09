/*
 * Exercício 22 — Frutas da merenda
 * A nutricionista da escola montou um quadro com as frutas da merenda e
 * a principal vitamina de cada uma. Leia a letra da fruta e mostre o
 * nome e a vitamina; para outra letra, "Resposta inválida!".
 */
programa
{
	funcao inicio()
	{
		caracter letra

		escreva("Frutas da merenda\n")
		escreva("L - Laranja\n")
		escreva("M - Manga\n")
		escreva("A - Acerola\n")
		escreva("U - Uva\n")
		escreva("Digite uma letra: ")
		leia(letra)
		se (letra == 'L') {
			escreva("\nFruta: Laranja")
			escreva("\nVitamina: C")
		} senao se (letra == 'M') {
			escreva("\nFruta: Manga")
			escreva("\nVitamina: A")
		} senao se (letra == 'A') {
			escreva("\nFruta: Acerola")
			escreva("\nVitamina: C")
		} senao se (letra == 'U') {
			escreva("\nFruta: Uva")
			escreva("\nVitamina: K")
		} senao {
			escreva("Resposta inválida!")
		}
	}
}
