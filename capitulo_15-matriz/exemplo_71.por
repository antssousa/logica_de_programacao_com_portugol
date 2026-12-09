/*
 * Exemplo 71 — Notas do grupo de estudos
 * O grupo de estudos da Bia tem 3 alunos, e cada um fez 6 avaliações.
 * A matriz tem uma linha por aluno e 7 colunas: as colunas 0 a 5 guardam
 * as notas e a coluna 6 guarda a média.
 */
programa
{
	funcao inicio()
	{
		real notasAlunos[3][7], totalNotaAluno
		inteiro linha, coluna

		para (linha = 0; linha < 3; linha++) {
			escreva("\n")
			totalNotaAluno = 0.0
			para (coluna = 0; coluna < 6; coluna++) {
				escreva("Digite a ", coluna + 1, "ª nota do aluno ", linha + 1, ": ")
				leia(notasAlunos[linha][coluna])
				totalNotaAluno = totalNotaAluno + notasAlunos[linha][coluna]
			}
			notasAlunos[linha][6] = totalNotaAluno / 6
		}
		para (linha = 0; linha < 3; linha++) {
			escreva("\n")
			para (coluna = 0; coluna < 7; coluna++) {
				escreva(notasAlunos[linha][coluna], " - ")
			}
		}
	}
}
