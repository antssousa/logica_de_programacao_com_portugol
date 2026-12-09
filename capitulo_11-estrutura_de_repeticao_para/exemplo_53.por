/*
 * Exemplo 53 — Números de inscrição da olimpíada
 * A escola inscreveu 15 alunos na olimpíada de matemática. Os números
 * de inscrição vão de 2101 a 2115; o próprio contador do laço gera o
 * número de cada aluno.
 */
programa
{
	funcao inicio()
	{
		inteiro inscricao
		cadeia nomeAluno

		para (inscricao = 2101; inscricao <= 2115; inscricao++) {
			escreva("\n\nDigite o nome do(a) aluno(a): ")
			leia(nomeAluno)
			escreva("O número de inscrição de ", nomeAluno, " é ", inscricao)
		}
	}
}
