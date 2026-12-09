# Capítulo 17 – Decisões e repetições em JavaScript

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Traduzir** decisões do Portugol para `if`, `else if`, `else` e `switch`.
2. **Explicar** a diferença entre `===` e `==` e usar sempre a comparação estrita.
3. **Traduzir** repetições para `while`, `do...while` e `for`.
4. **Reescrever** em JavaScript problemas olímpicos já resolvidos em Portugol, conferindo o resultado com testes de mesa.

---

## Situação-problema: a situação final do aluno, agora no navegador

No capítulo 16, o boletim foi para o JavaScript, mas só calculava a média. Falta a parte mais importante, a que os pais leem primeiro: **aprovado, recuperação ou reprovado**, com a regra da frequência do capítulo 7. E falta o menu do capítulo 10, que repete até a professora escolher sair.

A Bia abriu o capítulo 7 ao lado do editor:

> — `se` vira `if`, `senao` vira `else`... Isso é só trocar as palavras.

> — Quase — disse a professora Helena. — Há uma armadilha nova na comparação, por causa da tipagem dinâmica, e o `switch` tem um detalhe que vai pegar o Caio.

O Caio, que já tinha sido pego pelo `"7" + "8"`, prestou atenção.

---

## 17.1 if/else, else if e switch

### if, else if, else

| Portugol | JavaScript |
| --- | --- |
| `se (condição) { ... }` | `if (condição) { ... }` |
| `senao { ... }` | `else { ... }` |
| `senao se (condição) { ... }` | `else if (condição) { ... }` |
| `e`, `ou`, `nao` | `&&`, `\|\|`, `!` |
| `verdadeiro`, `falso` | `true`, `false` |

As regras são as mesmas: parênteses obrigatórios na condição, chaves nos blocos, cadeia de `else if` testada de cima para baixo e parando na primeira condição verdadeira.

**Exemplo 17.1 – Situação final do aluno**

| Portugol (capítulo 7) | JavaScript |
| --- | --- |
| `se (frequencia < FREQUENCIA_MINIMA)` | `if (frequencia < FREQUENCIA_MINIMA) {` |
| `senao se (media >= 7)` | `} else if (media >= 7) {` |
| `senao se (media >= 5 e media < 7)` | `} else if (media >= 5 && media < 7) {` |
| `senao` | `} else {` |

```javascript
const FREQUENCIA_MINIMA = 75;
const media = Number(prompt("Média:"));
const frequencia = Number(prompt("Frequência (%):"));

if (frequencia < FREQUENCIA_MINIMA) {
  console.log("Reprovado por falta");
} else if (media >= 7) {
  console.log("Aprovado");
} else if (media >= 5 && media < 7) {
  console.log("Recuperação");
} else {
  console.log("Reprovado por nota");
}
```

Com `8.5` e `95`, a saída é `Aprovado`; com `9.0` e `60`, `Reprovado por falta`; com `6.0` e `80`, `Recuperação`; com `4.0` e `80`, `Reprovado por nota`: os mesmos quatro alunos do Teste 2 do capítulo 7.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `if (frequencia < FREQUENCIA_MINIMA) {` | Igual ao `se`; a chave abre na mesma linha, que é o estilo mais comum em JavaScript. |
| `} else if (media >= 7) {` | O `else` fica na mesma linha da chave que fecha o bloco anterior. É só estilo: o JavaScript aceita quebrar a linha. |
| `media >= 5 && media < 7` | O `e` virou `&&`. A comparação dupla `5 <= media < 7` também **não** funciona em JavaScript: ela não dá erro, mas dá um resultado errado (veja os erros comuns). |
| Indentação de 2 espaços | Convenção comum em JavaScript; o Portugol Studio usa tabulação. Para o computador, tanto faz. |

### switch

O `escolha` do capítulo 8 se chama `switch`:

| Portugol | JavaScript |
| --- | --- |
| `escolha (opcao) {` | `switch (opcao) {` |
| `caso 1:` | `case 1:` |
| `pare` | `break;` |
| `caso contrario:` | `default:` |

O "vazamento" sem `break` é idêntico ao do Portugol. A diferença importante é **outra**: o `switch` compara com `===` (seção 17.2), e o `prompt` devolve **texto**. Por isso, o valor lido precisa ser convertido antes do `switch`.

