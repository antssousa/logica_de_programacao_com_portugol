/*
 * Exercício 43 — Saltos em distância
 * A Bia fez 6 saltos na aula de atletismo. Leia a distância de cada
 * salto (em metros) e mostre-as na ordem inversa, do último ao primeiro.
 */
programa
{
	funcao inicio()
	{
		real saltos[6]
		inteiro contador

		para (contador = 0; contador < 6; contador++) {
			escreva("Digite a distância do ", contador + 1, "º salto: ")
			leia(saltos[contador])
		}
		para (contador = 5; contador >= 0; contador--) {
			escreva("\nSalto ", contador + 1, ": ", saltos[contador], " m.")
		}
	}
}
