/*
 * Exercício 7 — Camiseta da turma
 * A Turma 1A mandou fazer camisetas para a gincana. Guarde o modelo, o
 * tamanho e o preço de uma camiseta e mostre essas informações na tela.
 */
programa
{
	funcao inicio()
	{
		cadeia modeloCamiseta
		caracter tamanhoCamiseta
		real precoCamiseta

		modeloCamiseta = "Camiseta da gincana - Turma 1A"
		tamanhoCamiseta = 'M'
		precoCamiseta = 35.90

		escreva("Informações sobre a camiseta\n")
		escreva("Modelo: ", modeloCamiseta, "\n")
		escreva("Tamanho: ", tamanhoCamiseta, "\n")
		escreva("Preço: R$ ", precoCamiseta, "\n")
	}
}
