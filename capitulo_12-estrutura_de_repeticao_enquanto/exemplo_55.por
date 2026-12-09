/*
 * Exemplo 55 — enquanto com contador
 * Na campanha de doação de livros, 30 alunos trouxeram livros. O
 * programa lê quantos livros cada um trouxe e mostra a média por aluno.
 */
programa
{
	funcao inicio()
	{
		inteiro totalLivros = 0, livros, contador

		contador = 1
		enquanto (contador <= 30) {
			escreva("Quantos livros o aluno ", contador, " trouxe? ")
			leia(livros)
			totalLivros = totalLivros + livros
			contador++
		}
		escreva("\nMédia de livros por aluno: ", totalLivros / 30, " livro(s).")
	}
}
