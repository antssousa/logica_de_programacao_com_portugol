/*
 * Exercício 39 — Corrida de carrinhos da feira de ciências
 * Cada equipe fez um carrinho movido a balão. Leia o nome da equipe e a
 * velocidade medida (km/h), quantas vezes o usuário quiser. No fim,
 * mostre a equipe mais rápida, a mais lenta e a média das velocidades.
 */
programa
{
	funcao inicio()
	{
		cadeia equipe, equipeMaisRapida, equipeMaisLenta, resposta
		real velocidade, maiorVelocidade, menorVelocidade, mediaVelocidades, somaVelocidades
		inteiro numeroCorridas

		resposta = "sim"
		numeroCorridas = 0
		somaVelocidades = 0.0
		menorVelocidade = 0.0
		maiorVelocidade = 0.0
		equipeMaisLenta = ""
		equipeMaisRapida = ""
		enquanto (resposta == "sim") {
			escreva("Digite o nome da equipe: ")
			leia(equipe)
			escreva("Digite a velocidade do carrinho da equipe ", equipe, ": ")
			leia(velocidade)
			numeroCorridas++
			somaVelocidades = somaVelocidades + velocidade
			se (numeroCorridas == 1) {
				maiorVelocidade = velocidade
				equipeMaisRapida = equipe
				menorVelocidade = velocidade
				equipeMaisLenta = equipe
			}
			se (velocidade > maiorVelocidade) {
				maiorVelocidade = velocidade
				equipeMaisRapida = equipe
			}
			se (velocidade < menorVelocidade) {
				menorVelocidade = velocidade
				equipeMaisLenta = equipe
			}
			escreva("Deseja registrar outra equipe? sim ou não: ")
			leia(resposta)
		}
		mediaVelocidades = somaVelocidades / numeroCorridas
		escreva("\nEquipe mais rápida: ", equipeMaisRapida)
		escreva("\nEquipe mais lenta: ", equipeMaisLenta)
		escreva("\nMédia das velocidades: ", mediaVelocidades, " km/h")
	}
}
