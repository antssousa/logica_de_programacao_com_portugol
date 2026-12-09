/*
 * Exemplo 82 — A cópia não altera o original
 * Na cantina, quem compra mais de 10 pães de queijo ganha 10% de
 * desconto no preço de cada um. A função muda o parâmetro precoUnitario,
 * mas como ele é passado por valor, a variável de inicio() continua com
 * o preço original.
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
		escreva("Preço unitário sem desconto: R$ ", precoUnitario)
		escreva("\n")
		escreva("Valor total a pagar: R$ ", valorPagar)
	}
}
