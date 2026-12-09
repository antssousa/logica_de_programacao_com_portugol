/*
 * Exemplo 42 — O menu com se separados (um erro comum)
 * O Caio reescreveu o Exemplo 41 com vários se independentes. Teste a
 * opção 1: além da resposta certa, aparece "Opção inválida", porque o
 * senao pertence só ao último se.
 */
programa
{
	funcao inicio()
	{
		inteiro opcao

		escreva("Secretaria Escolar - opções: \n")
		escreva("1 - pedir declaração de matrícula \n")
		escreva("2 - pedir histórico escolar \n")
		escreva("3 - atualizar dados do responsável \n")
		escreva("4 - emitir 2ª via da carteirinha \n")
		escreva("5 - falar com a coordenação \n")
		leia(opcao)
		se (opcao == 1) {
			escreva("Você escolheu a opção 1 - Declaração de matrícula")
			escreva("\n A declaração fica pronta em 2 dias úteis.")
			escreva("\n Informe seu nome completo, turma e número de matrícula.")
		}
		se (opcao == 2) {
			escreva("Você escolheu a opção 2 - Histórico escolar")
			escreva("\n Informe seu número de matrícula e os anos desejados.")
		}
		se (opcao == 3) {
			escreva("Você escolheu a opção 3 - Atualizar dados do responsável")
			escreva("\n Informe seu número de matrícula e o dado a ser atualizado.")
		}
		se (opcao == 4) {
			escreva("Você escolheu a opção 4 - 2ª via da carteirinha")
			escreva("\n Informe seu número de matrícula e traga uma foto 3x4.")
		}
		se (opcao == 5) {
			escreva("Você escolheu a opção 5 - Falar com a coordenação")
			escreva("\n A coordenação atende no intervalo. Aguarde ser chamado.")
		} senao {
			escreva("\nOpção inválida")
		}
		escreva("\nObrigado pelo contato.")
	}
}
