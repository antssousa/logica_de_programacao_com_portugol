/*
 * Exemplo 52 — Contando para trás
 * A tabuada do 3 em ordem decrescente: o contador começa em 10 e
 * diminui de 1 em 1 com contador--.
 */
programa
{
	funcao inicio()
	{
		inteiro contador

		para (contador = 10; contador >= 1; contador--) {
			escreva(" 3 x ", contador, " = ", contador * 3)
			escreva("\n")
		}
	}
}