**Exemplo 17.2 – Dia da semana com switch**

```javascript
const n = Number(prompt("Número do dia (1 a 7):"));

switch (n) {
  case 1:
    console.log("domingo");
    break;
  case 7:
    console.log("sabado");
    break;
  case 2:
  case 3:
  case 4:
  case 5:
  case 6:
    console.log("dia útil");
    break;
  default:
    console.log("invalido");
}
```

Com `1`, a saída é `domingo`; com `4`, `dia útil`; com `9`, `invalido`. Os casos empilhados (2 a 6) funcionam como no capítulo 8.

> **Atenção:** no JavaScript, o `switch` aceita qualquer tipo, inclusive textos (`case "S":`) e números com casas decimais. As restrições do Portugol Studio (só `inteiro` e `caracter`) não existem aqui. Mas o tipo do valor e o do `case` precisam ser **iguais**: `case 1:` não pega o texto `"1"`.

---

## 17.2 === versus ==

O JavaScript tem dois operadores de igualdade:

| Operador | Nome | Compara | `"7" ? 7` |
| --- | --- | --- | --- |
| `===` | igualdade **estrita** | valor **e** tipo | `"7" === 7` é `false` |
| `==` | igualdade **solta** | valor, depois de **converter** os tipos | `"7" == 7` é `true` |
| `!==` | diferença estrita | valor e tipo | `"7" !== 7` é `true` |
| `!=` | diferença solta | valor, convertendo | `"7" != 7` é `false` |

O `==` parece mais "amigável", mas as conversões automáticas que ele faz produzem resultados surpreendentes:

| Expressão | Resultado |
| --- | --- |
| `0 == ""` | `true` |
| `0 == "0"` | `true` |
| `"" == "0"` | `false` |
| `null == undefined` | `true` |
| `false == "0"` | `true` |

Repare nas três primeiras linhas: 0 é "igual" a `""` e a `"0"`, mas `""` e `"0"` não são iguais entre si. Com regras assim, é impossível ter certeza do que um programa faz.

> **Dica:** use **sempre** `===` e `!==`. Converta os valores para o tipo certo **antes** de comparar (`Number(...)` logo na leitura, capítulo 16). Assim, a comparação estrita funciona como o `==` do Portugol, que nunca misturava tipos.

> **Curiosidade:** o `==` existe desde a primeira versão do JavaScript, de 1995, escrita em apenas dez dias. O `===` foi acrescentado depois, justamente para corrigir as surpresas do `==`. Como milhões de páginas já usavam o `==`, ele nunca pôde ser removido.

---

## 17.3 while, do...while e for

| Portugol | JavaScript |
| --- | --- |
| `enquanto (condição) { ... }` | `while (condição) { ... }` |
| `faca { ... } enquanto (condição)` | `do { ... } while (condição);` |
| `para (inteiro i = 0; i < n; i++) { ... }` | `for (let i = 0; i < n; i++) { ... }` |

As três funcionam exatamente como no Portugol: o `while` testa antes, o `do...while` testa depois (executa pelo menos uma vez) e o `for` junta inicialização, condição e atualização. Os detalhes de escrita:

- No `do...while`, o `;` depois do `while (...)` é permitido (e comum). No Portugol, era erro.
- No `for`, a variável de controle é declarada com **`let`** (não com `const`, porque ela muda a cada volta). Como no Portugol, ela só existe dentro do laço.

**Exemplo 17.3 – Soma de 1 a N com for**

```javascript
const N = Number(prompt("N:"));
let soma = 0;

for (let i = 1; i <= N; i++) {
  soma = soma + i;
}

console.log("Soma de 1 a", N, "=", soma);
```

Com `5`, a saída é `Soma de 1 a 5 = 15`.

**Exemplo 17.4 – O menu com do...while**

```javascript
let quantidade = 0;
let soma = 0;
let opcao;

do {
  opcao = Number(prompt("1 - Lançar nota | 2 - Ver média | 0 - Sair"));

  switch (opcao) {
    case 1: {
      let nota;
      do {
        nota = Number(prompt("Nota (0 a 10):"));
      } while (nota < 0 || nota > 10);
      soma = soma + nota;
      quantidade++;
      console.log("Nota lançada. Total:", quantidade, "nota(s).");
      break;
    }
    case 2:
      if (quantidade > 0) {
        console.log("Média da turma:", soma / quantidade);
      } else {
        console.log("Nenhuma nota lançada ainda.");
      }
      break;
    case 0:
      console.log("Até logo, professora!");
      break;
    default:
      console.log("Opção inválida.");
  }
} while (opcao !== 0);
```

