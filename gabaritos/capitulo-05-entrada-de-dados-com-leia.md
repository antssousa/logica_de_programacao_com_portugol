# Gabarito comentado – Capítulo 5 – Entrada de dados com leia

**Para pensar.** Com `3` e `5`, a saída é `5 3`: o programa troca os valores digitados, sem usar variável auxiliar. É a troca com somas e subtrações do Exercício 3.12.

| Passo | Comando | Entrada digitada | x | y | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia(x)` | `3` | 3 | | |
| 2 | `leia(y)` | `5` | 3 | 5 | |
| 3 | `x = x + y` | | 8 | 5 | |
| 4 | `y = x - y` | | 8 | 3 | |
| 5 | `x = x - y` | | 5 | 3 | |
| 6 | `escreva(x, " ", y, "\n")` | | 5 | 3 | `5 3` |

Com `10` e `10`, a saída é `10 10`: os valores são trocados, mas, como são iguais, nada parece mudar. É um bom caso de borda para testar qualquer troca.

**Exercício 5.1** Respostas possíveis:

a) `inteiro idade`, `escreva("Sua idade: ")`, `leia(idade)`
b) `real preco`, `escreva("Preço do produto (ex.: 5.50): ")`, `leia(preco)`
c) `cadeia cidade`, `escreva("Cidade: ")`, `leia(cidade)`
d) `caracter tamanho`, `escreva("Tamanho (P, M ou G): ")`, `leia(tamanho)`

**Exercício 5.2** A ordem correta é: pergunta, leitura, cálculo, resultado. Com as declarações:

```portugol
programa {
	funcao inicio() {
		inteiro numero, dobro
		escreva("Digite um número: ")
		leia(numero)
		dobro = numero * 2
		escreva("Dobro: ", dobro, "\n")
	}
}
```

**Exercício 5.3** O programa é corrigido por um juiz automático que compara toda a saída com a resposta esperada. A mensagem "Digite um número" seria considerada parte da saída, e a resposta não bateria, mesmo com o cálculo certo.

**Exercício 5.4**

a) Funciona.
b) Não funciona: `4.2` tem parte decimal.
c) Funciona: a variável guarda `42.0`.
d) Funciona: a variável guarda o texto `42`, com o qual não dá para fazer contas.
e) Não funciona como esperado: `caracter` guarda um único caractere.
f) Funciona.

**Exercício 5.5**

```portugol
programa {
	funcao inicio() {
		cadeia primeiroNome, sobrenome

		escreva("Primeiro nome: ")
		leia(primeiroNome)
		escreva("Sobrenome: ")
		leia(sobrenome)

		escreva(sobrenome, ", ", primeiroNome, "\n")
	}
}
```

**Exercício 5.6**

```portugol
programa {
	funcao inicio() {
		inteiro anoNascimento, anoAtual, idade

		escreva("Ano de nascimento: ")
		leia(anoNascimento)
		escreva("Ano atual: ")
		leia(anoAtual)

		idade = anoAtual - anoNascimento

		escreva("Você completa ", idade, " anos em ", anoAtual, ".\n")
	}
}
```

Comentário: ler o ano atual, em vez de deixá-lo fixo no código, faz o programa continuar certo no ano que vem.

**Exercício 5.7**

```portugol
programa {
	funcao inicio() {
		real celsius, kelvin, fahrenheit

		escreva("Temperatura em Celsius: ")
		leia(celsius)

		kelvin = celsius + 273.15
		fahrenheit = 1.8 * celsius + 32

		escreva("Kelvin: ", kelvin, "\n")
		escreva("Fahrenheit: ", fahrenheit, "\n")
	}
}
```

Com 28: `28 + 273.15 = 301.15` e `1.8 × 28 + 32 = 50.4 + 32 = 82.4`. Comentário: em contas com reais, o computador às vezes mostra algo como `82.39999999999999` no lugar de `82.4`. Não é erro do seu programa: é a forma como o computador guarda números com vírgula. Arredondar a saída fica para o capítulo 14.

**Exercício 5.8**

```portugol
programa {
	funcao inicio() {
		const real PRECO_COXINHA = 5.50
		inteiro quantidade
		real pago, total, troco

		escreva("Quantas coxinhas? ")
		leia(quantidade)
		escreva("Valor entregue: R$ ")
		leia(pago)

		total = quantidade * PRECO_COXINHA
		troco = pago - total

		escreva("Total: R$ ", total, "\n")
		escreva("Troco: R$ ", troco, "\n")
	}
}
```

Com 2 coxinhas e R$ 20.00: total `11.0` e troco `9.0`. Comentário: se o cliente entregar menos que o total, o troco sai negativo. Avisar "dinheiro insuficiente" exige uma decisão, assunto do capítulo 6.

**Exercício 5.9**

```portugol
programa {
	funcao inicio() {
		const inteiro HORAS_DE_TRABALHO = 576   // 8 pedreiros x 72 horas
		inteiro pedreiros
		real horas

		escreva("Pedreiros disponíveis: ")
		leia(pedreiros)

		horas = HORAS_DE_TRABALHO / (pedreiros * 1.0)

		escreva(pedreiros, " pedreiros levam ", horas, " horas.\n")
	}
}
```

Com 2: `576 / 2.0 = 288.0`. Comentário: o `* 1.0` transforma o divisor em real, para que a divisão tenha parte decimal quando o resultado não for exato (com 5 pedreiros, por exemplo, são 115.2 horas). É a mesma ideia do `soma / 3.0` do capítulo 4.

**Exercício 5.10**

```portugol
programa {
	funcao inicio() {
		inteiro total, h, m, s, resto

		escreva("Segundos: ")
		leia(total)

		h = total / 3600
		resto = total % 3600
		m = resto / 60
		s = resto % 60

		escreva(h, ":", m, ":", s, "\n")
	}
}
```

O que mudou: o valor de `total` agora vem do `leia`, e não de uma atribuição fixa. Todo o processamento ficou igual. É por isso que resolver primeiro com valores fixos (capítulos 3 e 4) é uma boa estratégia: depois, só a entrada muda.

**Exercício 5.11**

```portugol
programa {
	funcao inicio() {
		const inteiro DIAS_UTEIS = 22
		real salario, valorHora
		inteiro horasPorDia

		escreva("Salário mensal: R$ ")
		leia(salario)
		escreva("Horas trabalhadas por dia: ")
		leia(horasPorDia)

		valorHora = salario / (horasPorDia * DIAS_UTEIS)

		escreva("Você ganha R$ ", valorHora, " por hora.\n")
	}
}
```

| Passo | Comando | Entrada digitada | salario | horasPorDia | valorHora | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia(salario)` | `1760.00` | 1760.0 | | | |
| 2 | `leia(horasPorDia)` | `8` | 1760.0 | 8 | | |
| 3 | `valorHora = salario / (horasPorDia * DIAS_UTEIS)` | | 1760.0 | 8 | 10.0 | |
| 4 | `escreva(...)` | | 1760.0 | 8 | 10.0 | `Você ganha R$ 10.0 por hora.` |

