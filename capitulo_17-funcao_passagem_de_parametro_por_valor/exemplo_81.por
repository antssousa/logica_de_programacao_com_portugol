/*
 * Exemplo 81 — Parâmetros vindos do teclado
 * A mesma função do Exemplo 80, mas o preço e a porcentagem são
 * digitados pelo usuário e passados para a função.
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
		real descontoCalculado, preco, porcentagem

		escreva("Digite o preço do produto: ")
		leia(preco)
		escreva("Digite a porcentagem de desconto: ")
		leia(porcentagem)
		descontoCalculado = calcularDesconto(preco, porcentagem)
		escreva("O desconto calculado foi de R$ ", descontoCalculado)
	}
}
