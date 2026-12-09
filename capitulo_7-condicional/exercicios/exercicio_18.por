/*
 * Exercício 18 — Fila da merenda
 * Alunos com necessidade de atendimento prioritário usam o balcão 1. O
 * programa pergunta se o aluno precisa de prioridade e indica o balcão.
 */
programa
{
	funcao inicio()
	{
		cadeia resposta

		escreva("Você precisa de atendimento prioritário?\nDigite sim se precisar ou qualquer outra palavra se não precisar: ")
		leia(resposta)
		se (resposta == "sim") {
			escreva("Vá para o balcão 1.")
		} senao {
			escreva("Vá para o balcão 2 ou 3.")
		}
	}
}
