/*
 * Exercício 47 — Lugares no ônibus da excursão
 * O micro-ônibus da excursão tem 21 fileiras com 2 poltronas cada.
 * Mostre o mapa de poltronas livres, leia a fileira (1 a 21) e a
 * poltrona (1 ou 2), reserve-a se estiver livre e repita enquanto o
 * usuário digitar s. No fim, mostre o mapa final ("-" = ocupada).
 */
programa
{
	funcao inicio()
	{
		inteiro assentos[21][2], fileira, poltrona
		caracter continuar = 's'

		// todas as poltronas começam livres
		para (inteiro linha = 0; linha < 21; linha++) {
			para (inteiro coluna = 0; coluna < 2; coluna++) {
				assentos[linha][coluna] = 0
			}
		}
		enquanto (continuar == 's') {
			escreva("Poltronas livres: ")
			// mostra o mapa
			para (inteiro linha = 0; linha < 21; linha++) {
				escreva("\n")
				se (linha < 9) {
					escreva("Fileira 0", linha + 1, " -> Poltronas: ")
				} senao {
					escreva("Fileira ", linha + 1, " -> Poltronas: ")
				}
				para (inteiro coluna = 0; coluna < 2; coluna++) {
					se (assentos[linha][coluna] == 0) {
						escreva(coluna + 1, "    ")
					} senao {
						escreva("-", "    ")
					}
				}
			}
			faca {
				escreva("\nDigite a fileira desejada: ")
				leia(fileira)
			} enquanto (fileira < 1 ou fileira > 21)
			faca {
				escreva("\nDigite a poltrona desejada da fileira ", fileira, ": ")
				leia(poltrona)
			} enquanto (poltrona != 1 e poltrona != 2)
			// fileira e poltrona começam em 1; os índices da matriz começam em 0
			se (assentos[fileira - 1][poltrona - 1] == 0) {
				escreva("Poltrona reservada com sucesso")
				assentos[fileira - 1][poltrona - 1] = 1
			} senao {
				escreva("Essa poltrona já está ocupada, escolha outra.")
			}
			escreva("\nDigite s para reservar outra ou n para sair: ")
			leia(continuar)
		}
		// mapa final
		escreva("\nMapa final do ônibus")
		para (inteiro linha = 0; linha < 21; linha++) {
			escreva("\n")
			se (linha < 9) {
				escreva("Fileira 0", linha + 1, " -> Poltronas: ")
			} senao {
				escreva("Fileira ", linha + 1, " -> Poltronas: ")
			}
			para (inteiro coluna = 0; coluna < 2; coluna++) {
				se (assentos[linha][coluna] == 0) {
					escreva(coluna + 1, "    ")
				} senao {
					escreva("-", "    ")
				}
			}
		}
	}
}
