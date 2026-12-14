# Gabarito comentado – Capítulo 8 – Escolha/caso: menus e opções

**Para pensar.** Com `2`, a saída é `50`. Com `4`, a saída é `41`.

| Execução | n | Começa em | Comandos executados | Para em | pontos | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | `caso 2` | `+ 20`, `+ 30` | `pare` do caso 3 | 50 | `50` |
| 2 | 4 | `caso 4` | `+ 40`, `+ 1` | fim do `escolha` | 41 | `41` |

Na execução 2, o `caso 4` não tem `pare`, e o programa desce até o `caso contrario`, mesmo o valor sendo 4. Lembre: o `caso contrario` não "testa" nada; ele é só mais um ponto de entrada, e quem já está dentro passa por ele.

**Exercício 8.1**

a) Faz o programa sair do `escolha`, sem executar os casos de baixo.
b) Quando o valor examinado não é igual a nenhum dos casos (ou quando o programa "vaza" de um caso sem `pare` até ele).
c) `inteiro` e `caracter`.

**Exercício 8.2**

a) `escolha`: um valor comparado por igualdade com 12 números.
b) `se ... senao se`: são faixas de valores.
c) `escolha`: um `caracter` comparado com valores fixos.
d) `se`: há duas variáveis e comparações com `>=`.

**Exercício 8.3**

```portugol
programa {
	funcao inicio() {
		inteiro turma
		leia(turma)
		escolha (turma) {
			caso 1:
				escreva("Turma 1A\n")
				pare
			caso 2:
				escreva("Turma 1B\n")
				pare
			caso contrario:
				escreva("Turma não encontrada\n")
		}
	}
}
```

**Exercício 8.4** Com `lugar = 2`: `Medalha de prata` e `Medalha de bronze`. Com `lugar = 0`: `Certificado de participação`.

**Exercício 8.5**

```portugol
programa {
	funcao inicio() {
		inteiro mes

		escreva("Número do mês: ")
		leia(mes)

		escolha (mes) {
			caso 1:
				escreva("Janeiro\n")
				pare
			caso 2:
				escreva("Fevereiro\n")
				pare
			caso 3:
				escreva("Março\n")
				pare
			caso 4:
				escreva("Abril\n")
				pare
			caso 5:
				escreva("Maio\n")
				pare
			caso 6:
				escreva("Junho\n")
				pare
			caso 7:
				escreva("Julho\n")
				pare
			caso 8:
				escreva("Agosto\n")
				pare
			caso 9:
				escreva("Setembro\n")
				pare
			caso 10:
				escreva("Outubro\n")
				pare
			caso 11:
				escreva("Novembro\n")
				pare
			caso 12:
				escreva("Dezembro\n")
				pare
			caso contrario:
				escreva("Mês inválido\n")
		}
	}
}
```

Comentário: é longo, mas cada linha é óbvia. Quando você aprender vetores (capítulo 12), dá para guardar os 12 nomes numa lista e trocar tudo isso por uma linha.

**Exercício 8.6**

```portugol
programa {
	funcao inicio() {
		inteiro dia

		escreva("Dia (1 = domingo ... 7 = sábado): ")
		leia(dia)

		escolha (dia) {
			caso 1:
			caso 7:
				escreva("Refeitório fechado\n")
				pare
			caso 2:
				escreva("Arroz com feijão e frango\n")
				pare
			caso 3:
				escreva("Macarronada\n")
				pare
			caso 4:
				escreva("Feijoada\n")
				pare
			caso 5:
				escreva("Peixe\n")
				pare
			caso 6:
				escreva("Sopa\n")
				pare
			caso contrario:
				escreva("Dia inválido\n")
		}
	}
}
```

**Exercício 8.7**

```portugol
programa {
	funcao inicio() {
		caracter turno

		escreva("Turno (M/T/N): ")
		leia(turno)

		escolha (turno) {
			caso 'M':
			caso 'm':
				escreva("Entrada às 7:00\n")
				pare
			caso 'T':
			caso 't':
				escreva("Entrada às 13:00\n")
				pare
			caso 'N':
			caso 'n':
				escreva("Entrada às 18:30\n")
				pare
			caso contrario:
				escreva("Turno inválido\n")
		}
	}
}
```

