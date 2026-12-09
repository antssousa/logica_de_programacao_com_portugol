/*
 * Exemplo 25 — Avisando o que digitar
 * Versão melhorada do Exemplo 24: um escreva antes do leia diz ao
 * usuário qual valor o programa espera.
 */
programa
{
	funcao inicio()
	{
		inteiro qtdAlunos

		escreva("Digite a quantidade de alunos presentes: ")
		leia(qtdAlunos)
		escreva("Quantidade de alunos presentes: ", qtdAlunos)
	}
}
