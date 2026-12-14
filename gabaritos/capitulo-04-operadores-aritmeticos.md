# Gabarito comentado – Capítulo 4 – Operadores aritméticos e expressões

**Para pensar.** A saída é:

```text
3.0
3.5
4.0
1 2
```

| Passo | Comando | Conta feita | r1 | r2 | r3 | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1 = a / b` | `7 / 2 = 3` (inteiros) | 3.0 | | | |
| 2 | `r2 = a / 2.0` | `7 / 2.0 = 3.5` (um real) | 3.0 | 3.5 | | |
| 3 | `r3 = (a + b) / 2` | `9 / 2 = 4` (inteiros) | 3.0 | 3.5 | 4.0 | |
| 4 | três `escreva` | | 3.0 | 3.5 | 4.0 | `3.0`, `3.5`, `4.0` |
| 5 | `escreva(a % b, " ", b % a, "\n")` | `7 % 2 = 1`; `2 % 7 = 2` | 3.0 | 3.5 | 4.0 | `1 2` |

`r1` e `r3` são `real`, mas as contas foram feitas só com inteiros, então a parte decimal se perdeu antes de chegar à variável. E `2 % 7 = 2`: quando o dividendo é menor que o divisor, o quociente é 0 e o resto é o próprio dividendo. Com `r3 = (a + b) / 2.0`, a divisão passa a ser real, e `r3` vale `4.5`.

**Exercício 4.1**

a) `3`
b) `2`
c) `3.4`
d) `0`
e) `5`
f) `0`
g) `8` (primeiro `9 / 2 = 4`, depois `4 * 2 = 8`)
h) `9` (primeiro `9 * 2 = 18`, depois `18 / 2 = 9`). Os itens g e h mostram que, com divisão inteira, a ordem das operações muda o resultado.

**Exercício 4.2**

a) `4 * 2 = 8`; `3 + 8 = 11`.
b) `3 + 4 = 7`; `7 * 2 = 14`.
c) `20 / 4 = 5`; `5 / 5 = 1` (da esquerda para a direita).
d) `4 / 2 = 2`; `20 / 2 = 10`.
e) `10 - 2 = 8`; `8 - 3 = 5`.
f) `2 - 3 = -1`; `10 - (-1) = 11`.

**Exercício 4.3**

a) `pontos += 10`
b) `vidas--` (ou `vidas -= 1`)
c) `saldo -= 25`
d) `nivel++`
e) `bonus *= 3`

**Exercício 4.4**

a) `22`: são textos, e o `+` junta.
b) `4`: são números, e o `+` soma.
c) `2 + 2`: está entre aspas, é só texto.
d) `Soma: 4`: os parênteses fazem a soma primeiro, e depois o 4 é juntado ao texto.

**Exercício 4.5**

```portugol
programa {
	funcao inicio() {
		real nota1 = 6.0, nota2 = 9.0
		real media

		media = (nota1 * 2 + nota2 * 3) / 5

		escreva("Média ponderada: ", media, "\n")
	}
}
```

Conta: `(12.0 + 27.0) / 5 = 39.0 / 5 = 7.8`. Os parênteses são indispensáveis: sem eles, só `nota2 * 3` seria dividido por 5. As multiplicações não precisam de parênteses, porque já têm prioridade sobre a soma.

**Exercício 4.6**

```portugol
programa {
	funcao inicio() {
		const inteiro FATIAS_POR_PIZZA = 8
		inteiro alunos = 30
		inteiro pizzas, sobra

		// (alunos + 7) / 8 arredonda a divisão "para cima"
		pizzas = (alunos + FATIAS_POR_PIZZA - 1) / FATIAS_POR_PIZZA
		sobra = pizzas * FATIAS_POR_PIZZA - alunos

		escreva("Pizzas: ", pizzas, "\n")
		escreva("Fatias que sobram: ", sobra, "\n")
	}
}
```

Saída: `Pizzas: 4` e `Fatias que sobram: 2`. Comentário: `30 / 8 = 3` pizzas completas não bastam (faltariam 6 fatias). Somar `FATIAS_POR_PIZZA - 1` antes de dividir é um truque clássico para arredondar a divisão inteira para cima sem usar decisões: `(30 + 7) / 8 = 37 / 8 = 4`. Se fossem 32 alunos, `(32 + 7) / 8 = 4` também, sem pizza a mais. Uma solução com decisão ("se sobrar alguém, mais uma pizza") também é correta, e você vai saber escrevê-la no capítulo 6.

**Exercício 4.7**

```portugol
programa {
	funcao inicio() {
		real preco = 250.0
		real percentual = 15.0
		real desconto, precoFinal

		desconto = preco * percentual / 100
		precoFinal = preco - desconto

		escreva("Desconto: R$ ", desconto, "\n")
		escreva("Preço final: R$ ", precoFinal, "\n")
	}
}
```

Saída: `Desconto: R$ 37.5` e `Preço final: R$ 212.5`.

**Exercício 4.8**

```portugol
programa {
	funcao inicio() {
		inteiro numero = 472
		inteiro centena, dezena, unidade

		centena = numero / 100
		dezena = numero / 10 % 10
		unidade = numero % 10

		escreva("Centena: ", centena, "\n")
		escreva("Dezena: ", dezena, "\n")
		escreva("Unidade: ", unidade, "\n")
	}
}
```

Comentário: `472 / 10 = 47` e `47 % 10 = 7`. Como `/` e `%` têm a mesma prioridade, `numero / 10 % 10` é feito da esquerda para a direita, exatamente nessa ordem.

**Exercício 4.9**

```portugol
programa {
	funcao inicio() {
		cadeia nome = "Bia"
		inteiro nota = 8
		cadeia disciplina = "Lógica"
		cadeia frase

		frase = nome + " tirou " + nota + " na prova de " + disciplina

		escreva(frase, "\n")
	}
}
```

**Exercício 4.10**

```portugol
programa {
	funcao inicio() {
		inteiro totalDias = 1000
		inteiro anos, semanas, dias, resto

		anos = totalDias / 365
		resto = totalDias % 365
		semanas = resto / 7
		dias = resto % 7

		escreva(anos, " anos, ", semanas, " semanas e ", dias, " dias\n")
	}
}
```

| Passo | Comando | totalDias | anos | resto | semanas | dias |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `inteiro totalDias = 1000` | 1000 | | | | |
| 2 | `anos = totalDias / 365` | 1000 | 2 | | | |
| 3 | `resto = totalDias % 365` | 1000 | 2 | 270 | | |
| 4 | `semanas = resto / 7` | 1000 | 2 | 270 | 38 | |
| 5 | `dias = resto % 7` | 1000 | 2 | 270 | 38 | 4 |

Saída: `2 anos, 38 semanas e 4 dias`. Conta de volta: 2 × 365 + 38 × 7 + 4 = 730 + 266 + 4 = 1000.

**Exercício 4.11** A conta certa é `25 × 9 / 5 + 32 = 45 + 32 = 77`. O programa do Caio fez:

| Passo | Operação feita | Expressão depois do passo |
| --- | --- | --- |
| 0 | (expressão original) | `celsius * (9 / 5) + 32` |
| 1 | `9 / 5 = 1` (parênteses primeiro; divisão entre inteiros) | `25 * 1 + 32` |
| 2 | `25 * 1 = 25` | `25 + 32` |
| 3 | `25 + 32 = 57` | `57` |

O erro está nos parênteses em volta de `9 / 5`: eles obrigam essa divisão a ser feita primeiro, e, como 9 e 5 são inteiros, o resultado é 1 (e não 1.8). A fórmula da matemática está certa; o problema é a divisão inteira. Há duas correções. Tirar os parênteses, `celsius * 9 / 5 + 32`, faz a multiplicação primeiro (`225 / 5 = 45`, divisão exata) e dá 77, mas continua perdendo a parte decimal para temperaturas como 26 °C. A correção mais segura usa reais:

```portugol
programa {
	funcao inicio() {
		real celsius = 25.0
		real fahrenheit
		fahrenheit = celsius * 9.0 / 5.0 + 32.0
		escreva(fahrenheit, "\n")
	}
}
```

Ela mostra `77.0`, e com 26 °C mostraria `78.8`.

**Exercício 4.12** `x` termina valendo 5.

| Passo | Comando | Conta feita | x |
| --- | --- | --- | --- |
| 1 | `inteiro x = 5` | | 5 |
| 2 | `x += x * 2` | `5 + (5 * 2) = 15` | 15 |
| 3 | `x = x % 4 + x / 4` | `15 % 4 = 3`; `15 / 4 = 3`; `3 + 3 = 6` | 6 |
| 4 | `x--` | `6 - 1` | 5 |

No passo 2, `x += x * 2` significa `x = x + (x * 2)`: o lado direito inteiro é calculado antes.

**Exercício 4.13**

```portugol
programa {
	funcao inicio() {
		inteiro numero = 2026
		inteiro d1, d2, d3, d4, soma

		d1 = numero / 1000          // milhar
		d2 = numero / 100 % 10      // centena
		d3 = numero / 10 % 10       // dezena
		d4 = numero % 10            // unidade
		soma = d1 + d2 + d3 + d4

		escreva("Soma dos dígitos de ", numero, ": ", soma, "\n")
	}
}
```

Saída: `Soma dos dígitos de 2026: 10`. Comentário: no capítulo 9, com repetição, você vai fazer isso para números com qualquer quantidade de dígitos.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		// valores do exemplo 1
		inteiro F = 23
		inteiro P = 5
		inteiro pacotes, sobra

		pacotes = F / P
		sobra = F % P

		escreva(pacotes, " ", sobra, "\n")
	}
}
```

