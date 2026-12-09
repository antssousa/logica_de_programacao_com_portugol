/*
 * Exercício 34 — Time de vôlei
 * O professor de Educação Física mediu os 12 alunos que querem entrar
 * no time de vôlei. Leia as alturas e conte quantos têm mais de 1.75 m.
 */
programa
{
	funcao inicio()
	{
		real altura
		inteiro aluno, maisDeUmSetentaECinco

		maisDeUmSetentaECinco = 0
		para (aluno = 1; aluno <= 12; aluno++) {
			escreva("Digite a altura do aluno ", aluno, ": ")
			leia(altura)
			se (altura > 1.75) {
				maisDeUmSetentaECinco++
			}
		}
		escreva("Alunos com mais de 1.75 m: ", maisDeUmSetentaECinco)
	}
}
