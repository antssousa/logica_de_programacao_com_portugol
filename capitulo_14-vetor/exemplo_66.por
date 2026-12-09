/*
 * Exemplo 66 — Lendo e mostrando um vetor com para
 * O programa lê as 5 disciplinas pelo teclado e depois mostra todas.
 * Repare que a contagem começa no 0, o que deixa a saída estranha.
 */
programa
{
	funcao inicio()
	{
		cadeia disciplina[5]

		// laço para ler as disciplinas e guardar no vetor
		para (inteiro cont = 0; cont <= 4; cont++) {
			escreva("Digite a ", cont, "ª disciplina: ")
			leia(disciplina[cont])
		}
		escreva("\n\n")
		// laço para mostrar as disciplinas guardadas no vetor
		para (inteiro cont = 0; cont <= 4; cont++) {
			escreva("A ", cont, "ª aula é de ", disciplina[cont], ". \n")
		}
	}
}
