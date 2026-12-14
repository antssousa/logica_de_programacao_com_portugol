# Capítulo 18 – Arrays e funções em JavaScript

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Criar e percorrer arrays em JavaScript com `length`, `push`, `for` e `for...of`.
2. Representar matrizes como arrays de arrays, sem cair na armadilha das linhas compartilhadas.
3. Escrever funções com `function` e com a sintaxe de seta (`=>`), usando `return`.
4. Explicar o que acontece com números e com arrays passados para uma função, e como substituir a passagem por referência do Portugol.

---

## Situação-problema: turma sem tamanho fixo

No capítulo 12, a professora Helena precisou decidir de antemão o tamanho do vetor de notas: `real notas[40]`. Se entrasse um aluno novo, o programa precisaria ser alterado.

O Caio leu a primeira linha do capítulo 18 e se animou:

> — No JavaScript o vetor cresce sozinho? Então eu nunca mais preciso saber quantos alunos tem a turma!

> — Cresce — confirmou a professora. — Mas essa liberdade cobra um preço: o JavaScript também não avisa quando você lê uma posição que não existe. Ele simplesmente devolve `undefined` e segue em frente.

A Bia anotou: "liberdade = mais testes de mesa". Já estava virando um padrão desde o capítulo 16.

---

## 18.1 Arrays

Em JavaScript, o vetor se chama array.

| Portugol | JavaScript |
| --- | --- |
| `real notas[4]` | `const notas = []` ou `new Array(4).fill(0)` |
| `inteiro v[3] = {10, 20, 30}` | `const v = [10, 20, 30]` |
| `v[0]` | `v[0]` (o índice também começa em 0) |
| `u.numero_elementos(v)` | `v.length` |
| (não existe) | `v.push(x)`: acrescenta `x` no fim |

Diferenças importantes:

- O array não tem tamanho fixo. `push` acrescenta um elemento no fim, e `length` cresce junto.
- O array não tem tipo fixo. `[7, "Bia", true]` é permitido, mas é má ideia: guarde sempre o mesmo tipo de dado num array.
- Ler uma posição que não existe não dá erro: devolve `undefined`. No Portugol, era erro de execução.
- `console.log(v)` mostra o array inteiro (no Portugol, `escreva(v)` era erro). Para mostrar os elementos separados por espaço, use `v.join(" ")`.

> **Atenção:** um array declarado com `const` pode ter o conteúdo alterado (`push`, `v[0] = 5`). O `const` só impede que a variável passe a apontar para outro array (`v = [1, 2]` dá erro).

**Exemplo 18.1 – Notas da turma, sem saber o tamanho**

```javascript
const notas = []

let nota = Number(prompt("Nota (-1 para encerrar):"))
while (nota !== -1) {
  notas.push(nota)
  nota = Number(prompt("Nota (-1 para encerrar):"))
}

let soma = 0
for (let i = 0; i < notas.length; i++) {
  soma = soma + notas[i]
}
const media = soma / notas.length

console.log("Notas:", notas.join(" "))
console.log("Média:", media)

let acima = 0
for (const n of notas) {
  if (n > media) {
    acima++
  }
}
console.log("Acima da média:", acima)
```

Com as entradas `8`, `5`, `9`, `6` e `-1`:

```saida
Notas: 8 5 9 6
Média: 7
Acima da média: 2
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const notas = []` | Cria um array vazio: `notas.length` é 0. |
| `notas.push(nota)` | Acrescenta a nota no fim. Na primeira vez, ela vai para a posição 0; na segunda, para a 1; e assim por diante. |
| `i < notas.length` | O laço vai até o tamanho atual do array, seja ele qual for. |
| `notas.join(" ")` | Junta os elementos num texto, com `" "` entre eles. |
| `for (const n of notas)` | O for...of percorre os valores do array, sem índice. A cada volta, `n` recebe o próximo elemento. Pode ser `const`, porque cada volta cria um `n` novo. |

> **Dica:** use `for...of` quando você só precisa dos valores (somar, contar, procurar). Use o `for` com índice quando precisa saber a posição (o maior está em qual índice?) ou quando vai alterar o array.

---

## 18.2 Matrizes: arrays de arrays

O JavaScript não tem matriz própria. Uma matriz é um array cujos elementos são arrays: cada elemento é uma linha.

```javascript
const m = [
  [2, 7, 6],
  [9, 5, 1],
  [4, 3, 8],
]

console.log(m[1][2])
console.log(m.length, "linhas e", m[0].length, "colunas")

for (let i = 0; i < m.length; i++) {
  console.log(m[i].join(" "))
}
```

```saida
1
3 linhas e 3 colunas
2 7 6
9 5 1
4 3 8
```

