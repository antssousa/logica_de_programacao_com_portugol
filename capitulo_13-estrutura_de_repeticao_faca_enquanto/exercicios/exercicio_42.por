/*
 * Exercício 42 — Data da apresentação
 * Os grupos podem apresentar o trabalho de Ciências nos dias 2, 5 ou 10
 * do mês. Peça o dia até que seja um desses três e confirme o agendamento.
 */
programa
{
	funcao inicio()
	{
		inteiro dia

		faca {
			escreva("Dias disponíveis para a apresentação: 2, 5 ou 10.")
			escreva("\nDigite o dia desejado: ")
			leia(dia)
		} enquanto (dia != 2 e dia != 5 e dia != 10)
		escreva("Apresentação agendada para o dia ", dia, ".")
	}
}
