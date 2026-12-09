/*
 * Exemplo 85 — Quiz da feira de matemática
 * Um jogo de perguntas com duas fases. Moedas, pontos e chances são
 * passados por referência, então cada fase altera os valores que
 * continuam valendo na fase seguinte e no placar.
 */
programa
{
	funcao fase(inteiro faseAtual, inteiro &moedas, inteiro &pontos, inteiro &chances) {
		inteiro resposta

		se (faseAtual == 1) {
			escreva("\nPergunta 1: quanto é 325 + 122? ")
			leia(resposta)
			se (resposta == 447) {
				moedas = moedas + 5
				pontos = pontos + 500
			} senao {
				chances--
				pontos = pontos - 5
				faca {
					escreva("\nNova pergunta 1: quanto é 821 + 55? ")
					leia(resposta)
					se (resposta != 876) {
						pontos = pontos - 10
						chances--
					} senao {
						pontos = pontos + 100
						moedas = moedas + 2
					}
				} enquanto (resposta != 876 e chances > 0)
			}
		} senao {
			escreva("\nPergunta 2: quanto é 20 x 6? ")
			leia(resposta)
			se (resposta == 120) {
				moedas = moedas * 5
				pontos = pontos * 50
			} senao {
				chances--
				pontos = pontos - 50
				faca {
					escreva("\nNova pergunta 2: quanto é 4 x 3? ")
					leia(resposta)
					se (resposta != 12) {
						pontos = pontos - 100
						chances--
					} senao {
						pontos = pontos * 10
						moedas = moedas * 2
					}
				} enquanto (resposta != 12 e chances > 0)
			}
		}
		exibirPlacar(moedas, pontos, chances)
	}

	funcao exibirPlacar(inteiro &moedas, inteiro &pontos, inteiro &chances) {
		escreva("\n###### PLACAR ######\n")
		escreva("Você ainda tem ", chances, " chance(s).")
		escreva("\n")
		escreva("Moedas: ", moedas, " - Pontos: ", pontos)
		escreva("\n####################\n")
	}

	funcao inicio()
	{
		inteiro moedas = 0, pontos = 0, chances = 3

		escreva("Bem-vindo ao quiz da feira de matemática.\n")
		exibirPlacar(moedas, pontos, chances)
		fase(1, moedas, pontos, chances)
		se (chances > 0) {
			fase(2, moedas, pontos, chances)
		}
		escreva("Fim do jogo")
	}
}