| Portugol | JavaScript |
| --- | --- |
| `m[1][2]` | `m[1][2]` (igual) |
| `u.numero_linhas(m)` | `m.length` |
| `u.numero_colunas(m)` | `m[0].length` |
| `inteiro m[3][4]` (tudo 0) | `Array.from({ length: 3 }, () => new Array(4).fill(0))` |

A última linha da tabela merece explicação. `new Array(4).fill(0)` cria uma linha `[0, 0, 0, 0]`. `Array.from({ length: 3 }, ...)` cria um array de 3 posições, chamando a função de seta (seção 18.3) uma vez para cada posição. Cada chamada cria uma linha nova.

A forma "óbvia" está errada, e o Caio caiu nela:

```javascript
const linha = new Array(3).fill(0)
const m = new Array(2).fill(linha)

m[0][0] = 9
console.log(m[0].join(" "))
console.log(m[1].join(" "))
```

```saida
9 0 0
9 0 0
```

O Caio alterou só a linha 0, mas a linha 1 mudou junto! O `fill(linha)` não copiou a linha: colocou o mesmo array nas duas posições. É o mesmo efeito do Teste 2, mais adiante.

---

## 18.3 Funções

| Portugol | JavaScript |
| --- | --- |
| `funcao real media(real a, real b) {`<br>`  retorne (a + b) / 2`<br>`}` | `function media(a, b) {`<br>`  return (a + b) / 2`<br>`}` |
| `funcao vazio mostrar(cadeia s) { ... }` | `function mostrar(s) { ... }` |
| tipo de retorno e dos parâmetros | não se escreve |

Uma função que não executa `return` devolve `undefined`. Não há erro de compilação para isso, nem para um número errado de argumentos: um argumento que falta chega como `undefined`; um argumento a mais é ignorado.

### Funções de seta

O JavaScript tem uma segunda forma de escrever funções, muito usada:

```javascript
const media = (a, b) => (a + b) / 2
```

Lê-se "`media` é a função que recebe `a` e `b` e devolve `(a + b) / 2`". Quando o corpo é uma única expressão, o `return` e as chaves podem ser omitidos. Com várias linhas, use chaves e `return`:

```javascript
const situacao = (m) => {
  if (m >= 7) {
    return "Aprovado"
  }
  return "Recuperação"
}
```

Neste livro, use `function` para as funções do programa e a seta para funções curtas passadas a outras funções, como no `Array.from` da seção 18.2.

**Exemplo 18.2 – Funções do boletim**

```javascript
function media(n1, n2, n3) {
  return (n1 + n2 + n3) / 3
}

function situacao(m) {
  if (m >= 7) {
    return "Aprovado"
  } else if (m >= 5) {
    return "Recuperação"
  }
  return "Reprovado"
}

const arredondar1 = (x) => Math.round(x * 10) / 10

const m = media(8, 6.5, 9)
console.log("Média:", arredondar1(m))
console.log("Situação:", situacao(m))
```

```saida
Média: 7.8
Situação: Aprovado
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `function media(n1, n2, n3)` | Sem tipos: nem `real` antes do nome, nem nos parâmetros. |
| `return (n1 + n2 + n3) / 3` | Igual ao `retorne`. |
| `return "Reprovado"` | Depois de dois `return` dentro de `if`, este só é alcançado quando nenhum dos anteriores executou. |
| `const arredondar1 = (x) => ...` | Função de seta. `Math.round` arredonda para o inteiro mais próximo; multiplicar por 10 antes e dividir depois mantém uma casa decimal, como o `mat.arredondar(x, 1)` do capítulo 14. |

### O que a função recebe

No Portugol, o `&` (capítulo 15) permitia que a função alterasse a variável de quem chamou. Em JavaScript não existe `&`. As regras são:

- **Números, textos e lógicos** são passados por valor: a função recebe uma cópia. Alterar o parâmetro não muda nada fora.
- **Arrays** (e matrizes) são compartilhados: a função recebe o mesmo array. Alterar um elemento (`v[0] = 5`, `v.push(...)`) altera o array de quem chamou. É como o vetor do Portugol, que sempre era passado por referência.

E a função `trocar(&a, &b)` do capítulo 15? Em JavaScript, a função devolve os valores novos, e quem chamou os guarda:

```javascript
function ordenarPar(a, b) {
  if (a > b) {
    return [b, a]
  }
  return [a, b]
}

