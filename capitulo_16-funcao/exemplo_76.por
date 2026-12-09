/*
 * Exemplo 76 — Quanta água beber por dia
 * A enfermaria da escola quer orientar os alunos sobre hidratação. A
 * função lê o peso (pedindo de novo se for zero ou negativo) e se o
 * aluno pratica esporte (S ou N), e calcula os litros de água por dia:
 * 40 ml por kg para quem pratica esporte e 35 ml por kg para quem não.
 */
programa
{
	funcao calcularAguaDiaria() {
		real peso, litros
		caracter praticaEsporte

		faca {
			escreva("Digite seu peso (kg): ")
			leia(peso)
		} enquanto (peso <= 0)
		faca {
			escreva("Digite S se você pratica esporte ou N se não pratica: ")
			leia(praticaEsporte)
		} enquanto (praticaEsporte != 'S' e praticaEsporte != 'N')
		se (praticaEsporte == 'S') {
			litros = peso * 0.04
		} senao {
			litros = peso * 0.035
		}
		escreva("Você deve beber ", litros, " litros de água por dia.")
	}

	funcao inicio()
	{
		escreva("Início do programa principal")
		escreva("\n")
		calcularAguaDiaria()
		escreva("\n")
		escreva("Final do programa principal")
	}
}
