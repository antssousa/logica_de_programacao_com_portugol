/*
 * Exemplo 46 — Trocando e por ou
 * O mesmo programa do Exemplo 45 com o operador ou: basta UMA das
 * condições ser verdadeira. Compare os resultados para as mesmas
 * entradas e veja por que esta versão está errada para essa regra.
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
		se (previsaoTempo == "sol" ou quadraReservada == 'n') {
			escreva("Oba, a aula será na quadra.")
		} senao {
			escreva("A aula será no ginásio coberto.")
		}
	}
}