| Passo | Comando | F | P | pacotes | sobra | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | declarações | 23 | 5 | | | |
| 2 | `pacotes = F / P` | 23 | 5 | 4 | | |
| 3 | `sobra = F % P` | 23 | 5 | 4 | 3 | |
| 4 | `escreva(pacotes, " ", sobra, "\n")` | 23 | 5 | 4 | 3 | `4 3` |

Exemplo 2: `40 / 8 = 5` e `40 % 8 = 0`. Exemplo 3: `3 / 10 = 0` e `3 % 10 = 3`, o caso em que não dá para montar nenhum pacote. Conta de volta: `pacotes * P + sobra` sempre dá `F`.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		// valor do exemplo 2
		inteiro S = 45296
		inteiro h, m, seg, resto

		h = S / 3600
		resto = S % 3600
		m = resto / 60
		seg = resto % 60

		escreva(h, ":", m, ":", seg, "\n")
	}
}
```

| Passo | Comando | S | h | resto | m | seg | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `inteiro S = 45296` | 45296 | | | | | |
| 2 | `h = S / 3600` | 45296 | 12 | | | | |
| 3 | `resto = S % 3600` | 45296 | 12 | 2096 | | | |
| 4 | `m = resto / 60` | 45296 | 12 | 2096 | 34 | | |
| 5 | `seg = resto % 60` | 45296 | 12 | 2096 | 34 | 56 | |
| 6 | `escreva(...)` | 45296 | 12 | 2096 | 34 | 56 | `12:34:56` |

Conta de volta: 12 × 3600 + 34 × 60 + 56 = 43 200 + 2 040 + 56 = 45 296. Comentário: a restrição "sem zeros à esquerda" foi colocada de propósito. Mostrar `00:00:59` exige decidir se o número é menor que 10, o que você vai aprender no capítulo 6.
