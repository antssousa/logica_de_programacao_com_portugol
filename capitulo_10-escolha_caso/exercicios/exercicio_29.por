/*
 * Exercício 29 — Mês da avaliação
 * As datas das avaliações estão anotadas com o número do mês. Leia um
 * número de 1 a 12 e mostre o nome do mês usando escolha; para outro
 * número, mostre "Número inválido.".
 */
programa
{
	funcao inicio()
	{
		inteiro numero

		escreva("Digite um número entre 1 e 12: ")
		leia(numero)
		escolha (numero) {
			caso 1:
				escreva("O mês correspondente ao número é janeiro.")
			pare
			caso 2:
				escreva("O mês correspondente ao número é fevereiro.")
			pare
			caso 3:
				escreva("O mês correspondente ao número é março.")
			pare
			caso 4:
				escreva("O mês correspondente ao número é abril.")
			pare
			caso 5:
				escreva("O mês correspondente ao número é maio.")
			pare
			caso 6:
				escreva("O mês correspondente ao número é junho.")
			pare
			caso 7:
				escreva("O mês correspondente ao número é julho.")
			pare
			caso 8:
				escreva("O mês correspondente ao número é agosto.")
			pare
			caso 9:
				escreva("O mês correspondente ao número é setembro.")
			pare
			caso 10:
				escreva("O mês correspondente ao número é outubro.")
			pare
			caso 11:
				escreva("O mês correspondente ao número é novembro.")
			pare
			caso 12:
				escreva("O mês correspondente ao número é dezembro.")
			pare
			caso contrario:
				escreva("Número inválido.")
		}
	}
}
