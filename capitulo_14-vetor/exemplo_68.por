/*
 * Exemplo 68 — Acima da média
 * O time de futsal da escola tem 11 inscritos. O programa guarda o
 * número da camisa e quantos gols cada um fez no campeonato e, no fim,
 * mostra quem marcou mais gols que a média do time.
 */
programa
{
	funcao inicio()
	{
		real gols[11], totalGols = 0.0, mediaGols
		inteiro numeroCamisa[11]

		// laço para guardar os valores nos vetores
		para (inteiro cont = 0; cont < 11; cont++) {
			escreva("Digite quantos gols o ", cont + 1, "º jogador fez: ")
			leia(gols[cont])
			escreva("Digite o número da camisa do ", cont + 1, "º jogador: ")
			leia(numeroCamisa[cont])
			totalGols = totalGols + gols[cont]
		}
		escreva("\n")
		escreva("---------------")
		mediaGols = totalGols / 11
		escreva("Média de gols do time: ", mediaGols)
		escreva("---------------")
		escreva("\n")
		// laço para mostrar só quem ficou acima da média
		para (inteiro cont = 0; cont < 11; cont++) {
			se (gols[cont] > mediaGols) {
				escreva("\nAcima da média: ", gols[cont], " gols - Camisa: ", numeroCamisa[cont])
			}
		}
	}
}
