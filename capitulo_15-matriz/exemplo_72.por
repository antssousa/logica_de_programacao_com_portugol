/*
 * Exemplo 72 — Matriz de notas com nomes
 * Versão do Exemplo 71 para 2 alunos, com um vetor para os nomes. No
 * fim, cada aluno aparece com suas notas, a média e a situação:
 * aprovado com média 7.0 ou mais, recuperação abaixo disso.
 */
programa
{
	funcao inicio()
	{
		real notaAluno[2][7], totalNotaAluno
		inteiro linha, coluna
		cadeia nomeAluno[2]

		para (linha = 0; linha < 2; linha++) {
			escreva("\n")
			totalNotaAluno = 0.0
			escreva("Digite o nome do ", linha + 1, "º aluno: ")
			leia(nomeAluno[linha])
			para (coluna = 0; coluna < 6; coluna++) {
				escreva("Digite a ", coluna + 1, "ª nota de ", nomeAluno[linha], ": ")
				leia(notaAluno[linha][coluna])
				totalNotaAluno = totalNotaAluno + notaAluno[linha][coluna]
			}
			notaAluno[linha][6] = totalNotaAluno / 6
		}
		para (linha = 0; linha < 2; linha++) {
			escreva("\n")
			escreva("Aluno: ", nomeAluno[linha], " - Notas: ")
			para (coluna = 0; coluna < 7; coluna++) {
				se (coluna == 6) {
					escreva("Média final: ", notaAluno[linha][6])
					se (notaAluno[linha][6] >= 7.0) {
						escreva(" - Aprovado(a)")
					} senao {
						escreva(" - Recuperação")
					}
				} senao {
					escreva(notaAluno[linha][coluna], " - ")
				}
			}
		}
	}
}
