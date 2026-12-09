/*
 * Exemplo 74 — Uma função que ninguém chama
 * A Bia criou a função calcularDesconto para a cantina, mas esqueceu de
 * chamá-la em inicio(). Execute: a mensagem da função não aparece,
 * porque uma função só roda quando é chamada.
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
		escreva("Final do programa principal")
	}
}
