/*
 * Exemplo 70 — Reservando uma cadeira
 * Continuação do Exemplo 69: o usuário digita a fileira (0 a 4) e a
 * coluna (0 a 5) da cadeira que quer reservar, ela recebe -1 e o mapa é
 * mostrado de novo. O programa ainda não confere se os números estão
 * dentro dos limites; digitar 5 na fileira causa erro de execução.
 */
programa
{
	funcao inicio()
	{
		inteiro cadeira[5][6], fileiraEscolhida, colunaEscolhida

		para (inteiro linha = 0; linha < 5; linha++) {
			para (inteiro coluna = 0; coluna < 6; coluna++) {
				cadeira[linha][coluna] = 0
			}
		}
		escreva("Mapa do auditório\n")
		escreva("\n_______________________________________________\n")
		escreva("                     # PALCO #                   \n")
		para (inteiro linha = 0; linha < 5; linha++) {
			escreva("\n")
			para (inteiro coluna = 0; coluna < 6; coluna++) {
				escreva("C(", linha, coluna, "): ", cadeira[linha][coluna], " | ")
			}
		}
		escreva("\n_____________________FUNDO_____________________\n")
		escreva("Digite a fileira da cadeira que deseja reservar (0 a 4): ")
		leia(fileiraEscolhida)
		escreva("Digite a coluna da cadeira que deseja reservar (0 a 5): ")
		leia(colunaEscolhida)
		cadeira[fileiraEscolhida][colunaEscolhida] = -1

		escreva("\n_______________________________________________\n")
		escreva("                     # PALCO #                   \n")
		para (inteiro linha = 0; linha < 5; linha++) {
			escreva("\n")
			para (inteiro coluna = 0; coluna < 6; coluna++) {
				se (cadeira[linha][coluna] == -1) {
					escreva("    ****    |")
				} senao {
					escreva("C(", linha, coluna, "): ", cadeira[linha][coluna], " | ")
				}
			}
		}
		escreva("\n_____________________FUNDO_____________________\n")
	}
}
