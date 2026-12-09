/*
 * Exemplo 39 — Ingresso da festa junina (se aninhados)
 * Na festa junina da escola: menores de 6 anos não pagam; de 6 a 17
 * pagam meia; de 18 a 59 pagam inteira; a partir de 60 pagam meia.
 * Esta versão usa vários se, um dentro do outro.
 */
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("Digite a idade: ")
		leia(idade)
		se (idade < 6) {
			escreva("Entrada gratuita")
		} senao {
			se (idade < 18) {
				escreva("Meia-entrada")
			} senao {
				se (idade < 60) {
					escreva("Entrada inteira")
				} senao {
					escreva("Meia-entrada")
				}
			}
		}
	}
}
