/*
 * Exercício 40 — Pote de balas com relatório
 * Versão do Exercício 36 sem limite de tentativas: o jogador continua
 * enquanto responder "sim". No fim, mostre quantas tentativas foram
 * feitas e qual erro foi mais comum (palpite acima ou abaixo de 82).
 */
programa
{
	funcao inicio()
	{
		cadeia resposta
		inteiro palpite, quantidadeTentativas, erroAcima, erroAbaixo

		resposta = "sim"
		quantidadeTentativas = 0
		erroAbaixo = 0
		erroAcima = 0
		enquanto (resposta == "sim") {
			escreva("Quantas balas tem o pote? ")
			leia(palpite)
			se (palpite == 82) {
				escreva("Parabéns, você acertou!\n")
			} senao se (palpite < 82) {
				escreva("Errou! Há mais balas do que você disse.\n")
				erroAbaixo++
			} senao {
				escreva("Errou! Há menos balas do que você disse.\n")
				erroAcima++
			}
			quantidadeTentativas++
			escreva("Deseja continuar? sim ou não: ")
			leia(resposta)
		}
		escreva("\nRelatório")
		escreva("\nQuantidade de tentativas: ", quantidadeTentativas)
		se (erroAcima > erroAbaixo) {
			escreva("\nErro mais comum: palpite acima")
		} senao se (erroAbaixo > erroAcima) {
			escreva("\nErro mais comum: palpite abaixo")
		} senao {
			escreva("\nErros acima e abaixo foram iguais")
		}
	}
}
