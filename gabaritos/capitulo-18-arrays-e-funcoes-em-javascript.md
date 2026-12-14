# Gabarito comentado – Capítulo 18 – Arrays e funções em JavaScript

**Para pensar.** A saída é `4` e `1`.

| Passo | Comando | a | b | x | y |
| --- | --- | --- | --- | --- | --- |
| 1 | `const a = [1, 2, 3]` | [1, 2, 3] | | | |
| 2 | `const b = a` | [1, 2, 3] | o mesmo array | | |
| 3 | `b.push(4)` | [1, 2, 3, 4] | o mesmo array | | |
| 4 | `let x = 1` | | | 1 | |
| 5 | `let y = x` | | | 1 | 1 (cópia) |
| 6 | `y = y + 1` | | | 1 | 2 |

`b = a` não copia o array: dá um segundo nome ao mesmo array. Já `y = x` copia o número. É a mesma regra das funções: números são copiados, arrays são compartilhados. Para copiar um array de verdade, use `const b = [...a]` (o `...` "espalha" os elementos de `a` dentro de um array novo).

**Exercício 18.1**

a) `const v = [3, 1, 4, 1, 5]`
b) `console.log(v[2])`
c) `for (const x of v) { console.log(x) }`

**Exercício 18.2**

a) 3
b) `undefined`
c) 30
d) `"10-20-30"`

**Exercício 18.3** `const quadrado = (n) => n * n`

**Exercício 18.4** A saída é `2 3 5 0 0`. A primeira chamada acrescenta um 0 e devolve 2; a segunda acrescenta outro e devolve 3. Como o array é compartilhado, `lista` termina com `[5, 0, 0]`.

**Exercício 18.5**

```javascript
const nomes = []
let nome = prompt("Nome (fim para encerrar):")
while (nome !== "fim") {
  nomes.push(nome)
  nome = prompt("Nome (fim para encerrar):")
}

console.log("Total:", nomes.length)
for (let i = nomes.length - 1; i >= 0; i--) {
  console.log(nomes[i])
}
```

Com `Ana`, `Bia`, `Caio` e `fim`, a saída é `Total: 3`, `Caio`, `Bia` e `Ana`.

**Exercício 18.6**

```javascript
function maior(v) {
  let m = v[0]
  for (const x of v) {
    if (x > m) {
      m = x
    }
  }
  return m
}

console.log(maior([7, 2, 9, 4]))
```

A saída é `9`. Comentário: começar com `m = v[0]`, e não com `m = 0`, faz a função funcionar também com números negativos, como no capítulo 12.

**Exercício 18.7**

```javascript
function contar(v, x) {
  let c = 0
  for (const e of v) {
    if (e === x) {
      c++
    }
  }
  return c
}

console.log(contar([3, 1, 4, 1, 5], 1))
```

A saída é `2`.

**Exercício 18.8**

```javascript
const notas = [
  [8, 7, 9],
  [5, 6, 4],
  [10, 9, 8],
]

function mediaLinha(m, i) {
  let soma = 0
  for (const n of m[i]) {
    soma = soma + n
  }
  return soma / m[i].length
}

for (let i = 0; i < notas.length; i++) {
  console.log("Aluno", i + 1, "média", mediaLinha(notas, i))
}
```

A saída é `Aluno 1 média 8`, `Aluno 2 média 5` e `Aluno 3 média 9`. Comentário: `m[i]` é a linha inteira, um array comum, então pode ser percorrido com `for...of`. No Portugol, `m[1]` sozinho era erro.

**Exercício 18.9**

```javascript
function ordenarPar(a, b) {
  if (a > b) {
    return [b, a]
  }
  return [a, b]
}

function ordenarTres(a, b, c) {
  [a, b] = ordenarPar(a, b)
  ;[b, c] = ordenarPar(b, c)
  ;[a, b] = ordenarPar(a, b)
  return [a, b, c]
}

console.log(ordenarTres(9, 2, 5).join(" "))
```

A saída é `2 5 9`. Comentário: é exatamente a sequência de trocas do Problema 3 do capítulo 15; só muda o jeito de "trocar".

**Exercício 18.10**

```javascript
const N = Number(prompt())
const v = []
for (let i = 0; i < N; i++) {
  v.push(Number(prompt()))
}

const invertida = []
for (let i = N - 1; i >= 0; i--) {
  invertida.push(v[i])
}
console.log(invertida.join(" "))
```

Com 4, 10, 20, 30 e 40, a saída é `40 30 20 10`.

**Exercício 18.11**

```javascript
const N = Number(prompt())
const m = Array.from({ length: N }, () => new Array(N).fill(0))
for (let i = 0; i < N; i++) {
  for (let j = 0; j < N; j++) {
    m[i][j] = Number(prompt())
  }
}

let alvo = 0
for (let j = 0; j < N; j++) {
  alvo = alvo + m[0][j]
}

let magico = true
let d1 = 0
let d2 = 0
for (let i = 0; i < N; i++) {
  let somaL = 0
  let somaC = 0
  for (let j = 0; j < N; j++) {
    somaL = somaL + m[i][j]
    somaC = somaC + m[j][i]
  }
  if (somaL !== alvo || somaC !== alvo) {
    magico = false
  }
  d1 = d1 + m[i][i]
  d2 = d2 + m[i][N - 1 - i]
}
if (d1 !== alvo || d2 !== alvo) {
  magico = false
}

console.log(magico ? "S" : "N")
```

