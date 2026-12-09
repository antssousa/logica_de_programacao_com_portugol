/*
 * Exercício 32 — Latinhas recicladas
 * Cinco grupos da turma recolheram latinhas para a campanha de
 * reciclagem. Leia quantas latinhas cada grupo trouxe e mostre o total.
 */
programa
{
	funcao inicio()
	{
		inteiro latinhas, grupo, soma

		soma = 0
		para (grupo = 1; grupo <= 5; grupo++) {
			escreva("Latinhas do grupo ", grupo, ": ")
			leia(latinhas)
			soma = soma + latinhas
		}
		escreva("Total de latinhas recolhidas: ", soma)
	}
}
