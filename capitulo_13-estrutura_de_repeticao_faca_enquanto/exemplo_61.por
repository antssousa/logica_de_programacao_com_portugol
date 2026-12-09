/*
 * Exemplo 61 — Validando a nota
 * No Sistema de Notas, nenhuma nota pode ser negativa nem maior que 10.
 * Enquanto a nota digitada estiver fora desse intervalo, o programa
 * pede de novo.
 */
programa
{
	funcao inicio()
	{
		real nota

		escreva("***** Sistema de Notas - Turma 1A *****\n")
		faca {
			escreva("Atenção! A nota deve estar entre 0 e 10. \n")
			escreva("Digite a nota do aluno: ")
			leia(nota)
		} enquanto (nota < 0.0 ou nota > 10.0)
	}
}
