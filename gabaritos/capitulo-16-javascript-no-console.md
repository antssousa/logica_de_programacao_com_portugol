# Gabarito comentado – Capítulo 16 – A mesma lógica, outra linguagem: JavaScript no console

**Para pensar.** Com `a = "10"` e `b = "4"` (textos):

| Passo | Expressão | Cálculo | Saída |
| --- | --- | --- | --- |
| 1 | `a + b` | concatenação de textos | `104` |
| 2 | `a - b` | `-` não existe para texto: converte os dois e subtrai | `6` |
| 3 | `Number(a) + Number(b)` | soma de números | `14` |
| 4 | `a * 2 + b` | `"10" * 2` = 20 (número); `20 + "4"` = `"204"` (texto!) | `204` |

A linha 4 é a mais traiçoeira: a multiplicação converte para número, mas o `+` seguinte encontra um texto e volta a concatenar. A regra prática: converta logo na leitura e não dependa das conversões automáticas.

**Exercício 16.1**

a) `let idade = 15`
b) `const PI = 3.14`
c) `let pagou = false`
d) `console.log("Idade:", idade)`
e) `idade = Number(prompt("Idade:"))`

**Exercício 16.2**

a) 3.5, number
b) 3, number
c) `"72"`, string
d) 14, number
e) 4.5, number
f) 4, number
g) `NaN`, number (sim, `NaN` é do tipo `number`!)
h) `true`, boolean

**Exercício 16.3**

a) Falta `Number`: com `7`, o resultado é `"71"`. Correção: `Number(prompt("Nota:")) + 1`.
b) Uma `const` não pode mudar: use `let total = 0`.
c) O `console.log` já põe um espaço entre os valores (sairia `Média:  7`, com dois espaços) e já quebra a linha. Correção: `console.log("Média:", media)`.

**Exercício 16.4** `number`, depois `55 string` (o número 5 foi concatenado com o texto `"5"`), depois `11 number` (`"55"` vira 55, e 55 / 5 = 11).

**Exercício 16.5**

```javascript
const celsius = Number(prompt("Temperatura em °C:"))
const fahrenheit = celsius * 9 / 5 + 32
console.log(celsius, "°C =", fahrenheit, "°F")
```

Com 28, a saída é `28 °C = 82.4 °F`.

**Exercício 16.6**

```javascript
const preco = Number(prompt("Preço do lanche:"))
const quantidade = Number(prompt("Quantidade:"))
console.log("Total: R$", preco * quantidade)
```

**Exercício 16.7**

```javascript
const total = Number(prompt("Segundos:"))
const horas = Math.floor(total / 3600)
const minutos = Math.floor((total % 3600) / 60)
const segundos = total % 60
console.log(horas, "h", minutos, "min", segundos, "s")
```

Com 3725, a saída é `1 h 2 min 5 s`. Comentário: em Portugol, `total / 3600` com inteiros já dava 1. Aqui, sem o `Math.floor`, daria 1.0347222222222223.

**Exercício 16.8**

```javascript
const ANO_ATUAL = 2026
const nome = prompt("Nome:")
const nascimento = Number(prompt("Ano de nascimento:"))
console.log(nome + ", você faz " + (ANO_ATUAL - nascimento) + " anos em " + ANO_ATUAL)
```

Com `Bia` e `2010`, a saída é `Bia, você faz 16 anos em 2026`. Comentário: os parênteses em `(ANO_ATUAL - nascimento)` são essenciais. Sem eles, o `+` concatenaria primeiro, e a subtração receberia um texto.

**Exercício 16.9**

```javascript
const n1 = Number(prompt("Nota 1:"))
const n2 = Number(prompt("Nota 2:"))
const n3 = Number(prompt("Nota 3:"))
const media = (n1 + n2 + n3) / 3
console.log("Média:", media.toFixed(1))
```

Com 7, 8 e 8, a saída é `Média: 7.7`.

**Exercício 16.10** `parseInt("08")` dá 8 (o zero à esquerda é ignorado). `Number("")` dá 0: o texto vazio vira zero. `Number(" 7 ")` dá 7: espaços nas pontas são ignorados. `Number(null)` dá 0. Por isso, se o usuário clicar em OK sem digitar (texto vazio) ou em Cancelar (`null`), `Number(prompt(...))` dá 0, e o programa segue como se ele tivesse digitado 0. Para detectar isso, é preciso testar o texto antes de converter, com as decisões do capítulo 17.

**Exercício 16.11**

```javascript
let a = 5
let b = 9
let aux = a
a = b
b = aux
console.log(a, b)
;[a, b] = [b, a]
console.log(a, b)
```

A saída é `9 5` e depois `5 9` (a segunda troca desfaz a primeira).

**Exercício 16.12** Com 6 e 8, o resultado é 6 + 8 / 2 = 6 + 4 = 10, porque a divisão tem prioridade sobre a soma (capítulo 4), em JavaScript também. Correção: `(Number(prompt("N1:")) + Number(prompt("N2:"))) / 2`, que dá 7.

**Exercício 16.13** Resposta pessoal. Em geral, o processamento quase não muda (as contas são escritas do mesmo jeito); a entrada muda mais (`leia` vira `Number(prompt(...))`); a saída muda na forma (`escreva` vira `console.log`), mas não na ideia.

### Treino olímpico

**Problema 1.**

Em Portugol (capítulo 5), a solução era `escreva((N + C - 1) / C, "\n")`, com N e C inteiros. Em JavaScript:

```javascript
const N = Number(prompt())
const C = Number(prompt())
console.log(Math.floor((N + C - 1) / C))
```

Teste de mesa com os três exemplos:

| Passo | Exemplo | N | C | (N + C − 1) / C | Math.floor | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 90 | 40 | 129 / 40 = 3.225 | 3 | `3` |
| 2 | 2 | 80 | 40 | 119 / 40 = 2.975 | 2 | `2` |
| 3 | 3 | 1 | 50 | 50 / 50 = 1 | 1 | `1` |

Comentário: sem o `Math.floor`, a saída do exemplo 1 seria `3.225`, e o juiz consideraria errado. Em JavaScript, há também `Math.ceil(N / C)`, que arredonda para cima diretamente e dispensa o truque do `+ C - 1`.

**Problema 2.**

```javascript
let V = Number(prompt())

const m100 = Math.floor(V / 100)
V = V % 100
const m50 = Math.floor(V / 50)
V = V % 50
const m25 = Math.floor(V / 25)
V = V % 25
const m10 = Math.floor(V / 10)
V = V % 10
const m5 = Math.floor(V / 5)
const m1 = V % 5

console.log(m100, m50, m25, m10, m5, m1)
```

Teste de mesa com o exemplo 1:

| Passo | Comando | V (antes) | Moedas | V (depois) |
| --- | --- | --- | --- | --- |
| 1 | moedas de 100 | 287 | 2 | 87 |
| 2 | moedas de 50 | 87 | 1 | 37 |
| 3 | moedas de 25 | 37 | 1 | 12 |
| 4 | moedas de 10 | 12 | 1 | 2 |
| 5 | moedas de 5 | 2 | 0 | 2 |
| 6 | moedas de 1 | 2 | 2 | – |

Saída: `2 1 1 1 0 2`. Comentário: o `console.log` com vírgulas já separa os seis números por um espaço, exatamente o formato pedido. `V` é `let` porque muda; as quantidades de moedas são `const` porque, depois de calculadas, não mudam mais. A lógica é linha por linha a mesma da solução em Portugol: só a divisão inteira ganhou o `Math.floor`.