**Exercício 8.8**

```portugol
programa {
	funcao inicio() {
		inteiro opcao
		real lado, base, altura

		escreva("1 - Quadrado\n")
		escreva("2 - Retângulo\n")
		escreva("3 - Triângulo\n")
		escreva("Opção: ")
		leia(opcao)

		escolha (opcao) {
			caso 1:
				escreva("Lado: ")
				leia(lado)
				escreva("Área: ", lado * lado, "\n")
				pare
			caso 2:
				escreva("Base: ")
				leia(base)
				escreva("Altura: ")
				leia(altura)
				escreva("Área: ", base * altura, "\n")
				pare
			caso 3:
				escreva("Base: ")
				leia(base)
				escreva("Altura: ")
				leia(altura)
				escreva("Área: ", base * altura / 2, "\n")
				pare
			caso contrario:
				escreva("Opção inválida\n")
		}
	}
}
```

**Exercício 8.9**

```portugol
programa {
	funcao inicio() {
		inteiro nota

		escreva("Nota (0 a 10): ")
		leia(nota)

		escolha (nota) {
			caso 10:
			caso 9:
				escreva("A\n")
				pare
			caso 8:
			caso 7:
				escreva("B\n")
				pare
			caso 6:
			caso 5:
				escreva("C\n")
				pare
			caso 4:
			caso 3:
			caso 2:
			caso 1:
			caso 0:
				escreva("D\n")
				pare
			caso contrario:
				escreva("Nota inválida\n")
		}
	}
}
```

Comentário: funciona porque as notas são inteiras e poucas. Com notas reais (7.5), seria impossível listar todos os valores, e o `se ... senao se` do capítulo 7 volta a ser a ferramenta certa.

**Exercício 8.10**

```portugol
programa {
	funcao inicio() {
		caracter dado
		inteiro faces, resultado

		escreva("Dado (a = d4, b = d6, c = d8, d = d20): ")
		leia(dado)

		faces = 0
		escolha (dado) {
			caso 'a':
				faces = 4
				pare
			caso 'b':
				faces = 6
				pare
			caso 'c':
				faces = 8
				pare
			caso 'd':
				faces = 20
				pare
			caso contrario:
				escreva("Dado desconhecido\n")
		}

		se (faces != 0) {
			escreva("Dado de ", faces, " faces. Resultado: ")
			leia(resultado)
			se (resultado >= 1 e resultado <= faces) {
				escreva("Valor possível\n")
			} senao {
				escreva("Valor impossível neste dado\n")
			}
		}
	}
}
```

Comentário: `faces = 0` antes do `escolha` funciona como um aviso: se continuar 0, o dado era desconhecido, e o programa não pede o resultado.

**Exercício 8.11** No desempate, as perguntas comparam duas variáveis entre si (`P1 > P2`, `S1 > S2`) e usam `>`: não há um único valor sendo comparado por igualdade com constantes. Já no Problema 1 deste capítulo, há um único valor (o operador) comparado com quatro caracteres fixos, que é exatamente o que o `escolha` faz.

**Exercício 8.12** A ideia: entrar no caso do mês e "vazar" até o fim, escrevendo um `*` em cada caso pelo caminho. O programa do Caio só tem os casos de 10 a 12. Faltam os casos de 1 a 9, e o `caso 12` precisa também escrever o seu `*` (em dezembro, falta 1 mês: o próprio dezembro).

```portugol
programa {
	funcao inicio() {
		inteiro mes
		leia(mes)
		escolha (mes) {
			caso 1:
				escreva("*")
			caso 2:
				escreva("*")
			caso 3:
				escreva("*")
			caso 4:
				escreva("*")
			caso 5:
				escreva("*")
			caso 6:
				escreva("*")
			caso 7:
				escreva("*")
			caso 8:
				escreva("*")
			caso 9:
				escreva("*")
			caso 10:
				escreva("*")
			caso 11:
				escreva("*")
			caso 12:
				escreva("*")
				escreva("\n")
				pare
			caso contrario:
				escreva("Mês inválido\n")
		}
	}
}
```

