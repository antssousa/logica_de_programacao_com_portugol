/*
 * Exercício 19 — Caderno ou fichário?
 * A Bia compara dois materiais: o caderno de 10 matérias e o fichário.
 * Se o fichário custar 1.5 vezes o preço do caderno ou mais, compensa o
 * caderno; senão, compensa o fichário. Leia os dois preços e decida.
 */
programa
{
	funcao inicio()
	{
		real precoCaderno, precoFichario, proporcao

		escreva("Digite o preço do caderno: ")
		leia(precoCaderno)
		escreva("Digite o preço do fichário: ")
		leia(precoFichario)
		proporcao = precoFichario / precoCaderno
		se (proporcao >= 1.5) {
			escreva("Compensa comprar o caderno")
		} senao {
			escreva("Compensa comprar o fichário")
		}
	}
}
