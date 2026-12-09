/*
 * Exemplo 60 — Validando a idade
 * O curso de primeiros socorros da escola aceita alunos a partir de
 * 16 anos. O programa pede a idade de novo enquanto ela for menor que 16.
 */
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("****** Inscrição no curso de primeiros socorros ******\n")
		faca {
			escreva("Atenção! O curso é para alunos com 16 anos ou mais. \n")
			escreva("Digite a idade do aluno: ")
			leia(idade)
		} enquanto (idade < 16)
	}
}
