/*
 * Exemplo 33 — Comparando textos
 * A secretaria pede documentos diferentes na matrícula: quem estudou o
 * ano anterior nesta escola só confirma o RA; quem vem de outra escola
 * traz o histórico escolar.
 */
programa
{
	funcao inicio()
	{
		cadeia escolaAnterior

		escreva("Digite o nome da escola onde estudou no ano passado: ")
		leia(escolaAnterior)
		se (escolaAnterior == "Monteiro Lobato") {
			escreva("Confirmar o número do RA.")
		} senao {
			escreva("Solicitar o histórico escolar.")
		}
	}
}
