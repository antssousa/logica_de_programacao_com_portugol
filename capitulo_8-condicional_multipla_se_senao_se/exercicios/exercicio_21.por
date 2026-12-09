/*
 * Exercício 21 — Dia da semana do horário
 * No horário de aulas, os dias são numerados de 1 (domingo) a 7
 * (sábado). Leia um número e mostre o nome do dia, ou "Opção inválida".
 */
programa
{
	funcao inicio()
	{
		inteiro numero
		cadeia dia

		escreva("Digite um número de 1 a 7: ")
		leia(numero)
		dia = ""
		se (numero == 1) {
			dia = "Domingo"
		} senao se (numero == 2) {
			dia = "Segunda-feira"
		} senao se (numero == 3) {
			dia = "Terça-feira"
		} senao se (numero == 4) {
			dia = "Quarta-feira"
		} senao se (numero == 5) {
			dia = "Quinta-feira"
		} senao se (numero == 6) {
			dia = "Sexta-feira"
		} senao se (numero == 7) {
			dia = "Sábado"
		} senao {
			escreva("Opção inválida")
		}
		escreva(dia)
	}
}
