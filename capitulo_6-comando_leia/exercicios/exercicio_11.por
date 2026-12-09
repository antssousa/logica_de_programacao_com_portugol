/*
 * Exercício 11 — Mural da turma
 * Para o mural da sala, leia o nome de um aluno e a frase preferida
 * dele e mostre as duas informações juntas.
 */
programa
{
	funcao inicio()
	{
		cadeia nome, frase

		escreva("Digite o seu nome: ")
		leia(nome)
		escreva("Digite sua frase preferida: ")
		leia(frase)
		escreva("A frase preferida de ", nome, " é: ", frase)
	}
}
