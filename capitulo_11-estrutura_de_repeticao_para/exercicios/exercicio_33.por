/*
 * Exercício 33 — Leitores da biblioteca
 * Leia quantas páginas cada um de 10 alunos leu no mês e conte quantos
 * leram mais de 50 páginas.
 */
programa
{
	funcao inicio()
	{
		inteiro paginas, aluno, maisDeCinquenta

		maisDeCinquenta = 0
		para (aluno = 1; aluno <= 10; aluno++) {
			escreva("Páginas lidas pelo aluno ", aluno, ": ")
			leia(paginas)
			se (paginas > 50) {
				maisDeCinquenta++
			}
		}
		escreva("Alunos que leram mais de 50 páginas: ", maisDeCinquenta)
	}
}