No passo 3, os parênteses fazem `8 * 22 = 176` primeiro; depois, `1760.0 / 176 = 10.0` (real, porque `salario` é real). Os `escreva` das perguntas foram omitidos da tabela.

**Exercício 5.12** Os três problemas:

1. `leia("b")` não roda: o `leia` precisa de uma variável, e `"b"` é um texto. Correção: `leia(b)`.
2. `soma = a + b` está antes das leituras: soma gavetas que ainda não receberam valor. O Portugol Studio não executa e avisa que as variáveis `a` e `b` não foram inicializadas. Correção: mover a linha para depois dos `leia`.
3. `media = soma / 2` é uma divisão entre inteiros: com 7 e 8, a média sairia `7.0` em vez de `7.5`. Correção: `media = soma / 2.0`.

```portugol
programa {
	funcao inicio() {
		inteiro a, b, soma
		real media

		escreva("Digite o primeiro número: ")
		leia(a)
		escreva("Digite o segundo número: ")
		leia(b)

		soma = a + b
		media = soma / 2.0

		escreva("Soma: ", soma, " Média: ", media, "\n")
	}
}
```

**Exercício 5.13**

```portugol
programa {
	funcao inicio() {
		inteiro quantidade
		real pago, troco

		leia(quantidade)
		leia(pago)

		troco = pago - quantidade * 5.50

		escreva(troco, "\n")
	}
}
```

