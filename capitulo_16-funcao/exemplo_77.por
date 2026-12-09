/*
 * Exemplo 77 — Função com retorno
 * Compare com o Exemplo 75: agora calcularDesconto não mostra o
 * resultado; ela o devolve com retorne, e quem chamou decide o que fazer
 * com o valor.
 */
programa
{
	funcao real calcularDesconto() {
		escreva("Dentro da função calcularDesconto\n")
		real preco = 30.0, porcentagem = 20.0, desconto
		desconto = preco * (porcentagem / 100)
		retorne desconto
	}

	funcao inicio()
	{
		real descontoCalculado

		descontoCalculado = calcularDesconto()
		escreva("O desconto calculado foi de R$ ", descontoCalculado)
	}
}
