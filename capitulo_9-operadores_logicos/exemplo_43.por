/*
 * Exemplo 43 — Quem pode ir à olimpíada? (se aninhados)
 * Para representar a escola na olimpíada de matemática, o aluno precisa
 * ter 14 anos ou mais, ter feito pelo menos 20 horas de treino e ter
 * resolvido pelo menos 30 problemas da lista. Esta versão usa um se
 * dentro do outro.
 */
programa
{
	funcao inicio()
	{
		inteiro idade
		real horasTreino, problemasResolvidos

		escreva("Digite a idade do(a) aluno(a): ")
		leia(idade)
		escreva("Digite as horas de treino feitas: ")
		leia(horasTreino)
		escreva("Digite quantos problemas da lista foram resolvidos: ")
		leia(problemasResolvidos)
		se (idade >= 14) {
			se (horasTreino >= 20.0) {
				se (problemasResolvidos >= 30.0) {
					escreva("Pode representar a escola")
				} senao {
					escreva("Ainda não pode representar a escola")
				}
			} senao {
				escreva("Ainda não pode representar a escola")
			}
		} senao {
			escreva("Ainda não pode representar a escola")
		}
	}
}
