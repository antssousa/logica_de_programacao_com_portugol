/*
 * Exemplo 17 — Texto e variável juntos
 * Para a mensagem ficar clara, o escreva mistura texto (entre aspas) e
 * variável, separados por vírgula.
 */
programa
{
	funcao inicio()
	{
		inteiro idade, anoNascimento = 2010, anoAtual = 2026
		idade = anoAtual - anoNascimento
		escreva("A Bia completa ", idade, " anos este ano.")
	}
}
