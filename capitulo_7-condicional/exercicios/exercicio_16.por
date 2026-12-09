/*
 * Exercício 16 — Prova de recuperação
 * Amplie o Exercício 15: quem ficar em recuperação faz mais uma prova.
 * Leia essa nota; com 5.0 ou mais o aluno é aprovado, senão reprovado.
 */
programa
{
	funcao inicio()
	{
		cadeia nome
		real nota1, nota2, notaRecuperacao, media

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
			escreva(nome, ": EM RECUPERAÇÃO\n")
			escreva("Digite a nota da recuperação: ")
			leia(notaRecuperacao)
			se (notaRecuperacao >= 5.0) {
				escreva(nome, ": APROVADO(A)")
			} senao {
				escreva(nome, ": REPROVADO(A)")
			}
		}
	}
}
