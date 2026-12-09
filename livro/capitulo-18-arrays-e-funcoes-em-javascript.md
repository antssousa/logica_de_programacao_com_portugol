# Capítulo 18 – Arrays e funções em JavaScript

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Criar** e percorrer arrays em JavaScript com `length`, `push`, `for` e `for...of`.
2. **Representar** matrizes como arrays de arrays, sem cair na armadilha das linhas compartilhadas.
3. **Escrever** funções com `function` e com a sintaxe de seta (`=>`), usando `return`.
4. **Explicar** o que acontece com números e com arrays passados para uma função, e como substituir a passagem por referência do Portugol.

---

## Situação-problema: a turma que não tem tamanho fixo

No capítulo 12, a professora Helena precisou decidir de antemão o tamanho do vetor de notas: `real notas[40]`. Se entrasse um aluno novo, o programa precisaria ser alterado.

O Caio leu a primeira linha do capítulo 18 e se animou:

> — No JavaScript o vetor cresce sozinho? Então eu nunca mais preciso saber quantos alunos tem a turma!

> — Cresce — confirmou a professora. — Mas essa liberdade cobra um preço: o JavaScript também não avisa quando você lê uma posição que não existe. Ele simplesmente devolve `undefined` e segue em frente.

A Bia anotou: "liberdade = mais testes de mesa". Já estava virando um padrão desde o capítulo 16.

---

## 18.1 Arrays

Em JavaScript, o vetor se chama **array**.

| Portugol | JavaScript |
| --- | --- |
| `real notas[4]` | `const notas = [];` ou `new Array(4).fill(0)` |
| `inteiro v[3] = {10, 20, 30}` | `const v = [10, 20, 30];` |
| `v[0]` | `v[0]` (o índice também começa em 0) |
| `u.numero_elementos(v)` | `v.length` |
| (não existe) | `v.push(x)`: acrescenta `x` no fim |

Diferenças importantes:

- O array **não tem tamanho fixo**. `push` acrescenta um elemento no fim, e `length` cresce junto.
- O array **não tem tipo fixo**. `[7, "Bia", true]` é permitido, mas é má ideia: guarde sempre o mesmo tipo de dado num array.
- Ler uma posição que não existe **não dá erro**: devolve `undefined`. No Portugol, era erro de execução.
- `console.log(v)` **mostra o array inteiro** (no Portugol, `escreva(v)` era erro). Para mostrar os elementos separados por espaço, use `v.join(" ")`.

> **Atenção:** um array declarado com `const` pode ter o **conteúdo** alterado (`push`, `v[0] = 5`). O `const` só impede que a variável passe a apontar para **outro** array (`v = [1, 2]` dá erro).

**Exemplo 18.1 – Notas da turma, sem saber o tamanho**

```javascript
const notas = [];

let nota = Number(prompt("Nota (-1 para encerrar):"));
while (nota !== -1) {
  notas.push(nota);
  nota = Number(prompt("Nota (-1 para encerrar):"));
}

let soma = 0;
for (let i = 0; i < notas.length; i++) {
  soma = soma + notas[i];
}
const media = soma / notas.length;

console.log("Notas:", notas.join(" "));
console.log("Média:", media);

let acima = 0;
for (const n of notas) {
  if (n > media) {
    acima++;
  }
}
console.log("Acima da média:", acima);
```

Com as entradas `8`, `5`, `9`, `6` e `-1`:

```text
Notas: 8 5 9 6
Média: 7
Acima da média: 2
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const notas = [];` | Cria um array **vazio**: `notas.length` é 0. |
| `notas.push(nota);` | Acrescenta a nota no fim. Na primeira vez, ela vai para a posição 0; na segunda, para a 1; e assim por diante. |
| `i < notas.length` | O laço vai até o tamanho atual do array, seja ele qual for. |
| `notas.join(" ")` | Junta os elementos num texto, com `" "` entre eles. |
| `for (const n of notas)` | O **for...of** percorre os **valores** do array, sem índice. A cada volta, `n` recebe o próximo elemento. Pode ser `const`, porque cada volta cria um `n` novo. |

