/*
 * Exemplo 37 — se dentro de se
 * Corrigindo o Exemplo 36: primeiro verificamos se as notas são
 * diferentes e só então qual delas é a maior.
 */
programa
{
	funcao inicio()
	{
		inteiro nota1, nota2

		escreva("Digite a nota 1: ")
		leia(nota1)
		escreva("Digite a nota 2: ")
		leia(nota2)
		se (nota1 != nota2) {
			se (nota1 > nota2) {
				escreva("A nota 1 é maior")
			} senao {
				escreva("A nota 2 é maior")
			}
		} senao {
			escreva("As notas são iguais")
		}
	}
}
