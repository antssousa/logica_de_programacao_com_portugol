/*
 * Exemplo 75 — Chamando a função
 * O mesmo programa do Exemplo 74, agora com a chamada
 * calcularDesconto() dentro de inicio(). Observe a ordem das mensagens.
 */
programa
{
	funcao calcularDesconto() {
		escreva("Dentro da função calcularDesconto\n")
		real preco = 30.0, porcentagem = 20.0, desconto
		desconto = preco * (porcentagem / 100)
		escreva("O desconto é de R$ ", desconto)
	}

	funcao inicio()
	{
		escreva("Início do programa principal")
		escreva("\n")
		calcularDesconto()
		escreva("\n")
		escreva("Final do programa principal")
	}
}
