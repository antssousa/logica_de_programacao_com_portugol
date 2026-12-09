/*
 * Exercício 14 — Velocidade em frente à escola
 * Na rua da escola o limite é 30 km/h. Leia a velocidade de um carro e
 * mostre "ACIMA DO LIMITE" se ela passar de 30.
 */
programa
{
	funcao inicio()
	{
		real velocidade

		escreva("Digite a velocidade do carro: ")
		leia(velocidade)
		se (velocidade > 30.0) {
			escreva("ACIMA DO LIMITE")
		}
	}
}
