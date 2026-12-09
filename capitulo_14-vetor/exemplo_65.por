/*
 * Exemplo 65 — Preenchendo e consultando posições
 * O programa guarda as 5 disciplinas da segunda-feira, uma em cada
 * posição, e mostra a que está no índice 2 (a terceira aula).
 */
programa
{
	funcao inicio()
	{
		cadeia disciplina[5]

		disciplina[0] = "Matemática"
		disciplina[1] = "Português"
		disciplina[2] = "Lógica de Programação"
		disciplina[3] = "História"
		disciplina[4] = "Educação Física"
		escreva("A disciplina guardada no índice 2 é ", disciplina[2])
	}
}
