/*
 * Exemplo 41 — Menu da secretaria
 * O terminal de autoatendimento da secretaria mostra um menu com cinco
 * serviços. Cada opção é tratada por um senao se.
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
		} senao se (opcao == 2) {
			escreva("Você escolheu a opção 2 - Histórico escolar")
			escreva("\n Informe seu número de matrícula e os anos desejados.")
		} senao se (opcao == 3) {
			escreva("Você escolheu a opção 3 - Atualizar dados do responsável")
			escreva("\n Informe seu número de matrícula e o dado a ser atualizado.")
		} senao se (opcao == 4) {
			escreva("Você escolheu a opção 4 - 2ª via da carteirinha")
			escreva("\n Informe seu número de matrícula e traga uma foto 3x4.")
		} senao se (opcao == 5) {
			escreva("Você escolheu a opção 5 - Falar com a coordenação")
			escreva("\n A coordenação atende no intervalo. Aguarde ser chamado.")
		} senao {
			escreva("Opção inválida")
		}
		escreva("\nObrigado pelo contato.")
	}
}
