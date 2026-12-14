# Gabarito comentado – Capítulo 17 – Decisões e repetições em JavaScript

**Para pensar.** A saída é `A`, `B` e `C`; o `D` não aparece.

| Passo | Condição | Avaliação | Resultado |
| --- | --- | --- | --- |
| 1 | `x` | um texto não vazio conta como verdadeiro | `A` aparece |
| 2 | `x == false` | o `==` converte os dois para número: `0 == 0` | `B` aparece |
| 3 | `x === "0"` | mesmo tipo e mesmo valor | `C` aparece |
| 4 | `Number(x)` | `Number("0")` é 0, e 0 conta como falso | `D` não aparece |

As linhas A e B juntas mostram o problema do `==`: o mesmo `x` é "verdadeiro" no `if (x)` e "igual a false" no `x == false`. Em JavaScript, valores usados como condição são convertidos: `0`, `""`, `null`, `undefined` e `NaN` contam como falso; todo o resto, como verdadeiro.

**Exercício 17.1**

a) `if (idade >= 18 && possuiCarteira === "S")`
b) `while (!achou)`
c) `for (let i = 10; i >= 0; i -= 2)`
d) `do { n = Number(prompt()) } while (n < 0)`

**Exercício 17.2**

a) true
b) false
c) true
d) true
e) true (`&&` antes de `||`, como no Portugol)
f) false

**Exercício 17.3**

a) 4
b) 0
c) 1

**Exercício 17.4**

```javascript
const turno = prompt("Turno (M/T/N):")

switch (turno) {
  case "M":
  case "m":
    console.log("Entrada às 7:00")
    break
  case "T":
  case "t":
    console.log("Entrada às 13:00")
    break
  case "N":
  case "n":
    console.log("Entrada às 18:30")
    break
  default:
    console.log("Turno inválido")
}
```

Com `t`, a saída é `Entrada às 13:00`. Comentário: em JavaScript não existe tipo `caracter`; uma letra é uma `string` de tamanho 1, escrita com aspas simples ou duplas.

**Exercício 17.5**

```javascript
const compra = Number(prompt("Valor da compra:"))
let aPagar = compra

if (compra > 30) {
  aPagar = compra * 0.9
}

console.log("Valor a pagar: R$", aPagar)
```

Com 40, a saída é `Valor a pagar: R$ 36`.

**Exercício 17.6**

```javascript
const t = Number(prompt("Temperatura:"))

if (t > 30) {
  console.log("Quente")
} else if (t >= 20) {
  console.log("Agradável")
} else {
  console.log("Frio")
}
```

**Exercício 17.7**

```javascript
const FIM = -1
let quantidade = 0
let soma = 0

let media = Number(prompt("Média do aluno (-1 para encerrar):"))
while (media !== FIM) {
  soma = soma + media
  quantidade++
  media = Number(prompt("Média do aluno (-1 para encerrar):"))
}

if (quantidade > 0) {
  console.log("Alunos:", quantidade)
  console.log("Média da turma:", soma / quantidade)
} else {
  console.log("Nenhuma média foi digitada.")
}
```

Com 8, 6, 7 e -1, a saída é `Alunos: 3` e `Média da turma: 7`. Comentário: o padrão "ler antes, processar e ler no fim" do capítulo 9 é exatamente o mesmo.

**Exercício 17.8**

```javascript
const numero = Number(prompt("Tabuada do:"))

for (let i = 1; i <= 10; i++) {
  console.log(numero, "x", i, "=", numero * i)
}
```

**Exercício 17.9**

```javascript
const secreto = Math.floor(Math.random() * 100) + 1
let palpite
let tentativas = 0

do {
  palpite = Number(prompt("Palpite (1 a 100):"))
  tentativas++
  if (palpite < secreto) {
    console.log("Mais alto")
  } else if (palpite > secreto) {
    console.log("Mais baixo")
  }
} while (palpite !== secreto)

console.log("Acertou em", tentativas, "tentativa(s)!")
```

Comentário: `Math.random()` sorteia um real de 0 (inclusive) a 1 (exclusive); multiplicado por 100 e arredondado para baixo, dá de 0 a 99; somando 1, de 1 a 100. É o `u.sorteia(1, 100)` do capítulo 14.

**Exercício 17.10**

```javascript
const A = Number(prompt())
const B = Number(prompt())
const C = Number(prompt())

if (A >= B + C || B >= A + C || C >= A + B) {
  console.log("invalido")
} else if (A === B && B === C) {
  console.log("equilatero")
} else if (A === B || B === C || A === C) {
  console.log("isosceles")
} else {
  console.log("escaleno")
}
```

