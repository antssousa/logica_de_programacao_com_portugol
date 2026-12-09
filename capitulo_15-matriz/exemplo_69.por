/*
 * Exemplo 69 — Mapa de lugares do auditório
 * A Turma 1A vai apresentar uma peça no auditório, que tem 5 fileiras
 * com 6 cadeiras cada. Uma matriz 5 x 6 guarda a situação de cada
 * cadeira (0 = livre). O programa zera a matriz e mostra o mapa.
 */
programa
{
	funcao inicio()
	{
		inteiro cadeira[5][6]

		// valor inicial 0 (livre) para cada cadeira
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
	}
}