| Passo | Comando | mes | Saída acumulada |
| --- | --- | --- | --- |
| 1 | `leia(mes)` | 10 | |
| 2 | `escolha`: começa no `caso 10` | 10 | |
| 3 | `escreva("*")` do caso 10 | 10 | `*` |
| 4 | vaza para o caso 11: `escreva("*")` | 10 | `**` |
| 5 | vaza para o caso 12: `escreva("*")` | 10 | `***` |
| 6 | `escreva("\n")` e `pare` | 10 | `***` |

Comentário: aqui o vazamento é intencional, e o efeito é contar "do mês até dezembro". É um truque curioso, mas difícil de ler; com a repetição (capítulo 9), o mesmo resultado sai em três linhas.

**Exercício 8.13**

```portugol
programa {
	funcao inicio() {
		caracter j1, j2

		escreva("Jogador 1 (R/P/T): ")
		leia(j1)
		escreva("Jogador 2 (R/P/T): ")
		leia(j2)

		escolha (j1) {
			caso 'R':
				se (j2 == 'R') {
					escreva("Empate\n")
				} senao se (j2 == 'T') {
					escreva("Jogador 1 venceu\n")
				} senao {
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso 'P':
				se (j2 == 'P') {
					escreva("Empate\n")
				} senao se (j2 == 'R') {
					escreva("Jogador 1 venceu\n")
				} senao {
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso 'T':
				se (j2 == 'T') {
					escreva("Empate\n")
				} senao se (j2 == 'P') {
					escreva("Jogador 1 venceu\n")
				} senao {
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso contrario:
				escreva("Jogada inválida\n")
		}
	}
}
```

Comentário: o programa supõe que o jogador 2 digitou uma letra válida. Validar as duas jogadas com `e`/`ou` é uma boa melhoria.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro A, B
		caracter op

		leia(A)
		leia(op)
		leia(B)

		escolha (op) {
			caso '+':
				escreva(A + B, "\n")
				pare
			caso '-':
				escreva(A - B, "\n")
				pare
			caso '*':
				escreva(A * B, "\n")
				pare
			caso '/':
				se (B == 0) {
					escreva("erro\n")
				} senao {
					escreva(A / B, "\n")
				}
				pare
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | A | op | B | Caso | B == 0? | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 7 | `+` | 5 | `caso '+'` | (não testa) | `12` |
| 2 | 2 | 7 | `/` | 2 | `caso '/'` | falso | `3` |
| 3 | 3 | 8 | `/` | 0 | `caso '/'` | verdadeiro | `erro` |
| 4 | 4 | -6 | `*` | 4 | `caso '*'` | (não testa) | `-24` |

Comentário: o enunciado garante que o operador é um dos quatro, então o `caso contrario` não é necessário. A verificação de B == 0 fica dentro do caso da divisão: é o único lugar onde ela importa. Como A e B são inteiros, `7 / 2` dá 3, exatamente o quociente inteiro pedido.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		inteiro N

		leia(N)

		escolha (N) {
			caso 1:
				escreva("domingo\n")
				pare
			caso 2:
				escreva("segunda\n")
				pare
			caso 3:
				escreva("terca\n")
				pare
			caso 4:
				escreva("quarta\n")
				pare
			caso 5:
				escreva("quinta\n")
				pare
			caso 6:
				escreva("sexta\n")
				pare
			caso 7:
				escreva("sabado\n")
				pare
			caso contrario:
				escreva("invalido\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | N | Caso executado | Saída |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | `caso 1` | `domingo` |
| 2 | 2 | 4 | `caso 4` | `quarta` |
| 3 | 3 | 7 | `caso 7` | `sabado` |
| 4 | 4 | 0 | `caso contrario` | `invalido` |

Comentário: as restrições permitem N negativo ou maior que 7, e o juiz certamente testa esses valores. Sem o `caso contrario`, o programa não escreveria nada, e a resposta seria considerada errada.
