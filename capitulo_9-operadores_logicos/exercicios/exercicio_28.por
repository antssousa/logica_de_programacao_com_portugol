/*
 * Exercício 28 — Situação no bimestre
 * A média é a média do trabalho e da prova. Com média 7.0 ou mais e
 * menos de 10 faltas, o aluno está aprovado; com média de 5.0 até
 * abaixo de 7.0 e menos de 10 faltas, em recuperação; nos demais casos
 * (média abaixo de 5.0 ou 10 faltas ou mais), reprovado.
 */
programa
{
	funcao inicio()
	{
		real notaTrabalho, notaProva, media
		inteiro numeroFaltas

		escreva("Digite a nota do trabalho: ")
		leia(notaTrabalho)
		escreva("Digite a nota da prova: ")
		leia(notaProva)
		escreva("Digite a quantidade de faltas do aluno: ")
		leia(numeroFaltas)
		media = (notaTrabalho + notaProva) / 2
		se (media >= 7.0 e numeroFaltas < 10) {
			escreva("O aluno está aprovado.")
		} senao se (media >= 5.0 e numeroFaltas < 10) {
			escreva("O aluno está em recuperação.")
		} senao {
			escreva("O aluno está reprovado.")
		}
	}
}
