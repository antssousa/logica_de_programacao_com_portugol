/*
 * Exemplo 67 — Corrigindo a numeração
 * Igual ao Exemplo 66, mas mostrando cont + 1 para que a contagem na
 * tela comece em 1ª, sem mudar os índices do vetor.
 */
programa
{
	funcao inicio()
	{
		cadeia disciplina[5]

		// laço para ler as disciplinas e guardar no vetor
		para (inteiro cont = 0; cont <= 4; cont++) {
			escreva("Digite a ", cont + 1, "ª disciplina: ")
			leia(disciplina[cont])
		}
		escreva("\n\n")
		// laço para mostrar as disciplinas guardadas no vetor
		para (inteiro cont = 0; cont <= 4; cont++) {
			escreva("A ", cont + 1, "ª aula é de ", disciplina[cont], ". \n")
		}
	}
}
