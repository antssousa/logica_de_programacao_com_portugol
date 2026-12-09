/*
 * Exercício 27 — Combos da cantina
 * A cantina vende sete itens e tem três promoções, testadas nesta
 * ordem: 10 pães de queijo e pelo menos 1 suco dão 10% de desconto;
 * pelo menos 1 coxinha OU 1 fatia de bolo dão 15%; (1 achocolatado E 1
 * fruta) OU pelo menos 1 pacote de biscoito dão 5%. Leia as quantidades
 * e mostre o total, com e sem desconto.
 */
programa
{
	funcao inicio()
	{
		inteiro qtdPaoQueijo, qtdSuco, qtdCoxinha, qtdBolo, qtdAchocolatado, qtdFruta, qtdBiscoito
		real precoPaoQueijo, precoSuco, precoCoxinha, precoBolo, precoAchocolatado, precoFruta, precoBiscoito
		real precoTotal, desconto, precoTotalDescontado

		precoPaoQueijo = 1.50
		precoSuco = 4.00
		precoCoxinha = 5.00
		precoBolo = 3.50
		precoAchocolatado = 3.00
		precoFruta = 1.00
		precoBiscoito = 2.50

		escreva("--------------------|CANTINA|--------------------")
		escreva("\nPão de queijo: R$ ", precoPaoQueijo)
		escreva("\nSuco: R$ ", precoSuco)
		escreva("\nCoxinha: R$ ", precoCoxinha)
		escreva("\nFatia de bolo: R$ ", precoBolo)
		escreva("\nAchocolatado: R$ ", precoAchocolatado)
		escreva("\nFruta: R$ ", precoFruta)
		escreva("\nPacote de biscoito: R$ ", precoBiscoito)
		escreva("\n--------------------|PROMOÇÕES|-------------------")
		escreva("\n10 pães de queijo e 1 suco: 10% de desconto.")
		escreva("\n1 coxinha ou 1 fatia de bolo: 15% de desconto.")
		escreva("\n1 achocolatado e 1 fruta, ou 1 biscoito: 5% de desconto.")
		escreva("\n-------------------------------------------------")
		escreva("\nQuantos pães de queijo: ")
		leia(qtdPaoQueijo)
		escreva("Quantos sucos: ")
		leia(qtdSuco)
		escreva("Quantas coxinhas: ")
		leia(qtdCoxinha)
		escreva("Quantas fatias de bolo: ")
		leia(qtdBolo)
		escreva("Quantos achocolatados: ")
		leia(qtdAchocolatado)
		escreva("Quantas frutas: ")
		leia(qtdFruta)
		escreva("Quantos pacotes de biscoito: ")
		leia(qtdBiscoito)

		desconto = 0.0
		se (qtdPaoQueijo >= 10 e qtdSuco >= 1) {
			desconto = 0.10
		} senao se (qtdCoxinha >= 1 ou qtdBolo >= 1) {
			desconto = 0.15
		} senao se ((qtdAchocolatado >= 1 e qtdFruta >= 1) ou qtdBiscoito >= 1) {
			desconto = 0.05
		}

		precoTotal = (precoPaoQueijo * qtdPaoQueijo) + (precoSuco * qtdSuco) + (precoCoxinha * qtdCoxinha) + (precoBolo * qtdBolo) + (precoAchocolatado * qtdAchocolatado) + (precoFruta * qtdFruta) + (precoBiscoito * qtdBiscoito)
		precoTotalDescontado = precoTotal - (precoTotal * desconto)
		se (desconto > 0.0) {
			escreva("\nTotal sem desconto: R$ ", precoTotal)
			escreva("\nDesconto: ", desconto * 100, "%")
			escreva("\nValor do desconto: R$ ", precoTotal - precoTotalDescontado)
			escreva("\nTotal com desconto: R$ ", precoTotalDescontado)
		} senao {
			escreva("\nTotal: R$ ", precoTotal)
		}
	}
}
