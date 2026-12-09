/*
 * Exercício 15 — Aprovado ou recuperação
 * Leia o nome e as duas notas de um aluno. Se a média for 6.0 ou mais,
 * mostre APROVADO(A); caso contrário, EM RECUPERAÇÃO.
 */
programa
{
	funcao inicio()
	{
		cadeia nome
		real nota1, nota2, media

		escreva("Digite o seu nome: ")
		leia(nome)
		escreva("Digite a sua primeira nota: ")
		leia(nota1)
		escreva("Digite a sua segunda nota: ")
		leia(nota2)
		media = (nota1 + nota2) / 2
		se (media >= 6.0) {
			escreva(nome, ": APROVADO(A)")
		} senao {
			escreva(nome, ": EM RECUPERAÇÃO")
		}
	}
}
