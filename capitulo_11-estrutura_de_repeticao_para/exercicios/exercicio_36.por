/*
 * Exercício 36 — Quantas balas tem o pote?
 * Na festa da turma, o pote tem 82 balas. O jogador tem 5 tentativas;
 * a cada palpite o programa diz se há mais ou menos balas. Quando ele
 * acerta, o jogo termina.
 */
programa
{
	funcao inicio()
	{
		inteiro palpite, chances

		para (chances = 5; chances >= 1; chances--) {
			escreva("Quantas balas tem o pote? (", chances, " tentativa(s) restante(s)): ")
			leia(palpite)
			se (palpite == 82) {
				escreva("Parabéns, você acertou!\n")
				chances = 0
			} senao se (palpite < 82) {
				escreva("Errou! Há mais balas do que você disse.\n")
			} senao {
				escreva("Errou! Há menos balas do que você disse.\n")
			}
		}
	}
}
