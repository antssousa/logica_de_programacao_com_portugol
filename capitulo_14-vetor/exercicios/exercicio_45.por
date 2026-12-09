/*
 * Exercício 45 — Código secreto do clube de leitura
 * O clube usa senhas de 6 vogais minúsculas. Leia cada caractere (se
 * não for vogal, peça de novo) e depois troque as vogais pelo código
 * do clube: a -> z, e -> 3, i -> l, o -> 0, u -> $. Mostre a senha
 * original e a codificada.
 */
programa
{
	funcao inicio()
	{
		caracter senha[6]
		inteiro contador
		cadeia senhaDigitada, senhaCodificada

		senhaDigitada = ""
		senhaCodificada = ""
		para (contador = 0; contador < 6; contador++) {
			escreva("Digite um caractere: ")
			leia(senha[contador])
			enquanto (senha[contador] != 'a' e senha[contador] != 'e'
			e senha[contador] != 'i' e senha[contador] != 'o'
			e senha[contador] != 'u') {
				escreva("\nDigite uma vogal minúscula!")
				escreva("\nDigite um caractere: ")
				leia(senha[contador])
			}
			senhaDigitada = senhaDigitada + senha[contador]
		}
		para (contador = 0; contador < 6; contador++) {
			se (senha[contador] == 'a') {
				senha[contador] = 'z'
			} senao se (senha[contador] == 'e') {
				senha[contador] = '3'
			} senao se (senha[contador] == 'i') {
				senha[contador] = 'l'
			} senao se (senha[contador] == 'o') {
				senha[contador] = '0'
			} senao se (senha[contador] == 'u') {
				senha[contador] = '$'
			}
			senhaCodificada = senhaCodificada + senha[contador]
		}
		escreva("\nSenha digitada: ", senhaDigitada)
		escreva("\nSenha codificada: ", senhaCodificada)
	}
}
