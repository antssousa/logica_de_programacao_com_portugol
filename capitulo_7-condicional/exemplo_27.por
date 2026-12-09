/*
 * Exemplo 27 — A primeira decisão
 * O Caio juntou R$ 350,00 da mesada para comprar um fone de ouvido. O
 * programa lê o preço anunciado e só mostra a mensagem se o dinheiro
 * for suficiente.
 */
programa
{
	funcao inicio()
	{
		real precoFone

		escreva("Digite o preço anunciado do fone de ouvido: ")
		leia(precoFone)
		se (precoFone <= 350.00) {
			escreva("Oba! Tenho dinheiro para comprar o fone.")
		}
	}
}
