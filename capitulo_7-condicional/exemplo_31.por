/*
 * Exemplo 31 — Dois se separados
 * Para avisar também quem precisa da autorização, a primeira ideia é
 * usar um segundo se com a condição contrária.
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
		}
		se (idade < 16) {
			escreva("Precisa trazer a autorização assinada")
		}
	}
}
