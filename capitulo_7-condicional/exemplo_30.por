/*
 * Exemplo 30 — Pode ir sozinho à excursão?
 * Na excursão da escola, alunos com 16 anos ou mais podem ir sem
 * autorização dos pais. O programa lê a idade e avisa apenas quando
 * a autorização não é necessária.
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
	}
}
