/*
 * Exercício 26 — Monitor do laboratório
 * Para ser monitor do laboratório de informática, o aluno precisa:
 * ter 15 anos ou mais; ter feito 2 ou mais semestres do curso de
 * informática OU 1 ano ou mais no clube de robótica; e não ter recebido
 * advertência nos últimos 12 meses. Leia os dados e diga se ele pode.
 */
programa
{
	funcao inicio()
	{
		inteiro idade, semestresInformatica, anosRobotica
		caracter advertenciaUltimos12Meses

		escreva("Digite a sua idade: ")
		leia(idade)
		escreva("Quantos semestres do curso de informática você fez? ")
		leia(semestresInformatica)
		escreva("Há quantos anos você está no clube de robótica? ")
		leia(anosRobotica)
		escreva("Recebeu advertência nos últimos 12 meses? s ou n: ")
		leia(advertenciaUltimos12Meses)
		se (idade >= 15) {
			se (semestresInformatica >= 2 ou anosRobotica >= 1) {
				se (advertenciaUltimos12Meses == 'n') {
					escreva("Pode ser monitor do laboratório.")
				} senao {
					escreva("Não pode ser monitor do laboratório.")
				}
			} senao {
				escreva("Não pode ser monitor do laboratório.")
			}
		} senao {
			escreva("Não pode ser monitor do laboratório.")
		}
	}
}
