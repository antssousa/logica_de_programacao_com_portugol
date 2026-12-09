/*
 * Exemplo 40 — Ingresso da festa junina (senao se)
 * As mesmas regras do Exemplo 39 escritas com senao se. Compare como o
 * código fica mais fácil de ler.
 */
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("Digite a idade: ")
		leia(idade)
		se (idade < 6) {
			escreva("Entrada gratuita")
		} senao se (idade < 18) {
			escreva("Meia-entrada")
		} senao se (idade < 60) {
			escreva("Entrada inteira")
		} senao {
			escreva("Meia-entrada")
		}
	}
}