> **Dica:** use `for...of` quando você só precisa dos valores (somar, contar, procurar). Use o `for` com índice quando precisa saber a **posição** (o maior está em qual índice?) ou quando vai **alterar** o array.

---

## 18.2 Matrizes: arrays de arrays

O JavaScript não tem matriz própria. Uma matriz é um **array cujos elementos são arrays**: cada elemento é uma linha.

```javascript
const m = [
  [2, 7, 6],
  [9, 5, 1],
  [4, 3, 8],
];

console.log(m[1][2]);
console.log(m.length, "linhas e", m[0].length, "colunas");

for (let i = 0; i < m.length; i++) {
  console.log(m[i].join(" "));
}
```

Saída:

```text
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

A última linha da tabela merece explicação. `new Array(4).fill(0)` cria uma linha `[0, 0, 0, 0]`. `Array.from({ length: 3 }, ...)` cria um array de 3 posições, chamando a função de seta (seção 18.3) uma vez para **cada** posição. Cada chamada cria uma linha **nova**.

A forma "óbvia" está errada, e o Caio caiu nela:

```javascript
const linha = new Array(3).fill(0);
const m = new Array(2).fill(linha);

m[0][0] = 9;
console.log(m[0].join(" "));
console.log(m[1].join(" "));
```

Saída:

```text
9 0 0
9 0 0
```

O Caio alterou só a linha 0, mas a linha 1 mudou junto! O `fill(linha)` não copiou a linha: colocou **o mesmo array** nas duas posições. É o mesmo efeito do Teste 2, mais adiante.

---

## 18.3 Funções

| Portugol | JavaScript |
| --- | --- |
| `funcao real media(real a, real b) { retorne (a + b) / 2 }` | `function media(a, b) { return (a + b) / 2; }` |
| `funcao vazio mostrar(cadeia s) { ... }` | `function mostrar(s) { ... }` |
| tipo de retorno e dos parâmetros | **não se escreve** |

Uma função que não executa `return` devolve `undefined`. Não há erro de compilação para isso, nem para um número errado de argumentos: um argumento que falta chega como `undefined`; um argumento a mais é ignorado.

### Funções de seta

O JavaScript tem uma segunda forma de escrever funções, muito usada:

```javascript
const media = (a, b) => (a + b) / 2;
```

Lê-se "`media` é a função que recebe `a` e `b` e devolve `(a + b) / 2`". Quando o corpo é uma única expressão, o `return` e as chaves podem ser omitidos. Com várias linhas, use chaves e `return`:

```javascript
const situacao = (m) => {
  if (m >= 7) {
    return "Aprovado";
  }
  return "Recuperação";
};
```

Neste livro, use `function` para as funções do programa e a seta para funções curtas passadas a outras funções, como no `Array.from` da seção 18.2.

**Exemplo 18.2 – Funções do boletim**

```javascript
function media(n1, n2, n3) {
  return (n1 + n2 + n3) / 3;
}

function situacao(m) {
  if (m >= 7) {
    return "Aprovado";
  } else if (m >= 5) {
    return "Recuperação";
  }
  return "Reprovado";
}

const arredondar1 = (x) => Math.round(x * 10) / 10;

const m = media(8, 6.5, 9);
console.log("Média:", arredondar1(m));
console.log("Situação:", situacao(m));
```

Saída:

```text
Média: 7.8
Situação: Aprovado
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `function media(n1, n2, n3)` | Sem tipos: nem `real` antes do nome, nem nos parâmetros. |
| `return (n1 + n2 + n3) / 3;` | Igual ao `retorne`. |
| `return "Reprovado";` | Depois de dois `return` dentro de `if`, este só é alcançado quando nenhum dos anteriores executou. |
| `const arredondar1 = (x) => ...` | Função de seta. `Math.round` arredonda para o inteiro mais próximo; multiplicar por 10 antes e dividir depois mantém uma casa decimal, como o `mat.arredondar(x, 1)` do capítulo 14. |

