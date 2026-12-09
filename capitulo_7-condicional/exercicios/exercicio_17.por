/*
 * Exercício 17 — Desconto no suco
 * Na cantina, o suco custa R$ 5,50. Para pedidos de 10 sucos ou mais
 * (por exemplo, para a festa da turma), cada um sai por R$ 4,50. Leia a
 * quantidade e mostre o total a pagar.
 */
programa
{
	funcao inicio()
	{
		real preco, precoTotal
		inteiro quantidade

		preco = 5.50
		escreva("Digite a quantidade de sucos desejada: ")
		leia(quantidade)
		se (quantidade >= 10) {
			preco = 4.50
		}
		precoTotal = preco * quantidade
		escreva("Preço total a pagar: R$ ", precoTotal)
	}
}
