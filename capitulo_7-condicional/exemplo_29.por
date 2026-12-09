/*
 * Exemplo 29 — Outra condição falsa
 * Mesma regra com outro aluno: com 1.40 m ele não atinge o mínimo, e só
 * a linha depois do se é exibida.
 */
programa
{
	funcao inicio()
	{
		real altura = 1.40

		se (altura > 1.50) {
			escreva("Pode subir na parede de escalada")
		}
		escreva("\nContinuação do programa")
	}
}