let x = 9
let y = 2
;[x, y] = ordenarPar(x, y)
console.log(x, y)
```

A saída é `2 9`. A linha `[x, y] = ordenarPar(x, y)` é uma atribuição por desestruturação: o primeiro elemento do array devolvido vai para `x`, o segundo para `y`. Com ela, até a troca simples fica em uma linha: `[x, y] = [y, x]`.

Repare no `;` no começo da linha. É o único caso deste livro em que ele aparece, e o motivo foi visto no capítulo 16: sem ele, o JavaScript emendaria `let y = 2` com o `[` da linha de baixo.

> **Curiosidade:** o `push`, o `join` e o `length` são escritos depois de um ponto, colados no array. Eles "pertencem" ao array: são chamados de métodos e propriedades. É a porta de entrada da orientação a objetos, assunto para um próximo livro. Você já usou um método no capítulo 17: `resposta.toUpperCase()`.

---

## Testes de mesa

### Teste 1 – push e length (Exemplo 18.1)

Entradas: `8`, `5`, `9`, `6`, `-1`.

| Passo | nota lida | nota !== -1? | Ação | notas | notas.length |
| --- | --- | --- | --- | --- | --- |
| 1 | 8 | true | `push(8)` | [8] | 1 |
| 2 | 5 | true | `push(5)` | [8, 5] | 2 |
| 3 | 9 | true | `push(9)` | [8, 5, 9] | 3 |
| 4 | 6 | true | `push(6)` | [8, 5, 9, 6] | 4 |
| 5 | -1 | false: sai | | [8, 5, 9, 6] | 4 |

Depois, a soma é 28 e a média, 28 / 4 = 7. No `for...of`, `n` vale 8, 5, 9 e 6; só 8 e 9 são maiores que 7, e a saída é `Acima da média: 2`.

### Teste 2 – Número copiado, array compartilhado

```javascript
function zerar(n, v) {
  n = 0
  v[0] = 0
}

let total = 50
const notas = [8, 6]
zerar(total, notas)
console.log(total, notas.join(" "))
```

| Passo | Comando | total | notas | n (na função) | v (na função) |
| --- | --- | --- | --- | --- | --- |
| 1 | `let total = 50` | 50 | | | |
| 2 | `const notas = [8, 6]` | 50 | [8, 6] | | |
| 3 | chamada `zerar(total, notas)` | 50 | [8, 6] | 50 (cópia) | o mesmo [8, 6] |
| 4 | `n = 0` | 50 | [8, 6] | 0 | o mesmo [8, 6] |
| 5 | `v[0] = 0` | 50 | [0, 6] | 0 | o mesmo [0, 6] |
| 6 | fim da função | 50 | [0, 6] | (some) | (some) |

Saída: `50 0 6`. A cópia `n` foi zerada e jogada fora; o array foi alterado de verdade, porque `v` e `notas` são dois nomes para o mesmo array.

![Figura 18.1 – O número é copiado para a função; o array não: notas e v apontam para o mesmo.](figuras/cap18-copia-e-compartilhado.svg)

---

## Erros comuns

**1. Ler fora do array e não perceber.**
`for (let i = 0; i <= v.length; i++)` faz uma volta a mais, e `v[v.length]` é `undefined`. Somado a um número, dá `NaN`, e o resultado inteiro vira `NaN`.
**Como corrigir:** `i < v.length`, ou `for...of`.

**2. Mostrar o array com console.log esperando o formato da saída.**
`console.log(v)` mostra `[ 40, 30, 20, 10 ]`, com colchetes e vírgulas. Num problema de olimpíada, isso é resposta errada.
**Como corrigir:** `console.log(v.join(" "))`.

**3. Criar a matriz com fill de uma linha.**
As linhas ficam compartilhadas (seção 18.2).
**Como corrigir:** `Array.from({ length: L }, () => new Array(C).fill(0))`.

**4. Esperar que a função altere um número.**
`function dobrar(x) { x = x * 2 }` não muda a variável de quem chamou.
**Como corrigir:** `return x * 2` e, na chamada, `n = dobrar(n)`.

**5. Esquecer o return.**
`function media(a, b) { (a + b) / 2 }` devolve `undefined`. Não há erro.
**Como corrigir:** escreva o `return`. Na função de seta com chaves, o `return` também é obrigatório.

**6. Esquecer os parênteses na chamada.**
`console.log(media)` mostra a própria função (`[Function: media]`), não o resultado.
**Como corrigir:** `media(8, 6)`.

**7. Colocar chaves na seta de uma linha sem return.**
`const dobro = (x) => { x * 2 }` devolve `undefined`.
**Como corrigir:** `(x) => x * 2`, sem chaves, ou `(x) => { return x * 2 }`.

**8. Usar for...in em vez de for...of.**
`for (const n in notas)` percorre os índices, e como texto (`"0"`, `"1"`...).
**Como corrigir:** para valores, `for...of`.

---

## Para pensar

O que o programa abaixo mostra? Por quê?

```javascript
const a = [1, 2, 3]
const b = a
b.push(4)
console.log(a.length)

let x = 1
let y = x
y = y + 1
console.log(x)
```

---

## Exercícios sugeridos

### Fixação

**Exercício 18.1** Traduza para JavaScript:

a) `inteiro v[5] = {3, 1, 4, 1, 5}`
b) `escreva(v[2])`
c) o laço que mostra todos os elementos de `v`, um por linha.

**Exercício 18.2** Diga o valor de cada expressão, com `const v = [10, 20, 30]`:

a) `v.length`
b) `v[3]`
c) `v[v.length - 1]`
d) `v.join("-")`

**Exercício 18.3** Reescreva como função de seta: `function quadrado(n) { return n * n }`.

**Exercício 18.4** Qual é a saída?

```javascript
function f(v) {
  v.push(0)
  return v.length
}

const lista = [5]
console.log(f(lista), f(lista), lista.join(" "))
```

### Aplicação

**Exercício 18.5** Leia nomes até o usuário digitar `fim` e mostre quantos nomes foram digitados e, depois, todos os nomes em ordem inversa.

**Exercício 18.6** Escreva a função `maior(v)`, que devolve o maior elemento de um array de números, e teste-a com `[7, 2, 9, 4]`.

**Exercício 18.7** Escreva a função `contar(v, x)`, que devolve quantas vezes `x` aparece em `v`.

**Exercício 18.8** Crie a matriz 3 × 3 de notas (3 alunos, 3 provas) já preenchida e mostre a média de cada aluno, com uma função `mediaLinha(m, i)`.

**Exercício 18.9** Escreva a função `ordenarTres(a, b, c)`, que devolve um array com os três números em ordem crescente, usando a ideia de `ordenarPar`. Teste com 9, 2 e 5.

### Desafio

**Exercício 18.10** Traduza para JavaScript o problema *Lista invertida* do capítulo 12.

**Exercício 18.11** Traduza para JavaScript o problema *Quadrado mágico* do capítulo 13.

**Exercício 18.12** Escreva a função `ehPrimo(n)` e use-a para resolver em JavaScript o problema *Primos gêmeos* do capítulo 15.

**Exercício 18.13** O Caio escreveu a função abaixo para zerar um array, mas o array continua igual. Explique por quê e corrija.

```javascript
function zerarTudo(v) {
  v = new Array(v.length).fill(0)
}
```

---

## Treino olímpico

Três problemas já resolvidos em Portugol, agora em JavaScript. Os enunciados completos estão nos capítulos de origem.

### Problema 1 – Eleição do grêmio (capítulo 12)

- **Tarefa:** dizer quem venceu a eleição e com quantos votos; votos fora de 1 a C são nulos.
- **Entrada:** C, depois V, depois V linhas com um voto cada.
- **Saída:** uma linha com o vencedor e seus votos, separados por um espaço. Empate: vence o de menor número.
- **Restrições:** 1 ≤ C ≤ 10; 1 ≤ V ≤ 1000; pelo menos um voto válido.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`7`<br>`2`<br>`1`<br>`2`<br>`3`<br>`2`<br>`9`<br>`1` | `2 3` |
| 2 | `2`<br>`4`<br>`2`<br>`1`<br>`1`<br>`2` | `1 2` |

### Problema 2 – Campo minado (capítulo 13)

- **Tarefa:** mostrar o tabuleiro com `*` nas minas e, nas casas livres, o número de minas vizinhas.
- **Entrada:** L, depois C, depois L × C linhas com 1 (mina) ou 0 (livre), linha por linha.
- **Saída:** L linhas com C caracteres, sem espaços.
- **Restrições:** 1 ≤ L, C ≤ 20.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`3`<br>`1`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`1`<br>`0` | `*10`<br>`221`<br>`1*1` |
| 2 | `1`<br>`4`<br>`0`<br>`1`<br>`1`<br>`0` | `1**1` |

### Problema 3 – MDC de Euclides (capítulo 15)

- **Tarefa:** calcular o MDC de A e B com o algoritmo de Euclides, numa função `mdc(a, b)`.
- **Entrada:** duas linhas, com A e B.
- **Saída:** uma linha com o MDC.
- **Restrições:** 1 ≤ A, B ≤ 1000000000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `48`<br>`18` | `6` |
| 2 | `17`<br>`5` | `1` |
| 3 | `100`<br>`100` | `100` |

---

## Resumo do capítulo

- Array: `[]`, `v[i]`, `v.length`, `v.push(x)`, `v.join(" ")`. Não tem tamanho nem tipo fixo, e ler fora dele devolve `undefined`, sem erro.
- `for...of` percorre os valores; o `for` com índice, as posições.
- Matriz é array de arrays: `m[i][j]`, `m.length`, `m[0].length`. Crie com `Array.from`, nunca com `fill` de uma mesma linha.
- Funções: `function nome(params) { return ... }` ou `const nome = (params) => expressão`. Sem tipos; sem `return`, devolvem `undefined`.
- Números, textos e lógicos são copiados para a função; arrays são compartilhados. Não existe `&`: para "devolver várias variáveis", devolva um array e use `[x, y] = ...`.
