/*
 * Exemplo 57 — Corrida de 100 metros
 * Na aula de Educação Física, o professor cronometra quantos alunos
 * quiser. Tempos acima de 16 segundos indicam que o aluno precisa de
 * mais treino. No fim, o programa mostra quantos tempos foram medidos
 * e quantos ficaram acima de 16 s.
 */
programa
{
	funcao inicio()
	{
		real tempo
		cadeia continuarRepetindo = "sim"
		inteiro qtdMedidos = 0, qtdAcimaDoTempo = 0

		enquanto (continuarRepetindo == "sim") {
			escreva("Digite o tempo do aluno (em segundos): ")
			leia(tempo)
			se (tempo > 16.0) {
				qtdAcimaDoTempo++
			}
			qtdMedidos++
			escreva("Digite sim para medir outro aluno ou não para sair: ")
			leia(continuarRepetindo)
		}
		escreva("Tempos medidos: ", qtdMedidos, ".\nAcima de 16 segundos: ", qtdAcimaDoTempo, ".")
	}
}