Com o exemplo 1 do capítulo 13, a saída é `S`; com o exemplo 2, `N`.

**Exercício 18.12**

```javascript
function ehPrimo(n) {
  if (n < 2) {
    return false
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false
    }
  }
  return true
}

const N = Number(prompt())
let achou = false
for (let p = 2; p + 2 <= N; p++) {
  if (ehPrimo(p) && ehPrimo(p + 2)) {
    console.log(p, p + 2)
    achou = true
  }
}
if (!achou) {
  console.log("nenhum")
}
```

Com 20, a saída é `3 5`, `5 7`, `11 13` e `17 19`; com 4, `nenhum`. Comentário: em JavaScript, um `return` dentro do `for` é permitido e encerra a função na hora, como no Portugol.

**Exercício 18.13** `v = new Array(...)` faz o parâmetro `v` apontar para um array novo; o array de quem chamou não é tocado. É diferente de alterar os elementos do array recebido. Correção:

```javascript
function zerarTudo(v) {
  for (let i = 0; i < v.length; i++) {
    v[i] = 0
  }
}

const notas = [8, 6, 9]
zerarTudo(notas)
console.log(notas.join(" "))
```

A saída é `0 0 0`.

### Treino olímpico

**Problema 1.**

```javascript
const C = Number(prompt())
const V = Number(prompt())
const votos = new Array(C + 1).fill(0)

for (let k = 0; k < V; k++) {
  const voto = Number(prompt())
  if (voto >= 1 && voto <= C) {
    votos[voto]++
  }
}

let vencedor = 1
for (let c = 2; c <= C; c++) {
  if (votos[c] > votos[vencedor]) {
    vencedor = c
  }
}

console.log(vencedor, votos[vencedor])
```

Teste de mesa com o exemplo 1 (C = 3; votos 2, 1, 2, 3, 2, 9, 1):

| Passo | voto | válido? | votos[1] | votos[2] | votos[3] |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | true | 0 | 1 | 0 |
| 2 | 1 | true | 1 | 1 | 0 |
| 3 | 2 | true | 1 | 2 | 0 |
| 4 | 3 | true | 1 | 2 | 1 |
| 5 | 2 | true | 1 | 3 | 1 |
| 6 | 9 | false | 1 | 3 | 1 |
| 7 | 1 | true | 2 | 3 | 1 |

Na busca do vencedor, começa `vencedor = 1` (2 votos); `c = 2` tem 3 > 2, e o vencedor passa a ser 2; `c = 3` tem 1, que não é maior. Saída: `2 3`. Comentário: o array tem `C + 1` posições para que o candidato `c` fique na posição `c`; a posição 0 não é usada. O `>` estrito garante o desempate pelo menor número.

**Problema 2.**

```javascript
const L = Number(prompt())
const C = Number(prompt())
const campo = Array.from({ length: L }, () => new Array(C).fill(0))
for (let i = 0; i < L; i++) {
  for (let j = 0; j < C; j++) {
    campo[i][j] = Number(prompt())
  }
}

function minasVizinhas(i, j) {
  let total = 0
  for (let a = i - 1; a <= i + 1; a++) {
    for (let b = j - 1; b <= j + 1; b++) {
      if (a >= 0 && a < L && b >= 0 && b < C && campo[a][b] === 1) {
        total++
      }
    }
  }
  return total
}

for (let i = 0; i < L; i++) {
  let linha = ""
  for (let j = 0; j < C; j++) {
    if (campo[i][j] === 1) {
      linha = linha + "*"
    } else {
      linha = linha + minasVizinhas(i, j)
    }
  }
  console.log(linha)
}
```

Teste de mesa da linha 1 (i = 1) do exemplo 1, com as minas em (0, 0) e (2, 1):

| Passo | j | campo[1][j] | Vizinhas com mina | Caractere | linha |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | (0, 0) e (2, 1) | `2` | `2` |
| 2 | 1 | 0 | (0, 0) e (2, 1) | `2` | `22` |
| 3 | 2 | 0 | (2, 1) | `1` | `221` |

Saída completa: `*10`, `221` e `1*1`. Comentário: a casa da própria mina nunca é contada, porque só calculamos vizinhas de casas livres. Em `linha + minasVizinhas(i, j)`, o número é convertido em texto pelo `+`, como no capítulo 16; aqui isso é exatamente o que queremos. A condição `a >= 0 && a < L && ...` vem antes de `campo[a][b]`: graças ao curto-circuito, nunca lemos fora da matriz. Sem ela, `campo[-1]` seria `undefined`, e `undefined[0]` daria erro de execução.

**Problema 3.**

```javascript
function mdc(a, b) {
  while (b !== 0) {
    const resto = a % b
    a = b
    b = resto
  }
  return a
}

const A = Number(prompt())
const B = Number(prompt())
console.log(mdc(A, B))
```

Teste de mesa com o exemplo 1 (48 e 18):

| Passo | a | b | b !== 0? | resto = a % b |
| --- | --- | --- | --- | --- |
| 1 | 48 | 18 | true | 12 |
| 2 | 18 | 12 | true | 6 |
| 3 | 12 | 6 | true | 0 |
| 4 | 6 | 0 | false: sai | |

Saída: `6`. Comentário: alterar `a` e `b` dentro da função é seguro, porque eles são cópias de `A` e `B`. O `const resto` é criado de novo a cada volta do `while`, por isso pode ser `const`.
