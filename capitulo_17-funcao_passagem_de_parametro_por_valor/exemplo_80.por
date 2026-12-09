/*
 * Exemplo 80 — Parâmetros por valor
 * A função calcularDesconto agora recebe o preço e a porcentagem como
 * parâmetros. Os valores 30.0 e 20.0 são copiados para dentro dela.
 */
programa
{
	funcao real calcularDesconto(real preco, real porcentagem) {
		real desconto
		desconto = preco * (porcentagem / 100)
		retorne desconto
	}

	funcao inicio()
	{
		real descontoCalculado

		descontoCalculado = calcularDesconto(30.0, 20.0)
		escreva("O desconto calculado foi de R$ ", descontoCalculado)
	}
}
