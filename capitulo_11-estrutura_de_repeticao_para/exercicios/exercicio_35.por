/*
 * Exercício 35 — Notas da prova da Turma 1A
 * A Turma 1A tem 25 alunos. Leia a nota de cada um e mostre a maior
 * nota, a menor nota e a média da turma.
 */
programa
{
	funcao inicio()
	{
		real nota, soma, media, maiorNota, menorNota
		inteiro contador

		soma = 0.0
		maiorNota = 0.0
		menorNota = 0.0
		para (contador = 1; contador <= 25; contador++) {
			escreva("Digite a nota do aluno ", contador, ": ")
			leia(nota)
			soma = soma + nota
			se (contador == 1) {
				maiorNota = nota
				menorNota = nota
			} senao {
				se (nota > maiorNota) {
					maiorNota = nota
				}
				se (nota < menorNota) {
					menorNota = nota
				}
			}
		}
		media = soma / 25
		escreva("\nMaior nota: ", maiorNota)
		escreva("\nMenor nota: ", menorNota)
		escreva("\nMédia da turma: ", media)
	}
}
