/*
 * Exercício 52 — Entrega do uniforme
 * A loja que faz o uniforme da escola cobra uma taxa de entrega que
 * depende do prazo: 3 dias úteis (R$ 25), 5 dias (R$ 20), 7 dias
 * (R$ 15) ou 10 dias (R$ 10). Crie uma função para cada prazo, que
 * recebe o valor da compra e retorna o total com a taxa. Repita até o
 * usuário escolher 5 (Sair).
 */
programa
{
	funcao real entregaEmTresDiasUteis(real valorCompra) {
		retorne valorCompra + 25.0
	}

	funcao real entregaEmCincoDiasUteis(real valorCompra) {
		retorne valorCompra + 20.0
	}

	funcao real entregaEmSeteDiasUteis(real valorCompra) {
		retorne valorCompra + 15.0
	}

	funcao real entregaEmDezDiasUteis(real valorCompra) {
		retorne valorCompra + 10.0
	}

	funcao exibeValorTotal(real valorTotal) {
		escreva("\nO valor total a pagar é R$ ", valorTotal)
	}

	funcao inicio()
	{
		real valorCompra, valorTotal
		inteiro prazo

		faca {
			escreva("\n--------------------|UNIFORMES|--------------------")
			escreva("\n1 - Entrega em 3 dias úteis.")
			escreva("\n2 - Entrega em 5 dias úteis.")
			escreva("\n3 - Entrega em 7 dias úteis.")
			escreva("\n4 - Entrega em 10 dias úteis.")
			escreva("\n5 - Sair.")
			escreva("\nDigite o valor da compra: R$ ")
			leia(valorCompra)
			escreva("Digite o prazo de entrega desejado: ")
			leia(prazo)
			escolha (prazo) {
				caso 1:
					valorTotal = entregaEmTresDiasUteis(valorCompra)
					exibeValorTotal(valorTotal)
				pare
				caso 2:
					valorTotal = entregaEmCincoDiasUteis(valorCompra)
					exibeValorTotal(valorTotal)
				pare
				caso 3:
					valorTotal = entregaEmSeteDiasUteis(valorCompra)
					exibeValorTotal(valorTotal)
				pare
				caso 4:
					valorTotal = entregaEmDezDiasUteis(valorCompra)
					exibeValorTotal(valorTotal)
				pare
				caso 5:
					escreva("\nSaindo do sistema.")
				pare
				caso contrario:
					escreva("\nPrazo inválido!")
			}
			escreva("\n--------------------------------------------------")
		} enquanto (prazo != 5)
	}
}
