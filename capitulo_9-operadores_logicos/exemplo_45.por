/*
 * Exemplo 45 — Aula de Educação Física na quadra (operador e)
 * A aula acontece na quadra externa somente se fizer sol E a quadra
 * não estiver reservada para outro evento.
 */
programa
{
	funcao inicio()
	{
		cadeia previsaoTempo
		caracter quadraReservada

		escreva("Digite a previsão do tempo para amanhã (sol ou chuva): ")
		leia(previsaoTempo)
		escreva("A quadra está reservada? Digite s ou n: ")
		leia(quadraReservada)
		se (previsaoTempo == "sol" e quadraReservada == 'n') {
			escreva("Oba, a aula será na quadra.")
		} senao {
			escreva("A aula será no ginásio coberto.")
		}
	}
}
