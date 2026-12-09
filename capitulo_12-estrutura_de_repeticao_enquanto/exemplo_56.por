/*
 * Exemplo 56 — enquanto sem saber quantas vezes
 * Nem sempre sabemos quantos alunos vão doar. Aqui o laço continua
 * enquanto o usuário responder "sim", e a média usa a quantidade de
 * doações contadas.
 */
programa
{
	funcao inicio()
	{
		inteiro totalLivros = 0, livros, qtdDoacoes = 0
		cadeia continuar = "sim"

		enquanto (continuar == "sim") {
			escreva("Quantos livros o aluno trouxe? ")
			leia(livros)
			totalLivros = totalLivros + livros
			qtdDoacoes++
			escreva("Digite sim para registrar outra doação ou não para encerrar: ")
			leia(continuar)
		}
		escreva("\nMédia de livros por doação: ", totalLivros / qtdDoacoes)
	}
}
