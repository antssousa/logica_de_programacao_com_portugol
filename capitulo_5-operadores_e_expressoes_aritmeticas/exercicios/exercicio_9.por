/*
 * Exercício 9 — Média de duas provas
 * A Bia tirou 7.3 na primeira prova e 6.8 na segunda. Calcule a média
 * das duas notas e mostre a conta completa.
 */
programa
{
	funcao inicio()
	{
		real primeiraProva, segundaProva, media

		primeiraProva = 7.3
		segundaProva = 6.8
		media = (primeiraProva + segundaProva) / 2

		escreva("(", primeiraProva, " + ", segundaProva, ") / 2 = ", media)
	}
}
