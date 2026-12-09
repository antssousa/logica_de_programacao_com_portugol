/*
 * Exemplo 54 — Arrecadação da rifa
 * Dez alunos venderam rifas para a formatura. O programa lê quanto cada
 * um arrecadou e, no fim, mostra a maior arrecadação, a média e o total.
 */
programa
{
	funcao inicio()
	{
		real valorArrecadado, maiorValor = 0.0, totalArrecadado = 0.0
		inteiro cont

		para (cont = 1; cont <= 10; cont++) {
			escreva("****** Rifa da formatura ******")
			escreva("\n")
			escreva(" Quanto o aluno ", cont, " arrecadou: ")
			leia(valorArrecadado)
			se (cont == 1) { // só na primeira volta: o primeiro valor é o maior até agora
				maiorValor = valorArrecadado
			} senao { // nas demais voltas
				se (valorArrecadado > maiorValor) { // o novo valor é maior?
					maiorValor = valorArrecadado
				}
			}
			// acumula a soma de todos os valores
			totalArrecadado = totalArrecadado + valorArrecadado
		}
		escreva("Relatório da rifa")
		escreva("\n")
		escreva("Maior arrecadação: ", maiorValor)
		escreva("\n")
		escreva("Média por aluno: ", totalArrecadado / 10)
		escreva("\n")
		escreva("Total arrecadado: ", totalArrecadado)
	}
}