### O que a função recebe

No Portugol, o `&` (capítulo 15) permitia que a função alterasse a variável de quem chamou. Em JavaScript **não existe `&`**. As regras são:

- **Números, textos e lógicos** são passados **por valor**: a função recebe uma cópia. Alterar o parâmetro não muda nada fora.
- **Arrays** (e matrizes) são **compartilhados**: a função recebe o **mesmo** array. Alterar um elemento (`v[0] = 5`, `v.push(...)`) altera o array de quem chamou. É como o vetor do Portugol, que sempre era passado por referência.

E a função `trocar(&a, &b)` do capítulo 15? Em JavaScript, a função devolve os valores novos, e quem chamou os guarda:

```javascript
function ordenarPar(a, b) {
  if (a > b) {
    return [b, a];
  }
  return [a, b];
}

let x = 9;
let y = 2;
[x, y] = ordenarPar(x, y);
console.log(x, y);
```

A saída é `2 9`. A linha `[x, y] = ordenarPar(x, y);` é uma **atribuição por desestruturação**: o primeiro elemento do array devolvido vai para `x`, o segundo para `y`. Com ela, até a troca simples fica em uma linha: `[x, y] = [y, x];`.

> **Curiosidade:** o `push`, o `join` e o `length` são escritos depois de um ponto, colados no array. Eles "pertencem" ao array: são chamados de **métodos** e **propriedades**. É a porta de entrada da orientação a objetos, assunto para um próximo livro. Você já usou um método no capítulo 17: `resposta.toUpperCase()`.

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
  n = 0;
  v[0] = 0;
}

let total = 50;
const notas = [8, 6];
zerar(total, notas);
console.log(total, notas.join(" "));
```

| Passo | Comando | total | notas | n (na função) | v (na função) |
| --- | --- | --- | --- | --- | --- |
| 1 | `let total = 50;` | 50 | | | |
| 2 | `const notas = [8, 6];` | 50 | [8, 6] | | |
| 3 | chamada `zerar(total, notas)` | 50 | [8, 6] | 50 (cópia) | o **mesmo** [8, 6] |
| 4 | `n = 0;` | 50 | [8, 6] | 0 | o mesmo [8, 6] |
| 5 | `v[0] = 0;` | 50 | [0, 6] | 0 | o mesmo [0, 6] |
| 6 | fim da função | 50 | [0, 6] | (some) | (some) |

Saída: `50 0 6`. A cópia `n` foi zerada e jogada fora; o array foi alterado de verdade, porque `v` e `notas` são dois nomes para o mesmo array.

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
`function dobrar(x) { x = x * 2; }` não muda a variável de quem chamou.
**Como corrigir:** `return x * 2;` e, na chamada, `n = dobrar(n);`.

**5. Esquecer o return.**
`function media(a, b) { (a + b) / 2; }` devolve `undefined`. Não há erro.
**Como corrigir:** escreva o `return`. Na função de seta com chaves, o `return` também é obrigatório.

**6. Esquecer os parênteses na chamada.**
`console.log(media)` mostra a própria função (`[Function: media]`), não o resultado.
**Como corrigir:** `media(8, 6)`.

**7. Colocar chaves na seta de uma linha sem return.**
`const dobro = (x) => { x * 2 };` devolve `undefined`.
**Como corrigir:** `(x) => x * 2`, sem chaves, ou `(x) => { return x * 2; }`.

**8. Usar for...in em vez de for...of.**
`for (const n in notas)` percorre os **índices**, e como texto (`"0"`, `"1"`...).
**Como corrigir:** para valores, `for...of`.

---

## Para pensar

O que o programa abaixo mostra? Por quê?

```javascript
const a = [1, 2, 3];
const b = a;
b.push(4);
console.log(a.length);

let x = 1;
let y = x;
y = y + 1;
console.log(x);
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Traduza para JavaScript: a) `inteiro v[5] = {3, 1, 4, 1, 5}` b) `escreva(v[2])` c) o laço que mostra todos os elementos de `v`, um por linha.

