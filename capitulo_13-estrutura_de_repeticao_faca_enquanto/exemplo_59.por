/*
 * Exemplo 59 — Menu que se repete
 * O menu do Sistema de Notas da Turma 1A aparece de novo até o usuário
 * escolher a opção 5 (Sair). Cada opção ainda será programada.
 */
programa
{
	funcao inicio()
	{
		inteiro opcao

		faca {
			escreva("****** SISTEMA DE NOTAS - TURMA 1A ******\n\n")
			escreva("1 - Cadastrar aluno\n")
			escreva("2 - Listar alunos\n")
			escreva("3 - Lançar nota\n")
			escreva("4 - Excluir aluno\n")
			escreva("5 - Sair\n")
			escreva("Digite a opção desejada: ")
			leia(opcao)
			// aqui entrará uma condicional para cada item do menu
		} enquanto (opcao != 5)
	}
}
