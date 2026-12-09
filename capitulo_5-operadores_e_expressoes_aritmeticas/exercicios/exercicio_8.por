/*
 * Exercício 8 — Parênteses mudam a ordem
 * Para a excursão, cada um dos 100 alunos do 1º ano levará mais 5
 * professores acompanhantes, e o lanche será servido 2 vezes. Calcule
 * quantos lanches são necessários usando (alunos + professores) x vezes
 * e mostre a conta completa.
 */
programa
{
	funcao inicio()
	{
		inteiro alunos, professores, vezes, lanches

		alunos = 100
		professores = 5
		vezes = 2
		lanches = (alunos + professores) * vezes

		escreva("(", alunos, " + ", professores, ") x ", vezes, " = ", lanches)
	}
}
