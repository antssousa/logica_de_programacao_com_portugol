/*
 * Exemplo 83 — Relembrando a passagem por valor
 * O mesmo programa do Exemplo 82. Execute com mais de 10 pães de
 * queijo e repare que o preço unitário mostrado em inicio() não mudou.
 */
programa
{
	funcao real calcularTotal(inteiro quantidade, real precoUnitario) {
		real total
		se (quantidade > 10) {
			precoUnitario = precoUnitario * 0.9
			escreva("Desconto de 10% pela quantidade. Preço unitário: R$ ", precoUnitario)
		}
		total = precoUnitario * quantidade
		retorne total
	}

	funcao inicio()
	{
		inteiro quantidade
		real precoUnitario, valorPagar

		escreva("Digite a quantidade de pães de queijo: ")
		leia(quantidade)
		escreva("Digite o preço de um pão de queijo: ")
		leia(precoUnitario)
		valorPagar = calcularTotal(quantidade, precoUnitario)
		escreva("\n")
		escreva("Preço unitário em inicio(): R$ ", precoUnitario)
		escreva("\n")
		escreva("Valor total a pagar: R$ ", valorPagar)
	}
}