Com as entradas `1`, `8`, `1`, `75`, `6`, `2`, `0`:

```text
Nota lançada. Total: 1 nota(s).
Nota lançada. Total: 2 nota(s).
Média da turma: 7
Até logo, professora!
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `let opcao;` | Declarada **fora** do `do`, para que a condição `opcao !== 0`, que fica depois do bloco, consiga enxergá-la. Sem valor inicial: o JavaScript permite e deixa `undefined` até a primeira atribuição. |
| `Number(prompt(...))` | Converte a opção em número; sem isso, `case 1:` nunca bateria com o texto `"1"`. |
| `case 1: { ... }` | As chaves criam um bloco para o caso, onde a variável `nota` pode ser declarada com `let`. |
| `do { ... } while (nota < 0 \|\| nota > 10);` | A validação do capítulo 10, com `\|\|` no lugar do `ou`. |
| `} while (opcao !== 0);` | Repete o menu enquanto a opção não for 0. Comparação estrita, número com número. |

> **Atenção:** no navegador, um laço infinito **trava a aba**: a página para de responder, e o navegador acaba oferecendo "Sair da página". Feche a aba e corrija o código. Antes de executar um laço novo, pergunte-se, como no capítulo 9: "o que faz esta condição ficar falsa um dia?".

---

## Testes de mesa

### Teste 1 – for com acumulador (Exemplo 17.3)

Entrada: `5`.

| Passo | i | i <= 5? | soma = soma + i | soma |
| --- | --- | --- | --- | --- |
| 1 | 1 | true | 0 + 1 | 1 |
| 2 | 2 | true | 1 + 2 | 3 |
| 3 | 3 | true | 3 + 3 | 6 |
| 4 | 4 | true | 6 + 4 | 10 |
| 5 | 5 | true | 10 + 5 | 15 |
| 6 | 6 | false: sai | | 15 |

O teste é idêntico ao que se faria em Portugol: só a coluna da condição mostra `true`/`false` em vez de V/F.

### Teste 2 – O switch que nunca acerta

O Caio esqueceu o `Number` no menu:

```javascript
const opcao = prompt("Opção:");

switch (opcao) {
  case 1:
    console.log("Lançar nota");
    break;
  case 2:
    console.log("Ver média");
    break;
  default:
    console.log("Opção inválida.");
}
```

Com a entrada `1`:

| Passo | Comando | opcao | Tipo | Comparação | Resultado |
| --- | --- | --- | --- | --- | --- |
| 1 | `prompt(...)` | `"1"` | string | | |
| 2 | `case 1:` | `"1"` | string | `"1" === 1` | false |
| 3 | `case 2:` | `"1"` | string | `"1" === 2` | false |
| 4 | `default:` | `"1"` | string | | `Opção inválida.` |

Para o usuário, ele digitou 1 e o programa disse que a opção é inválida. A correção é `const opcao = Number(prompt("Opção:"));` (ou, se preferir manter texto, `case "1":`).

---

## Erros comuns

**1. Usar == em vez de ===.**
Funciona "quase sempre", até um `0 == ""` dar `true` num lugar inesperado.
**Como corrigir:** sempre `===` e `!==`, com os valores já convertidos.

**2. switch com texto e case com número.**
O Teste 2.
**Como corrigir:** converta com `Number` antes do `switch`, ou use `case "1":`.

**3. Escrever a comparação dupla.**
`if (5 <= media < 7)`. Em JavaScript, isso **não dá erro**: `5 <= media` vira `true` ou `false`, que é convertido em 1 ou 0 e comparado com 7. Como 1 e 0 são sempre menores que 7, a condição é **sempre verdadeira**.
**Como corrigir:** `if (media >= 5 && media < 7)`.

**4. Usar & ou | sozinhos.**
`a > 0 & b > 0`. São operadores de outro assunto (bits) e não fazem curto-circuito.
**Como corrigir:** dois símbolos: `&&` e `||`.

**5. Escrever "elseif" ou "else if" sem espaço.**
`elseif` não existe.
**Como corrigir:** `else if`, com espaço.

**6. Ponto e vírgula depois da condição.**
`if (media >= 7); { ... }` não dá erro em JavaScript: o `;` vira um comando vazio, e o bloco executa **sempre**. É pior que no Portugol, que pelo menos recusava.
**Como corrigir:** nunca coloque `;` logo depois do `)` de `if`, `while` ou `for`.

**7. Declarar a variável do for com const.**
`for (const i = 0; i < 5; i++)` dá `TypeError: Assignment to constant variable` no `i++`.
**Como corrigir:** `for (let i = 0; ...)`.

**8. Declarar a variável da condição do do...while dentro do bloco.**
`do { let opcao = ... } while (opcao !== 0);` dá `ReferenceError: opcao is not defined`: a condição fica fora do bloco.
**Como corrigir:** declare antes do `do`.

**9. Laço infinito no navegador.**
A aba congela.
**Como corrigir:** feche a aba; confira a atualização da variável da condição.

---

## Para pensar

O que o programa abaixo mostra? Explique o resultado de cada `if`.

```javascript
const x = "0";