**2.** Diga o valor de cada expressão, com `const v = [10, 20, 30];`: a) `v.length` b) `v[3]` c) `v[v.length - 1]` d) `v.join("-")`

**3.** Reescreva como função de seta: `function quadrado(n) { return n * n; }`.

**4.** Qual é a saída?

```javascript
function f(v) {
  v.push(0);
  return v.length;
}

const lista = [5];
console.log(f(lista), f(lista), lista.join(" "));
```

### Aplicação

**5.** Leia nomes até o usuário digitar `fim` e mostre quantos nomes foram digitados e, depois, todos os nomes em ordem inversa.

**6.** Escreva a função `maior(v)`, que devolve o maior elemento de um array de números, e teste-a com `[7, 2, 9, 4]`.

**7.** Escreva a função `contar(v, x)`, que devolve quantas vezes `x` aparece em `v`.

**8.** Crie a matriz 3 × 3 de notas (3 alunos, 3 provas) já preenchida e mostre a média de cada aluno, com uma função `mediaLinha(m, i)`.

**9.** Escreva a função `ordenarTres(a, b, c)`, que devolve um array com os três números em ordem crescente, usando a ideia de `ordenarPar`. Teste com 9, 2 e 5.

### Desafio

**10.** Traduza para JavaScript o problema *Lista invertida* do capítulo 12.

**11.** Traduza para JavaScript o problema *Quadrado mágico* do capítulo 13.

**12.** Escreva a função `ehPrimo(n)` e use-a para resolver em JavaScript o problema *Primos gêmeos* do capítulo 15.

**13.** O Caio escreveu a função abaixo para zerar um array, mas o array continua igual. Explique por quê e corrija.

```javascript
function zerarTudo(v) {
  v = new Array(v.length).fill(0);
}
```

---

## Problemas estilo olimpíada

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

### Problema 3 – MDC pelo algoritmo de Euclides (capítulo 15)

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
- Funções: `function nome(params) { return ...; }` ou `const nome = (params) => expressão;`. Sem tipos; sem `return`, devolvem `undefined`.
- Números, textos e lógicos são copiados para a função; arrays são compartilhados. Não existe `&`: para "devolver várias variáveis", devolva um array e use `[x, y] = ...`.

---

## Gabarito comentado

**Para pensar.** A saída é `4` e `1`.

| Passo | Comando | a | b | x | y |
| --- | --- | --- | --- | --- | --- |
| 1 | `const a = [1, 2, 3];` | [1, 2, 3] | | | |
| 2 | `const b = a;` | [1, 2, 3] | o mesmo array | | |
| 3 | `b.push(4);` | [1, 2, 3, 4] | o mesmo array | | |
| 4 | `let x = 1;` | | | 1 | |
| 5 | `let y = x;` | | | 1 | 1 (cópia) |
| 6 | `y = y + 1;` | | | 1 | 2 |

`b = a` não copia o array: dá um segundo nome ao mesmo array. Já `y = x` copia o número. É a mesma regra das funções: números são copiados, arrays são compartilhados. Para copiar um array de verdade, use `const b = [...a];` (o `...` "espalha" os elementos de `a` dentro de um array novo).

**1.** a) `const v = [3, 1, 4, 1, 5];` b) `console.log(v[2]);` c) `for (const x of v) { console.log(x); }`

**2.** a) 3 b) `undefined` c) 30 d) `"10-20-30"`

**3.** `const quadrado = (n) => n * n;`

**4.** A saída é `2 3 5 0 0`. A primeira chamada acrescenta um 0 e devolve 2; a segunda acrescenta outro e devolve 3. Como o array é compartilhado, `lista` termina com `[5, 0, 0]`.

**5.**

```javascript
const nomes = [];
let nome = prompt("Nome (fim para encerrar):");
while (nome !== "fim") {
  nomes.push(nome);
  nome = prompt("Nome (fim para encerrar):");
}

console.log("Total:", nomes.length);
for (let i = nomes.length - 1; i >= 0; i--) {
  console.log(nomes[i]);
}
```

