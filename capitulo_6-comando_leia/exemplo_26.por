/*
 * Exemplo 26 — Compra na cantina
 * O Caio quer saber quanto vai gastar com pães de queijo. O programa lê
 * o preço de um pão de queijo e a quantidade e mostra o total.
 */
programa
{
	funcao inicio()
	{
		real precoPaoDeQueijo
		inteiro quantidade

		escreva("Digite o preço de um pão de queijo: ")
		leia(precoPaoDeQueijo)
		escreva("Digite quantos pães de queijo deseja comprar: ")
		leia(quantidade)
		escreva("Você comprou ", quantidade, " pão(ães) de queijo e o total a pagar é R$ ", precoPaoDeQueijo * quantidade)
	}
}