if (x) {
  console.log("A: x é verdadeiro");
}
if (x == false) {
  console.log("B: x é igual a false");
}
if (x === "0") {
  console.log("C: x é o texto zero");
}
if (Number(x)) {
  console.log("D: Number(x) é verdadeiro");
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Traduza para JavaScript:

a) `se (idade >= 18 e possuiCarteira == 'S')` b) `enquanto (nao achou)` c) `para (inteiro i = 10; i >= 0; i -= 2)` d) `faca { leia(n) } enquanto (n < 0)`

**2.** Diga `true` ou `false`:

a) `5 === 5` b) `"5" === 5` c) `"5" == 5` d) `5 !== "5"` e) `true && false || true` f) `!(3 > 2)`

**3.** Quantas vezes cada laço executa o bloco?

a) `for (let i = 0; i < 4; i++)` b) `let k = 10; while (k < 5) { k++; }` c) `let k = 10; do { k++; } while (k < 5);`

**4.** Traduza para JavaScript o `escolha` de turnos do exercício 7 do capítulo 8 (`M`, `T`, `N`, maiúsculas ou minúsculas). Dica: com texto, não é preciso `Number`.

### Aplicação

**5.** Faça em JavaScript o programa da cantina do capítulo 6: 10% de desconto em compras acima de R$ 30.

**6.** Faça em JavaScript a classificação de temperatura do capítulo 7 (`Quente` acima de 30, `Agradável` de 20 a 30, `Frio` abaixo de 20).

**7.** Faça em JavaScript a média da turma com sentinela `-1` (Exemplo 9.3).

**8.** Faça em JavaScript a tabuada de um número lido, com `for`.

**9.** Faça em JavaScript o jogo de adivinhação com número sorteado (Exemplo 14.5). Para sortear de 1 a 100: `Math.floor(Math.random() * 100) + 1`.

### Desafio

**10.** Traduza para JavaScript o problema *Triângulo* do capítulo 7.

**11.** Traduza para JavaScript o *Tabuleiro de xadrez* do capítulo 11. Como o `console.log` sempre quebra a linha, monte cada linha numa variável de texto (`linha = linha + "#"`) e mostre-a no fim do laço de dentro.

**12.** O Caio escreveu `if (nota = 10) { console.log("Nota máxima!"); }` e o programa diz "Nota máxima!" para qualquer nota. No Portugol, isso era erro de compilação. Explique o que acontece em JavaScript.

**13.** Escreva em JavaScript a validação de resposta S/N do capítulo 10, aceitando maiúsculas e minúsculas. Use `resposta.toUpperCase()`, que é o `tx.caixa_alta` do JavaScript.

---

## Problemas estilo olimpíada

Três problemas já resolvidos em Portugol, agora em JavaScript. Os enunciados completos estão nos capítulos de origem.

### Problema 1 – Ano bissexto (capítulo 7)

- **Tarefa:** dizer se um ano é bissexto (divisível por 4 e não por 100, ou divisível por 400).
- **Entrada:** uma linha com o inteiro A.
- **Saída:** uma linha com `S` ou `N`.
- **Restrições:** 1583 ≤ A ≤ 9999.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `2024` | `S` |
| 2 | `1900` | `N` |
| 3 | `2000` | `S` |