Com `Ana`, `Bia`, `Caio` e `fim`, a saída é `Total: 3`, `Caio`, `Bia` e `Ana`.

**6.**

```javascript
function maior(v) {
  let m = v[0];
  for (const x of v) {
    if (x > m) {
      m = x;
    }
  }
  return m;
}

console.log(maior([7, 2, 9, 4]));
```

A saída é `9`. Comentário: começar com `m = v[0]`, e não com `m = 0`, faz a função funcionar também com números negativos, como no capítulo 12.

**7.**

```javascript
function contar(v, x) {
  let c = 0;
  for (const e of v) {
    if (e === x) {
      c++;
    }
  }
  return c;
}

console.log(contar([3, 1, 4, 1, 5], 1));
```

A saída é `2`.

**8.**

```javascript
const notas = [
  [8, 7, 9],
  [5, 6, 4],
  [10, 9, 8],
];

function mediaLinha(m, i) {
  let soma = 0;
  for (const n of m[i]) {
    soma = soma + n;
  }
  return soma / m[i].length;
}

for (let i = 0; i < notas.length; i++) {
  console.log("Aluno", i + 1, "média", mediaLinha(notas, i));
}
```

A saída é `Aluno 1 média 8`, `Aluno 2 média 5` e `Aluno 3 média 9`. Comentário: `m[i]` é a linha inteira, um array comum, então pode ser percorrido com `for...of`. No Portugol, `m[1]` sozinho era erro.

**9.**

```javascript
function ordenarPar(a, b) {
  if (a > b) {
    return [b, a];
  }
  return [a, b];
}

function ordenarTres(a, b, c) {
  [a, b] = ordenarPar(a, b);
  [b, c] = ordenarPar(b, c);
  [a, b] = ordenarPar(a, b);
  return [a, b, c];
}

console.log(ordenarTres(9, 2, 5).join(" "));
```

A saída é `2 5 9`. Comentário: é exatamente a sequência de trocas do Problema 3 do capítulo 15; só muda o jeito de "trocar".

**10.**

```javascript
const N = Number(prompt());
const v = [];
for (let i = 0; i < N; i++) {
  v.push(Number(prompt()));
}

const invertida = [];
for (let i = N - 1; i >= 0; i--) {
  invertida.push(v[i]);
}
console.log(invertida.join(" "));
```

Com 4, 10, 20, 30 e 40, a saída é `40 30 20 10`.

**11.**

```javascript
const N = Number(prompt());
const m = Array.from({ length: N }, () => new Array(N).fill(0));
for (let i = 0; i < N; i++) {
  for (let j = 0; j < N; j++) {
    m[i][j] = Number(prompt());
  }
}

let alvo = 0;
for (let j = 0; j < N; j++) {
  alvo = alvo + m[0][j];
}

let magico = true;
let d1 = 0;
let d2 = 0;
for (let i = 0; i < N; i++) {
  let somaL = 0;
  let somaC = 0;
  for (let j = 0; j < N; j++) {
    somaL = somaL + m[i][j];
    somaC = somaC + m[j][i];
  }
  if (somaL !== alvo || somaC !== alvo) {
    magico = false;
  }
  d1 = d1 + m[i][i];
  d2 = d2 + m[i][N - 1 - i];
}
if (d1 !== alvo || d2 !== alvo) {
  magico = false;
}

console.log(magico ? "S" : "N");
```

Com o exemplo 1 do capítulo 13, a saída é `S`; com o exemplo 2, `N`.

**12.**

```javascript
function ehPrimo(n) {
  if (n < 2) {
    return false;
  }
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      return false;
    }
  }
  return true;
}

const N = Number(prompt());
let achou = false;
for (let p = 2; p + 2 <= N; p++) {
  if (ehPrimo(p) && ehPrimo(p + 2)) {
    console.log(p, p + 2);
    achou = true;
  }
}
if (!achou) {
  console.log("nenhum");
}
```

