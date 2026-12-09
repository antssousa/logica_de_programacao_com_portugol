/*
 * Exemplo 78 — Variável local fora do escopo (este programa NÃO compila de propósito)
 * A variável notaAjustada foi declarada dentro do bloco do se, então
 * só existe ali. Ao tentar usá-la depois do se, o Portugol Studio
 * avisa que ela não foi declarada neste escopo.
 */
programa
{
	funcao inicio()
	{
		inteiro nota = 6

		se (nota == 6) {
			inteiro notaAjustada = 7
		}
		escreva("A nota ajustada é ", notaAjustada)
	}
}
