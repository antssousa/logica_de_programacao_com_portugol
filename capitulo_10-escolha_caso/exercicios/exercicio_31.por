/*
 * Exercício 31 — Medidas da camiseta da turma
 * Para a encomenda das camisetas, leia o tamanho (P, M ou G) e mostre
 * a largura e o comprimento da peça, em metros.
 */
programa
{
	funcao inicio()
	{
		caracter tamanho

		escreva("Digite o tamanho da camiseta (P, M ou G): ")
		leia(tamanho)
		escolha (tamanho) {
			caso 'P':
				escreva("Camiseta P: 0.46 x 0.66")
			pare
			caso 'M':
				escreva("Camiseta M: 0.50 x 0.70")
			pare
			caso 'G':
				escreva("Camiseta G: 0.54 x 0.74")
			pare
			caso contrario:
				escreva("Tamanho inválido.")
		}
	}
}
