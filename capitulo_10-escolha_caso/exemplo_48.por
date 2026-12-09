/*
 * Exemplo 48 — escolha com código caracter
 * O mesmo cardápio de sucos do Exemplo 47, agora com códigos de A a D.
 * Repare nas aspas simples em cada caso.
 */
programa
{
	funcao inicio()
	{
		caracter codigoSuco

		escreva("Sucos naturais da cantina\n")
		escreva("Código A - Laranja \n")
		escreva("Código B - Maracujá \n")
		escreva("Código C - Goiaba \n")
		escreva("Código D - Limão \n")
		escreva("Digite o código do suco (A até D): ")
		leia(codigoSuco)
		escolha (codigoSuco) {
			caso 'A':
				escreva("Suco de laranja - 110 calorias")
			pare
			caso 'B':
				escreva("Suco de maracujá - 95 calorias")
			pare
			caso 'C':
				escreva("Suco de goiaba - 100 calorias")
			pare
			caso 'D':
				escreva("Suco de limão - 60 calorias")
			pare
			caso contrario:
				escreva("Código inválido")
		}
	}
}
