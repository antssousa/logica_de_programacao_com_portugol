/*
 * Exemplo 35 — Escolhendo a oficina
 * Na feira de ciências há duas oficinas. O aluno digita 1 ou 2 e o
 * programa indica a sala.
 */
programa
{
	funcao inicio()
	{
		inteiro oficina

		escreva("Feira de Ciências\n")
		escreva("Digite 1 para a oficina de robótica ou 2 para a oficina de astronomia: ")
		leia(oficina)
		se (oficina == 1) {
			escreva("Laboratório de informática, no 2º andar")
		} senao {
			escreva("Sala 12, ao lado da biblioteca")
		}
	}
}
