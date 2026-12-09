/*
 * Exercício 10 — Ficha rápida
 * Leia o nome, a idade e a altura de um aluno e mostre tudo em uma
 * única frase.
 */
programa
{
	funcao inicio()
	{
		cadeia nome
		inteiro idade
		real altura

		escreva("Digite o seu nome: ")
		leia(nome)
		escreva("Digite a sua idade: ")
		leia(idade)
		escreva("Digite a sua altura: ")
		leia(altura)
		escreva("Seu nome é ", nome, ", você tem ", idade, " anos e ", altura, " m de altura.")
	}
}
