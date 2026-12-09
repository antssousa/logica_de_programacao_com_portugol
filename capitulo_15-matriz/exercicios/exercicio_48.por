/*
 * Exercício 48 — Armários do corredor
 * O corredor do 1º ano tem 18 armários, organizados em 9 linhas e 2
 * colunas. Faça um menu que: 1) mostra os armários e quem está em cada
 * um; 2) atribui um armário a um aluno pelo código de matrícula (7
 * caracteres); 3) libera o armário de um código; 4) sai.
 */
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia armarios[9][2], codigo
		inteiro opcao, linhaDesejada, colunaDesejada, numeroCaracteres
		logico armarioLiberado

		faca {
			escreva("\n--------------------|MENU|--------------------")
			escreva("\n1 - Mostrar armários.")
			escreva("\n2 - Atribuir armário a um aluno.")
			escreva("\n3 - Liberar armário.")
			escreva("\n4 - Sair.")
			escreva("\nDigite a opção desejada: ")
			leia(opcao)
			escolha (opcao) {
				caso 1:
					escreva("--------------------|ARMÁRIOS|-------------------")
					para (inteiro linha = 0; linha < 9; linha++) {
						escreva("\n")
						para (inteiro coluna = 0; coluna < 2; coluna++) {
							escreva("Armário (", linha, coluna, ") = ", armarios[linha][coluna], "		")
						}
					}
					escreva("\n------------------------------------------------")
				pare
				caso 2:
					escreva("--------------------|ATRIBUIR|--------------------")
					escreva("\nDigite a linha do armário: ")
					leia(linhaDesejada)
					enquanto (linhaDesejada > 8 ou linhaDesejada < 0) {
						escreva("\nAs linhas vão de 0 a 8!")
						escreva("\nDigite a linha do armário: ")
						leia(linhaDesejada)
					}
					escreva("Digite a coluna do armário: ")
					leia(colunaDesejada)
					enquanto (colunaDesejada < 0 ou colunaDesejada > 1) {
						escreva("\nAs colunas vão de 0 a 1!")
						escreva("\nDigite a coluna do armário: ")
						leia(colunaDesejada)
					}
					escreva("Digite o código de matrícula do aluno: ")
					leia(codigo)
					numeroCaracteres = tx.numero_caracteres(codigo)
					enquanto (numeroCaracteres != 7) {
						escreva("\nO código de matrícula tem 7 caracteres!")
						escreva("\nDigite o código de matrícula do aluno: ")
						leia(codigo)
						numeroCaracteres = tx.numero_caracteres(codigo)
					}
					codigo = tx.caixa_alta(codigo)
					armarios[linhaDesejada][colunaDesejada] = codigo
					escreva("\nArmário atribuído com sucesso!")
					escreva("\n---------------------------------------------------")
				pare
				caso 3:
					escreva("--------------------|LIBERAR|---------------------")
					escreva("\nDigite o código de matrícula do aluno: ")
					leia(codigo)
					codigo = tx.caixa_alta(codigo)
					armarioLiberado = falso
					para (inteiro linha = 0; linha < 9; linha++) {
						para (inteiro coluna = 0; coluna < 2; coluna++) {
							se (armarios[linha][coluna] == codigo) {
								armarios[linha][coluna] = ""
								armarioLiberado = verdadeiro
							}
						}
					}
					se (armarioLiberado) {
						escreva("\nArmário liberado com sucesso!")
					} senao {
						escreva("\nCódigo não encontrado.")
					}
					escreva("\n---------------------------------------------------")
				pare
			}
		} enquanto (opcao != 4)
		escreva("\nAté logo!")
	}
}
