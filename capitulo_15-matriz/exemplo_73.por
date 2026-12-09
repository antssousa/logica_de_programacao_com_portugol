/*
 * Exemplo 73 — A biblioteca Matematica
 * Na aula de Geometria, a turma usou o valor de pi. A função
 * mat.arredondar(valor, casas) arredonda um número real para a
 * quantidade de casas decimais pedida.
 */
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real pi, numeroArredondado

		pi = 3.14159265358979323846
		escreva("Pi com 2 casas: ", mat.arredondar(pi, 2))
		escreva("\n")
		numeroArredondado = mat.arredondar(pi, 4)
		escreva("Pi com 4 casas: ", numeroArredondado)
	}
}
