/*
 * Exemplo 32 — se e senao
 * O mesmo programa com senao: se a condição for falsa, executa o outro
 * bloco. Assim a condição é testada uma vez só.
 */
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("Digite sua idade: ")
		leia(idade)
		se (idade >= 16) {
			escreva("Não precisa de autorização dos pais")
		} senao {
			escreva("Precisa trazer a autorização assinada")
		}
	}
}
