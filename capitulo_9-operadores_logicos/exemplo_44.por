/*
 * Exemplo 44 — Quem pode ir à olimpíada? (operador e)
 * As mesmas regras do Exemplo 43 em uma única condição com o operador
 * lógico e: todas as partes precisam ser verdadeiras.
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
		se ((idade >= 14 e horasTreino >= 20.0) e problemasResolvidos >= 30.0) {
			escreva("Pode representar a escola")
		} senao {
			escreva("Ainda não pode representar a escola")
		}
	}
}
