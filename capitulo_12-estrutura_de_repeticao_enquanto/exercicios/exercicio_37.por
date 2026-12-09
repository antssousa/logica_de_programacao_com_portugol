/*
 * Exercício 37 — Pontos da gincana
 * A Turma 1A participou de 5 provas da gincana. Usando enquanto, leia
 * os pontos de cada prova e mostre o total.
 */
programa
{
	funcao inicio()
	{
		inteiro contador, pontos, soma

		contador = 0
		soma = 0
		enquanto (contador < 5) {
			escreva("Pontos da prova ", contador + 1, ": ")
			leia(pontos)
			soma = soma + pontos
			contador++
		}
		escreva("Total de pontos da turma: ", soma)
	}
}
