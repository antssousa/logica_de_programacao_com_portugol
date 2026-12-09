/*
 * Exemplo 38 — se, senao se, senao
 * O problema das duas notas (Exemplos 36 e 37) com uma condicional
 * múltipla: três possibilidades, uma única estrutura.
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
		se (nota1 > nota2) {
			escreva("A nota 1 é maior")
		} senao se (nota1 < nota2) {
			escreva("A nota 2 é maior")
		} senao {
			escreva("As notas são iguais")
		}
	}
}
