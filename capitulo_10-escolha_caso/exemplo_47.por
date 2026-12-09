/*
 * Exemplo 47 — escolha com código inteiro
 * A cantina tem quatro sucos naturais, cada um com um código. O aluno
 * digita o código e o programa mostra o suco e as calorias do copo.
 */
programa
{
	funcao inicio()
	{
		inteiro codigoSuco

		escreva("Sucos naturais da cantina\n")
		escreva("Código 1 - Laranja \n")
		escreva("Código 2 - Maracujá \n")
		escreva("Código 3 - Goiaba \n")
		escreva("Código 4 - Limão \n")
		escreva("Digite o código do suco (1 até 4): ")
		leia(codigoSuco)
		escolha (codigoSuco) {
			caso 1:
				escreva("Suco de laranja - 110 calorias")
			pare
			caso 2:
				escreva("Suco de maracujá - 95 calorias")
			pare
			caso 3:
				escreva("Suco de goiaba - 100 calorias")
			pare
			caso 4:
				escreva("Suco de limão - 60 calorias")
			pare
			caso contrario:
				escreva("Código inválido")
		}
	}
}