Com 5, 5 e 8, a saída é `isosceles`.

**Exercício 17.11**

```javascript
const N = Number(prompt())

for (let i = 0; i < N; i++) {
  let linha = ""
  for (let j = 0; j < N; j++) {
    if ((i + j) % 2 === 0) {
      linha = linha + "#"
    } else {
      linha = linha + "."
    }
  }
  console.log(linha)
}
```

Com 3, a saída é `#.#`, `.#.` e `#.#`. Comentário: a variável `linha` é declarada dentro do laço de fora, então começa vazia a cada linha, como o `soma = 0.0` do capítulo 11.

**Exercício 17.12** Em JavaScript, `nota = 10` dentro do `if` é uma atribuição: guarda 10 em `nota` e o valor da expressão é 10, que conta como verdadeiro. Então o `if` sempre entra, e ainda estraga a nota original. O Portugol Studio recusava `se (x = 5)`; o JavaScript aceita em silêncio. Correção: `if (nota === 10)`.

**Exercício 17.13**

```javascript
let resposta

do {
  resposta = prompt("O aluno entregou o trabalho? (S/N)").toUpperCase()
} while (resposta !== "S" && resposta !== "N")

if (resposta === "S") {
  console.log("Trabalho registrado.")
} else {
  console.log("Pendência registrada.")
}
```

Com `x` e depois `s`, a saída é `Trabalho registrado.` Comentário: a condição de inválido usa `&&`, pelo mesmo motivo do capítulo 10 (De Morgan). Se o usuário clicar em Cancelar, `prompt` devolve `null`, e `null.toUpperCase()` dá erro; tratar isso fica como melhoria.

### Treino olímpico

**Problema 1.**

```javascript
const A = Number(prompt())

if ((A % 4 === 0 && A % 100 !== 0) || A % 400 === 0) {
  console.log("S")
} else {
  console.log("N")
}
```

Teste de mesa com os três exemplos:

| Passo | A | A % 4 === 0 | A % 100 !== 0 | A % 400 === 0 | Resultado | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2024 | true | true | false | true | `S` |
| 2 | 1900 | true | false | false | false | `N` |
| 3 | 2000 | true | false | true | true | `S` |

Comentário: compare com o Portugol: `e` → `&&`, `ou` → `||`, `==` → `===`, `!=` → `!==`. A condição tem exatamente a mesma estrutura de parênteses.

**Problema 2.**

```javascript
let N = Number(prompt())
let passos = 0

while (N !== 1) {
  if (N % 2 === 0) {
    N = N / 2
  } else {
    N = 3 * N + 1
  }
  passos++
}

console.log(passos)
```

Teste de mesa com o exemplo 1 (N = 6):

| Passo | N (início) | par? | N (fim) | passos |
| --- | --- | --- | --- | --- |
| 1 | 6 | true | 3 | 1 |
| 2 | 3 | false | 10 | 2 |
| 3 | 10 | true | 5 | 3 |
| 4 | 5 | false | 16 | 4 |
| 5 | 16 | true | 8 | 5 |
| 6 | 8 | true | 4 | 6 |
| 7 | 4 | true | 2 | 7 |
| 8 | 2 | true | 1 | 8 |

Saída: `8`. Comentário: aqui, `N / 2` não precisa de `Math.floor`, porque só é feito quando N é par, e o resultado é exato. `N` é `let` porque muda a cada volta.

**Problema 3.**

```javascript
const N = Number(prompt())
let primo = true

for (let d = 2; d * d <= N; d++) {
  if (N % d === 0) {
    primo = false
  }
}

console.log(primo ? "S" : "N")
```

Teste de mesa com o exemplo 2 (N = 91), mostrando só os divisores testados até o primeiro achado:

| Passo | d | d * d <= 91? | 91 % d | primo |
| --- | --- | --- | --- | --- |
| 1 | 2 | true | 1 | true |
| 2 | 3 | true | 1 | true |
| 3 | 4 | true | 3 | true |
| 4 | 5 | true | 1 | true |
| 5 | 6 | true | 1 | true |
| 6 | 7 | true | 0 | false |
| 7 | 8 a 9 | true | ≠ 0 | false |
| 8 | 10 | false: sai | | false |

Saída: `N`. Comentário: a última linha usa o operador ternário `condição ? valorSeVerdadeiro : valorSeFalso`, um `if/else` em forma de expressão, muito comum em JavaScript. `primo ? "S" : "N"` lê-se "se primo, então S, senão N". O mesmo resultado sai com um `if/else` comum.
