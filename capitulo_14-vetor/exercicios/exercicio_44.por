/*
 * Exercício 44 — Cartão fidelidade da cantina
 * A cada 10 lanches registrados no cartão, o próximo é grátis. Guarde
 * em um vetor o valor dos 10 lanches e, no fim, mostre o total gasto e
 * a mensagem do prêmio.
 */
programa
{
	funcao inicio()
	{
		real cartaoFidelidade[10], total
		inteiro contador

		total = 0.0
		para (contador = 0; contador < 10; contador++) {
			escreva("Valor do ", contador + 1, "º lanche: R$ ")
			leia(cartaoFidelidade[contador])
			total = total + cartaoFidelidade[contador]
		}
		escreva("\nTotal gasto nos 10 lanches: R$ ", total)
		escreva("\nParabéns! O seu próximo lanche é grátis.")
	}
}
