/*
 * Exercício 25 — IMC na aula de Educação Física
 * Leia o peso (kg) e a altura (m), calcule o IMC = peso / altura² e
 * mostre a classificação: abaixo de 18.5 Magreza; de 18.5 a 24.9
 * Normal; de 25 a 29.9 Sobrepeso; 30 ou mais Obesidade.
 */
programa
{
	funcao inicio()
	{
		real peso, altura, imc

		escreva("Digite o seu peso: ")
		leia(peso)
		escreva("Digite a sua altura: ")
		leia(altura)
		imc = peso / (altura * altura)
		se (imc < 18.5) {
			escreva("Magreza")
		} senao se (imc < 25.0) {
			escreva("Normal")
		} senao se (imc < 30.0) {
			escreva("Sobrepeso")
		} senao {
			escreva("Obesidade")
		}
	}
}
