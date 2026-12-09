/*
 * Exercício 12 — Cadastro na biblioteca
 * A biblioteca da escola faz um cadastro com nome, idade, altura (para
 * a carteirinha), se o aluno já tem carteirinha (verdadeiro ou falso)
 * e o turno (M, T ou N). Leia todos os dados e mostre um por linha.
 */
programa
{
	funcao inicio()
	{
		cadeia nome
		inteiro idade
		real altura
		logico temCarteirinha
		caracter turno

		escreva("Digite seu nome: ")
		leia(nome)
		escreva("Digite sua idade: ")
		leia(idade)
		escreva("Digite a sua altura: ")
		leia(altura)
		escreva("Já tem carteirinha? verdadeiro ou falso: ")
		leia(temCarteirinha)
		escreva("Qual é o seu turno? M, T ou N: ")
		leia(turno)

		escreva("Seus dados\n")
		escreva("Nome: ", nome, "\n")
		escreva("Idade: ", idade, "\n")
		escreva("Altura: ", altura, "\n")
		escreva("Tem carteirinha: ", temCarteirinha, "\n")
		escreva("Turno: ", turno, "\n")
	}
}
