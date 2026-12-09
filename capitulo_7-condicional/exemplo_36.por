/*
 * Exemplo 36 — Qual nota é maior?
 * O programa lê duas notas inteiras e diz qual é a maior. Teste com
 * notas iguais e veja que a resposta fica errada.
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
		} senao {
			escreva("A nota 2 é maior")
		}
	}
}
