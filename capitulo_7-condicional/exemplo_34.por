/*
 * Exemplo 34 — Invertendo a condição
 * O mesmo programa do Exemplo 33 escrito com o operador != (diferente).
 * Os blocos trocam de lugar e o resultado é igual.
 */
programa
{
	funcao inicio()
	{
		cadeia escolaAnterior

		escreva("Digite o nome da escola onde estudou no ano passado: ")
		leia(escolaAnterior)
		se (escolaAnterior != "Monteiro Lobato") {
			escreva("Solicitar o histórico escolar.")
		} senao {
			escreva("Confirmar o número do RA.")
		}
	}
}