### Problema 2 – Sequência de Collatz (capítulo 9)

- **Tarefa:** contar quantos passos a sequência de Collatz (par: divide por 2; ímpar: 3N + 1) leva para chegar a 1.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com o número de passos.
- **Restrições:** 1 ≤ N ≤ 10000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `6` | `8` |
| 2 | `1` | `0` |
| 3 | `7` | `16` |

### Problema 3 – Número primo (capítulo 11)

- **Tarefa:** dizer se N é primo.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com `S` ou `N`.
- **Restrições:** 2 ≤ N ≤ 100000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `7` | `S` |
| 2 | `91` | `N` |
| 3 | `2` | `S` |

---

## Resumo do capítulo

- `se`/`senao se`/`senao` viram `if`/`else if`/`else`; `e`, `ou`, `nao` viram `&&`, `||`, `!`.
- `escolha`/`caso`/`pare`/`caso contrario` viram `switch`/`case`/`break`/`default`. O `switch` compara com `===`: converta o `prompt` antes.
- Use **sempre `===` e `!==`**. O `==` converte tipos e produz surpresas como `0 == ""`.
- `enquanto` → `while`; `faca...enquanto` → `do...while`; `para` → `for (let i = ...; ...; ...)`.
- Erros que eram de compilação no Portugol (`5 <= x < 7`, `if (x = 10)`, `;` depois da condição) **não dão erro** em JavaScript: o programa roda e erra em silêncio. Testes de mesa ficam ainda mais importantes.

---

## Gabarito comentado

**Para pensar.** A saída é `A`, `B` e `C`; o `D` não aparece.

| Passo | Condição | Avaliação | Resultado |
| --- | --- | --- | --- |
| 1 | `x` | um texto **não vazio** conta como verdadeiro | `A` aparece |
| 2 | `x == false` | o `==` converte os dois para número: `0 == 0` | `B` aparece |
| 3 | `x === "0"` | mesmo tipo e mesmo valor | `C` aparece |
| 4 | `Number(x)` | `Number("0")` é 0, e 0 conta como falso | `D` não aparece |

As linhas A e B juntas mostram o problema do `==`: o mesmo `x` é "verdadeiro" no `if (x)` e "igual a false" no `x == false`. Em JavaScript, valores usados como condição são convertidos: `0`, `""`, `null`, `undefined` e `NaN` contam como falso; todo o resto, como verdadeiro.

**1.** a) `if (idade >= 18 && possuiCarteira === "S")` b) `while (!achou)` c) `for (let i = 10; i >= 0; i -= 2)` d) `do { n = Number(prompt()); } while (n < 0);`

**2.** a) true b) false c) true d) true e) true (`&&` antes de `||`, como no Portugol) f) false

**3.** a) 4 b) 0 c) 1

**4.**

```javascript
const turno = prompt("Turno (M/T/N):");

switch (turno) {
  case "M":
  case "m":
    console.log("Entrada às 7:00");
    break;
  case "T":
  case "t":
    console.log("Entrada às 13:00");
    break;
  case "N":
  case "n":
    console.log("Entrada às 18:30");
    break;
  default:
    console.log("Turno inválido");
}
```

Com `t`, a saída é `Entrada às 13:00`. Comentário: em JavaScript não existe tipo `caracter`; uma letra é uma `string` de tamanho 1, escrita com aspas simples ou duplas.

**5.**

```javascript
const compra = Number(prompt("Valor da compra:"));
let aPagar = compra;

if (compra > 30) {
  aPagar = compra * 0.9;
}

console.log("Valor a pagar: R$", aPagar);
```

Com 40, a saída é `Valor a pagar: R$ 36`.

**6.**

```javascript
const t = Number(prompt("Temperatura:"));

if (t > 30) {
  console.log("Quente");
} else if (t >= 20) {
  console.log("Agradável");
} else {
  console.log("Frio");
}
```

**7.**

```javascript
const FIM = -1;
let quantidade = 0;
let soma = 0;

let media = Number(prompt("Média do aluno (-1 para encerrar):"));
while (media !== FIM) {
  soma = soma + media;
  quantidade++;
  media = Number(prompt("Média do aluno (-1 para encerrar):"));
}

if (quantidade > 0) {
  console.log("Alunos:", quantidade);
  console.log("Média da turma:", soma / quantidade);
} else {
  console.log("Nenhuma média foi digitada.");
}
```

