/*
 * Exercício 51 — Calculadora com parâmetros e retorno
 * Refaça a calculadora: cada função recebe os dois valores como
 * parâmetros e retorna o resultado. A opção 1 lê os valores e mostra as
 * quatro operações; a opção 2 encerra.
 */
programa
{
	funcao real somar(real valor1, real valor2) {
		retorne valor1 + valor2
	}

	funcao real subtrair(real valor1, real valor2) {
		retorne valor1 - valor2
	}

	funcao real multiplicar(real valor1, real valor2) {
		retorne valor1 * valor2
	}

	funcao real dividir(real valor1, real valor2) {
		retorne valor1 / valor2
	}

	funcao inicio()
	{
		real valor1, valor2
		inteiro opcao

		faca {
			escreva("\n--------------------|CALCULADORA|--------------------")
			escreva("\n1 - Fazer as quatro operações.")
			escreva("\n2 - Sair.")
			escreva("\nDigite a opção desejada: ")
			leia(opcao)
			se (opcao == 1) {
				escreva("\nDigite o primeiro valor: ")
				leia(valor1)
				escreva("Digite o segundo valor: ")
				leia(valor2)
				escreva("\n", valor1, " + ", valor2, " = ", somar(valor1, valor2))
				escreva("\n", valor1, " - ", valor2, " = ", subtrair(valor1, valor2))
				escreva("\n", valor1, " x ", valor2, " = ", multiplicar(valor1, valor2))
				escreva("\n", valor1, " / ", valor2, " = ", dividir(valor1, valor2))
			}
		} enquanto (opcao != 2)
	}
}
