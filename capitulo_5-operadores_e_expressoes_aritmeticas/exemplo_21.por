/*
 * Exemplo 21 — Divisão inteira e resto
 * A professora Helena tem 10 alunos para dividir em grupos de 3. Com
 * inteiros, a divisão / dá quantos grupos completos se formam e o
 * operador % dá quantos alunos sobram.
 */
programa
{
	funcao inicio()
	{
		inteiro alunos = 10, porGrupo = 3, adicao, subtracao, multiplicacao, grupos, sobram

		adicao = alunos + porGrupo
		subtracao = alunos - porGrupo
		multiplicacao = alunos * porGrupo
		grupos = alunos / porGrupo
		sobram = alunos % porGrupo

		escreva("Adição: ", adicao, "\n")
		escreva("Subtração: ", subtracao, "\n")
		escreva("Multiplicação: ", multiplicacao, "\n")
		escreva("Grupos completos (quociente): ", grupos, "\n")
		escreva("Alunos que sobram (resto): ", sobram, "\n")
	}
}
