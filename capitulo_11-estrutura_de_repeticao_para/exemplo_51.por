/*
 * Exemplo 51 — Tabuada do 3 formatada
 * O mesmo laço do Exemplo 50, agora mostrando a conta completa em cada
 * linha, como nas tabuadas do caderno.
 */
programa
{
	funcao inicio()
	{
		inteiro contador

		para (contador = 1; contador <= 10; contador++) {
			escreva(" 3 x ", contador, " = ", contador * 3)
			escreva("\n")
		}
	}
}
