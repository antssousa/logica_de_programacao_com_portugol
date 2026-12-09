/*
 * Exercício 23 — Calendário escolar
 * Mostre um menu com os quatro bimestres e, conforme a opção, a data
 * aproximada de início de cada um. Para outra opção, "Opção inválida!!".
 */
programa
{
	funcao inicio()
	{
		inteiro opcao

		escreva("Bimestres do ano letivo:\n")
		escreva("1 - 1º bimestre\n")
		escreva("2 - 2º bimestre\n")
		escreva("3 - 3º bimestre\n")
		escreva("4 - 4º bimestre\n")
		escreva("Escolha o bimestre: ")
		leia(opcao)
		se (opcao == 1) {
			escreva("O 1º bimestre começa em fevereiro.")
		} senao se (opcao == 2) {
			escreva("O 2º bimestre começa em abril.")
		} senao se (opcao == 3) {
			escreva("O 3º bimestre começa em agosto, depois das férias.")
		} senao se (opcao == 4) {
			escreva("O 4º bimestre começa em outubro.")
		} senao {
			escreva("Opção inválida!!")
		}
	}
}
