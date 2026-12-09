/*
 * Exemplo 50 — Tabuada do 3
 * O contador vai de 1 a 10 e, a cada volta, o programa mostra o
 * contador multiplicado por 3.
 */
programa
{
	funcao inicio()
	{
		inteiro contador

		para (contador = 1; contador <= 10; contador++) {
			escreva(contador * 3)
			escreva("\n")
		}
	}
}
