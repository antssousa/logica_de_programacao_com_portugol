/*
 * Exemplo 58 — A corrida com faca enquanto
 * O Exemplo 57 reescrito com faca...enquanto: o bloco executa pelo
 * menos uma vez e a condição é testada no final.
 */
programa
{
	funcao inicio()
	{
		real tempo
		cadeia continuarRepetindo
		inteiro qtdMedidos = 0, qtdAcimaDoTempo = 0

		faca {
			escreva("Digite o tempo do aluno (em segundos): ")
			leia(tempo)
			se (tempo > 16.0) {
				qtdAcimaDoTempo++
			}
			qtdMedidos++
			escreva("Digite sim para medir outro aluno ou não para sair: ")
			leia(continuarRepetindo)
		} enquanto (continuarRepetindo == "sim")
		escreva("Foram medidos ", qtdMedidos, " tempo(s) e ", qtdAcimaDoTempo, " ficaram acima de 16 segundos.")
	}
}