Com 8, 6, 7 e -1, a saída é `Alunos: 3` e `Média da turma: 7`. Comentário: o padrão "ler antes, processar e ler no fim" do capítulo 9 é exatamente o mesmo.

**8.**

```javascript
const numero = Number(prompt("Tabuada do:"));

for (let i = 1; i <= 10; i++) {
  console.log(numero, "x", i, "=", numero * i);
}
```

**9.**

```javascript
const secreto = Math.floor(Math.random() * 100) + 1;
let palpite;
let tentativas = 0;

do {
  palpite = Number(prompt("Palpite (1 a 100):"));
  tentativas++;
  if (palpite < secreto) {
    console.log("Mais alto");
  } else if (palpite > secreto) {
    console.log("Mais baixo");
  }
} while (palpite !== secreto);

console.log("Acertou em", tentativas, "tentativa(s)!");
```

Comentário: `Math.random()` sorteia um real de 0 (inclusive) a 1 (exclusive); multiplicado por 100 e arredondado para baixo, dá de 0 a 99; somando 1, de 1 a 100. É o `u.sorteia(1, 100)` do capítulo 14.

**10.**

```javascript
const A = Number(prompt());
const B = Number(prompt());
const C = Number(prompt());

if (A >= B + C || B >= A + C || C >= A + B) {
  console.log("invalido");
} else if (A === B && B === C) {
  console.log("equilatero");
} else if (A === B || B === C || A === C) {
  console.log("isosceles");
} else {
  console.log("escaleno");
}
```

Com 5, 5 e 8, a saída é `isosceles`.

**11.**

```javascript
const N = Number(prompt());

for (let i = 0; i < N; i++) {
  let linha = "";
  for (let j = 0; j < N; j++) {
    if ((i + j) % 2 === 0) {
      linha = linha + "#";
    } else {
      linha = linha + ".";
    }
  }
  console.log(linha);
}
```

Com 3, a saída é `#.#`, `.#.` e `#.#`. Comentário: a variável `linha` é declarada **dentro** do laço de fora, então começa vazia a cada linha, como o `soma = 0.0` do capítulo 11.

**12.** Em JavaScript, `nota = 10` dentro do `if` é uma **atribuição**: guarda 10 em `nota` e o valor da expressão é 10, que conta como verdadeiro. Então o `if` sempre entra, e ainda estraga a nota original. O Portugol Studio recusava `se (x = 5)`; o JavaScript aceita em silêncio. Correção: `if (nota === 10)`.

**13.**

```javascript
let resposta;

do {
  resposta = prompt("O aluno entregou o trabalho? (S/N)").toUpperCase();
} while (resposta !== "S" && resposta !== "N");

if (resposta === "S") {
  console.log("Trabalho registrado.");
} else {
  console.log("Pendência registrada.");
}
```

Com `x` e depois `s`, a saída é `Trabalho registrado.` Comentário: a condição de inválido usa `&&`, pelo mesmo motivo do capítulo 10 (De Morgan). Se o usuário clicar em Cancelar, `prompt` devolve `null`, e `null.toUpperCase()` dá erro; tratar isso fica como melhoria.

### Problemas estilo olimpíada

**Problema 1.**

```javascript
const A = Number(prompt());

if ((A % 4 === 0 && A % 100 !== 0) || A % 400 === 0) {
  console.log("S");
} else {
  console.log("N");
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
let N = Number(prompt());
let passos = 0;

while (N !== 1) {
  if (N % 2 === 0) {
    N = N / 2;
  } else {
    N = 3 * N + 1;
  }
  passos++;
}

console.log(passos);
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
const N = Number(prompt());
let primo = true;

for (let d = 2; d * d <= N; d++) {
  if (N % d === 0) {
    primo = false;
  }
}

console.log(primo ? "S" : "N");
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

Saída: `N`. Comentário: a última linha usa o **operador ternário** `condição ? valorSeVerdadeiro : valorSeFalso`, um `if/else` em forma de expressão, muito comum em JavaScript. `primo ? "S" : "N"` lê-se "se primo, então S, senão N". O mesmo resultado sai com um `if/else` comum.