Comentário: sem mensagens e sem rótulo na saída. A precedência garante que a multiplicação é feita antes da subtração.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro N, C, onibus

		leia(N)
		leia(C)

		onibus = (N + C - 1) / C

		escreva(onibus, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Comando | Entrada digitada | N | C | onibus | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia(N)` | `90` | 90 | | | |
| 2 | `leia(C)` | `40` | 90 | 40 | | |
| 3 | `onibus = (N + C - 1) / C` | | 90 | 40 | 3 | |
| 4 | `escreva(onibus, "\n")` | | 90 | 40 | 3 | `3` |

No passo 3: `(90 + 39) / 40 = 129 / 40 = 3`. Exemplo 2: `(80 + 39) / 40 = 119 / 40 = 2`, sem ônibus a mais, porque 80 é múltiplo de 40. Exemplo 3: `(1 + 49) / 50 = 1`. Comentário: somar `C - 1` antes de dividir faz qualquer "sobra" de alunos, por menor que seja, completar mais um ônibus. Sem o truque, `90 / 40 = 2` deixaria 10 alunos em casa.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		inteiro V, m100, m50, m25, m10, m5, m1

		leia(V)

		m100 = V / 100
		V = V % 100
		m50 = V / 50
		V = V % 50
		m25 = V / 25
		V = V % 25
		m10 = V / 10
		V = V % 10
		m5 = V / 5
		m1 = V % 5

		escreva(m100, " ", m50, " ", m25, " ", m10, " ", m5, " ", m1, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Comando | Entrada digitada | V | m100 | m50 | m25 | m10 | m5 | m1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia(V)` | `287` | 287 | | | | | | |
| 2 | `m100 = V / 100` | | 287 | 2 | | | | | |
| 3 | `V = V % 100` | | 87 | 2 | | | | | |
| 4 | `m50 = V / 50` | | 87 | 2 | 1 | | | | |
| 5 | `V = V % 50` | | 37 | 2 | 1 | | | | |
| 6 | `m25 = V / 25` | | 37 | 2 | 1 | 1 | | | |
| 7 | `V = V % 25` | | 12 | 2 | 1 | 1 | | | |
| 8 | `m10 = V / 10` | | 12 | 2 | 1 | 1 | 1 | | |
| 9 | `V = V % 10` | | 2 | 2 | 1 | 1 | 1 | | |
| 10 | `m5 = V / 5` | | 2 | 2 | 1 | 1 | 1 | 0 | |
| 11 | `m1 = V % 5` | | 2 | 2 | 1 | 1 | 1 | 0 | 2 |

Saída: `2 1 1 1 0 2`. Conta de volta: 200 + 50 + 25 + 10 + 0 + 2 = 287. Comentário: em vez de criar uma variável `resto`, a solução reaproveita `V`, que vai diminuindo a cada moeda. Isso só é possível porque o valor original de V não é mais necessário depois. Com o exemplo 2 (99): 0 de 100, 1 de 50 (sobram 49), 1 de 25 (sobram 24), 2 de 10 (sobram 4), 0 de 5 e 4 de 1.