Com 20, a saída é `3 5`, `5 7`, `11 13` e `17 19`; com 4, `nenhum`. Comentário: em JavaScript, um `return` dentro do `for` é permitido e encerra a função na hora, como no Portugol.

**13.** `v = new Array(...)` faz o **parâmetro** `v` apontar para um array **novo**; o array de quem chamou não é tocado. É diferente de alterar os **elementos** do array recebido. Correção:

```javascript
function zerarTudo(v) {
  for (let i = 0; i < v.length; i++) {
    v[i] = 0;
  }
}

const notas = [8, 6, 9];
zerarTudo(notas);
console.log(notas.join(" "));
```

A saída é `0 0 0`.

### Problemas estilo olimpíada

**Problema 1.**

```javascript
const C = Number(prompt());
const V = Number(prompt());
const votos = new Array(C + 1).fill(0);

for (let k = 0; k < V; k++) {
  const voto = Number(prompt());
  if (voto >= 1 && voto <= C) {
    votos[voto]++;
  }
}

let vencedor = 1;
for (let c = 2; c <= C; c++) {
  if (votos[c] > votos[vencedor]) {
    vencedor = c;
  }
}

console.log(vencedor, votos[vencedor]);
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
const L = Number(prompt());
const C = Number(prompt());
const campo = Array.from({ length: L }, () => new Array(C).fill(0));
for (let i = 0; i < L; i++) {
  for (let j = 0; j < C; j++) {
    campo[i][j] = Number(prompt());
  }
}

function minasVizinhas(i, j) {
  let total = 0;
  for (let a = i - 1; a <= i + 1; a++) {
    for (let b = j - 1; b <= j + 1; b++) {
      if (a >= 0 && a < L && b >= 0 && b < C && campo[a][b] === 1) {
        total++;
      }
    }
  }
  return total;
}

for (let i = 0; i < L; i++) {
  let linha = "";
  for (let j = 0; j < C; j++) {
    if (campo[i][j] === 1) {
      linha = linha + "*";
    } else {
      linha = linha + minasVizinhas(i, j);
    }
  }
  console.log(linha);
}
```

Teste de mesa da linha 1 (i = 1) do exemplo 1, com as minas em (0, 0) e (2, 1):

| Passo | j | campo[1][j] | Vizinhas com mina | Caractere | linha |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | (0, 0) e (2, 1) | `2` | `2` |
| 2 | 1 | 0 | (0, 0) e (2, 1) | `2` | `22` |
| 3 | 2 | 0 | (2, 1) | `1` | `221` |

Saída completa: `*10`, `221` e `1*1`. Comentário: a casa da própria mina nunca é contada, porque só calculamos vizinhas de casas livres. Em `linha + minasVizinhas(i, j)`, o número é convertido em texto pelo `+`, como no capítulo 16; aqui isso é exatamente o que queremos. A condição `a >= 0 && a < L && ...` vem **antes** de `campo[a][b]`: graças ao curto-circuito, nunca lemos fora da matriz. Sem ela, `campo[-1]` seria `undefined`, e `undefined[0]` daria erro de execução.

**Problema 3.**

```javascript
function mdc(a, b) {
  while (b !== 0) {
    const resto = a % b;
    a = b;
    b = resto;
  }
  return a;
}

const A = Number(prompt());
const B = Number(prompt());
console.log(mdc(A, B));
```

Teste de mesa com o exemplo 1 (48 e 18):

| Passo | a | b | b !== 0? | resto = a % b |
| --- | --- | --- | --- | --- |
| 1 | 48 | 18 | true | 12 |
| 2 | 18 | 12 | true | 6 |
| 3 | 12 | 6 | true | 0 |
| 4 | 6 | 0 | false: sai | |

Saída: `6`. Comentário: alterar `a` e `b` dentro da função é seguro, porque eles são cópias de `A` e `B`. O `const resto` é criado de novo a cada volta do `while`, por isso pode ser `const`.
