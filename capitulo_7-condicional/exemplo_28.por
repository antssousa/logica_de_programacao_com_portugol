/*
 * Exemplo 28 — Condição falsa no limite
 * Na gincana, a parede de escalada exige altura MAIOR que 1.50 m. Com
 * altura de exatamente 1.50 a condição é falsa, então a mensagem não
 * aparece, mas o programa continua depois do se.
 */
programa
{
	funcao inicio()
	{
		real altura = 1.50

		se (altura > 1.50) {
			escreva("Pode subir na parede de escalada")
		}
		escreva("\nContinuação do programa")
	}
}
