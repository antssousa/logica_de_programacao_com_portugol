/*
 * Exercício 53 — Bolsa de monitoria
 * O monitor de Lógica recebe uma bolsa base e um bônus que depende do
 * mês: 30% de janeiro a maio, 40% de junho a novembro e 60% em
 * dezembro (fechamento das notas). Crie uma função que recebe a bolsa e
 * a porcentagem e retorna o bônus. Repita a simulação até o mês 0.
 */
programa
{
	funcao real calculaBonus(real bolsa, real porcentagem) {
		retorne bolsa * (porcentagem / 100)
	}

	funcao inicio()
	{
		real bolsa, bonus
		inteiro mes

		bonus = 0.0
		faca {
			escreva("\n--------------------|SIMULADOR DA BOLSA|--------------------")
			escreva("\nMeses: 1 a 12 (0 para sair)")
			escreva("\nDigite o valor base da bolsa: ")
			leia(bolsa)
			escreva("Digite o mês da simulação: ")
			leia(mes)
			se (mes >= 1 e mes <= 5) {
				bonus = calculaBonus(bolsa, 30.0)
			} senao se (mes >= 6 e mes <= 11) {
				bonus = calculaBonus(bolsa, 40.0)
			} senao se (mes == 12) {
				bonus = calculaBonus(bolsa, 60.0)
			} senao se (mes != 0) {
				escreva("\nMês inválido!")
			}
			se (mes >= 1 e mes <= 12) {
				escreva("\nO bônus é de R$ ", bonus)
				escreva("\nA bolsa com o bônus fica em R$ ", bonus + bolsa)
			}
			escreva("\n-----------------------------------------------------------")
		} enquanto (mes != 0)
	}
}
