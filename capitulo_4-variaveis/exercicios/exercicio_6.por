/*
 * Exercício 6 — Ficha do aluno
 * A secretaria precisa de um programa que guarde e mostre os dados de
 * um aluno: nome, turno, matrícula, data de nascimento e ano que cursa.
 * Atribua valores fixos e exiba todos eles, um por linha.
 */
programa
{
	funcao inicio()
	{
		cadeia nomeAluno
		caracter turnoAluno
		inteiro matriculaAluno
		cadeia dataNascimentoAluno
		inteiro anoAluno

		nomeAluno = "Beatriz Souza"
		turnoAluno = 'M'
		matriculaAluno = 2234
		dataNascimentoAluno = "15/04/2010"
		anoAluno = 1

		escreva("Informações do Aluno\n")
		escreva("Nome: ", nomeAluno, "\n")
		escreva("Turno (M/T/N): ", turnoAluno, "\n")
		escreva("Matrícula: ", matriculaAluno, "\n")
		escreva("Data de nascimento: ", dataNascimentoAluno, "\n")
		escreva("Ano: ", anoAluno, "º")
	}
}
