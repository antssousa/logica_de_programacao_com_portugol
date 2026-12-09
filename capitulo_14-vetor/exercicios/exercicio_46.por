/*
 * Exercício 46 — Artilheiro do interclasses
 * Leia o nome e os gols dos 11 jogadores da Turma 1A no campeonato
 * interclasses, guardando-os em dois vetores, e mostre o artilheiro.
 */
programa
{
	funcao inicio()
	{
		cadeia nomes[11], artilheiro
		inteiro gols[11], contador, maiorQuantidadeGols

		maiorQuantidadeGols = 0
		artilheiro = ""
		para (contador = 0; contador < 11; contador++) {
			escreva("Digite o nome do ", contador + 1, "º jogador: ")
			leia(nomes[contador])
			escreva("Digite a quantidade de gols de ", nomes[contador], ": ")
			leia(gols[contador])
			se (contador == 0) {
				maiorQuantidadeGols = gols[contador]
				artilheiro = nomes[contador]
			} senao {
				se (gols[contador] > maiorQuantidadeGols) {
					maiorQuantidadeGols = gols[contador]
					artilheiro = nomes[contador]
				}
			}
		}
		escreva("\nArtilheiro: ", artilheiro, " - ", maiorQuantidadeGols, " gols.")
	}
}
