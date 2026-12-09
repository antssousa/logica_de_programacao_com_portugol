# Capítulo 16 – A mesma lógica, outra linguagem: JavaScript no console

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Executar** programas em JavaScript no console do navegador e no Node.js.
2. **Traduzir** programas sequenciais do Portugol para o JavaScript usando uma tabela de equivalências.
3. **Declarar** variáveis com `let` e `const` e explicar o que é tipagem dinâmica.
4. **Mostrar** dados com `console.log` e **ler** dados com `prompt()`, convertendo texto em número com `Number()` e `parseInt()`.

---

## Situação-problema: o sistema precisa sair do Portugol

O Sistema de Notas da Turma 1A ficou bom. Tão bom que a coordenação quer usá-lo em todas as turmas, e a pergunta inevitável apareceu:

> — Dá para abrir no navegador? Os outros professores não vão instalar o Portugol Studio.

A professora Helena explicou à turma:

> — O Portugol foi feito para **aprender** a programar, em português. Para colocar um programa no ar, a gente usa uma linguagem "do mercado". A que roda em todos os navegadores do mundo é o **JavaScript**.

O Caio ficou pálido:

> — Vou ter que aprender tudo de novo?

> — Não — respondeu a professora. — Você vai aprender **palavras novas** para as **mesmas ideias**. Variável, decisão, repetição, vetor, função: tudo o que você sabe continua valendo. É como quem aprende a dirigir num carro e depois troca de carro: os pedais mudam de lugar, mas dirigir é a mesma coisa.

Esta parte do livro retoma problemas que você já resolveu em Portugol e mostra a solução em JavaScript, lado a lado.

---

## 16.1 Onde o JavaScript roda

Há dois lugares fáceis para executar JavaScript, e você só precisa de um deles para acompanhar o livro.

### No console do navegador (nada para instalar)

1. Abra o Chrome, o Edge ou o Firefox, em qualquer página (pode ser uma aba vazia).
2. Pressione **F12** (ou clique com o botão direito e escolha **Inspecionar**) e abra a aba **Console**.
3. Digite uma linha e pressione **Enter**: `console.log("Olá, Turma 1A!")`.

Para programas de várias linhas, use **Shift + Enter** para quebrar a linha sem executar, ou abra a aba **Sources** (ou **Fontes**), crie um **snippet** e execute com **Ctrl + Enter**.

> **Atenção:** na primeira vez que você tenta colar código no console, alguns navegadores bloqueiam e pedem que você digite `allow pasting` (ou `permitir colar`). É uma proteção contra golpes: nunca cole no console código que um desconhecido mandou.

### No VS Code com Node.js

1. Instale o **Node.js** (versão LTS, em nodejs.org) e o editor **VS Code**.
2. Crie uma pasta, abra-a no VS Code e crie um arquivo `boletim.js`.
3. Escreva o programa, salve e, no terminal do VS Code, execute: `node boletim.js`.

O `prompt()`, que lê dados do usuário, existe no navegador, mas não no Node.js. Para usá-lo no Node, instale um pacote uma vez na pasta (`npm install prompt-sync`) e coloque esta linha no **topo** de cada arquivo que lê dados:

```javascript nao-executar
const prompt = require("prompt-sync")();
```

Os programas deste livro foram escritos para funcionar nos dois lugares: no navegador, como estão; no Node.js, com essa linha a mais no começo.

---

## 16.2 Tabela de equivalências Portugol × JavaScript

| Ideia | Portugol | JavaScript |
| --- | --- | --- |
| Estrutura do programa | `programa { funcao inicio() { ... } }` | nada: os comandos ficam soltos no arquivo |
| Fim de comando | fim da linha | fim da linha (o `;` é opcional; neste livro, usamos) |
| Comentário | `// ...` e `/* ... */` | `// ...` e `/* ... */` (igual) |
| Variável | `inteiro idade` | `let idade` |
| Constante | `const real MEDIA = 7.0` | `const MEDIA = 7.0` |
| Números | `inteiro`, `real` | `number` (um tipo só) |
| Texto | `cadeia`, `caracter` | `string` (um tipo só) |
| Lógico | `logico`: `verdadeiro`, `falso` | `boolean`: `true`, `false` |
| Saída | `escreva("Média: ", m, "\n")` | `console.log("Média:", m)` |
| Entrada | `leia(nota)` | `nota = Number(prompt("Nota:"))` |
| Operadores aritméticos | `+ - * / %` | `+ - * / %` (mas `/` é sempre real) |
| Comparação | `==`, `!=` | `===`, `!==` (capítulo 17) |
| Lógicos | `e`, `ou`, `nao` | `&&`, `\|\|`, `!` |

Repare que a maior parte da tabela é "a mesma coisa com outro nome". As diferenças que **mudam o comportamento** do programa são poucas, e este capítulo trata das três mais importantes: os tipos dinâmicos, a divisão e a leitura de dados como texto.

---

## 16.3 let e const; tipagem dinâmica

Em JavaScript, uma variável é declarada com **`let`** e uma constante com **`const`**. Não se escreve o tipo.

```javascript
const MEDIA_MINIMA = 7.0;
let nome = "Bia";
let nota = 8.5;
let aprovada = nota >= MEDIA_MINIMA;

console.log(nome, nota, aprovada);
console.log(typeof nome, typeof nota, typeof aprovada);
```

```text
Bia 8.5 true
string number boolean
```

| Linha | O que faz |
| --- | --- |
| `const MEDIA_MINIMA = 7.0;` | Constante: tentar mudar o valor depois dá erro (`TypeError: Assignment to constant variable`). |
| `let nome = "Bia";` | Variável. O tipo (`string`) vem do **valor**, não da declaração. |
| `let aprovada = nota >= MEDIA_MINIMA;` | Uma comparação dá `true` ou `false`, como no Portugol. |
| `typeof` | Operador que diz o tipo atual de um valor. |

### Tipagem dinâmica

No Portugol, uma variável `inteiro` é inteira para sempre: o tipo é **estático**. Em JavaScript, o tipo pertence ao **valor**, e a mesma variável pode guardar um número agora e um texto depois. Isso se chama **tipagem dinâmica**.

```javascript
let x = 10;
console.log(typeof x);
x = "dez";
console.log(typeof x);
```

A saída é `number` e depois `string`. O JavaScript não reclama. Isso é prático, mas tira de você a rede de proteção que o Portugol Studio oferecia: lá, `inteiro x = "dez"` era erro de compilação; aqui, o erro só aparece mais tarde, quando alguma conta der um resultado estranho.

> **Dica:** use `const` sempre que o valor não for mudar, e `let` só quando for. Assim, quem lê o código sabe, de cara, o que pode mudar.

### E o var?

Em códigos antigos e em muitos tutoriais, você vai encontrar `var idade = 15`. O `var` é a forma antiga de declarar variáveis e tem regras de escopo diferentes das que você aprendeu no capítulo 15: uma variável `var` declarada dentro de um bloco `if` ou `for` continua existindo fora dele. Isso causa erros difíceis de achar. **Neste livro, não usamos `var`**: `let` e `const` se comportam como as variáveis locais do Portugol.

---

## 16.4 Saída com console.log e entrada com prompt()

### console.log

`console.log` mostra os valores separados por **um espaço** e **sempre** termina com uma quebra de linha. Não é preciso (nem se deve) colocar `"\n"` no fim.

| Portugol | JavaScript | Saída |
| --- | --- | --- |
| `escreva("Média: ", 7.5, "\n")` | `console.log("Média:", 7.5)` | `Média: 7.5` |
| `escreva("A", "B", "\n")` | `console.log("A" + "B")` | `AB` |
| `escreva(8.0, "\n")` | `console.log(8.0)` | Portugol: `8.0`; JavaScript: `8` |

A última linha mostra uma diferença visível: o JavaScript não mostra o `.0` de números "redondos". `8.0` e `8` são o mesmo `number`.

### prompt

`prompt("mensagem")` abre uma caixinha com a mensagem e um campo para digitar, e **devolve o que foi digitado** como **texto** (`string`). Se o usuário clicar em **Cancelar**, devolve `null`.

```javascript
let nome = prompt("Qual é o seu nome?");
console.log("Olá,", nome);
```

Com `Bia`, a saída é `Olá, Bia`.

> **Atenção:** `prompt` **sempre** devolve texto, mesmo que o usuário digite um número. Esta é a diferença que mais causa erros na passagem do Portugol para o JavaScript, e é o assunto da próxima seção.

---

## 16.5 Texto para número: Number() e parseInt()

O Caio traduziu a soma de duas notas assim:

```javascript
let nota1 = prompt("Nota 1:");
let nota2 = prompt("Nota 2:");
console.log("Soma:", nota1 + nota2);
```

Com `7` e `8`, a saída é:

```text
Soma: 78
```

As duas notas são **textos**, `"7"` e `"8"`, e o `+` entre textos **concatena** (capítulo 4: `"5" + "3"` dava `"53"` no Portugol também). A diferença é que, no Portugol, `leia` num `real` já guardava um número; aqui, a conversão é **sua** responsabilidade.

| Função | O que faz | Exemplos |
| --- | --- | --- |
| `Number(texto)` | converte o texto inteiro em número | `Number("7.5")` → 7.5; `Number("8")` → 8; `Number("abc")` → `NaN` |
| `parseInt(texto)` | lê um **inteiro** do começo do texto | `parseInt("7.9")` → 7; `parseInt("12 alunos")` → 12; `parseInt("abc")` → `NaN` |
| `parseFloat(texto)` | lê um número real do começo do texto | `parseFloat("7.5 pontos")` → 7.5 |

`NaN` significa *Not a Number* ("não é um número"): é o resultado de uma conversão impossível. Qualquer conta com `NaN` dá `NaN`.

A versão correta:

```javascript
let nota1 = Number(prompt("Nota 1:"));
let nota2 = Number(prompt("Nota 2:"));
console.log("Soma:", nota1 + nota2);
```

Com `7` e `8`, a saída agora é `Soma: 15`.

> **Dica:** adote uma regra fixa: **todo `prompt` que lê um número vem embrulhado em `Number(...)`**. Use `parseInt` só quando quiser, de propósito, descartar a parte decimal ou ignorar texto depois do número.

> **Atenção:** em JavaScript, o separador decimal é o **ponto**, como no Portugol. `Number("7,5")` dá `NaN`.

### A divisão é sempre real

No Portugol, `7 / 2` com dois inteiros dava 3. Em JavaScript, como só existe um tipo de número, `7 / 2` dá **3.5**. Para a divisão inteira, use **`Math.floor`** (arredonda para baixo) ou **`Math.trunc`** (descarta a parte decimal):

| Portugol (inteiros) | JavaScript | Resultado |
| --- | --- | --- |
| `7 / 2` | `Math.floor(7 / 2)` | 3 |
| `7 % 2` | `7 % 2` | 1 |
| `287 / 100` | `Math.floor(287 / 100)` | 2 |

Para números positivos, `Math.floor` e `Math.trunc` dão o mesmo resultado. Neste livro, usamos `Math.floor`.

**Exemplo 16.1 – O boletim do capítulo 5 em JavaScript**

| Portugol (capítulo 5) | JavaScript |
| --- | --- |
| `const real MEDIA_MINIMA = 7.0` | `const MEDIA_MINIMA = 7.0;` |
| `cadeia nome` + `leia(nome)` | `const nome = prompt("Nome do aluno:");` |
| `real nota1` + `leia(nota1)` | `const nota1 = Number(prompt("1ª nota:"));` |
| `media = (nota1 + nota2 + nota3) / 3` | `const media = (nota1 + nota2 + nota3) / 3;` |
| `escreva("Média: ", media, "\n")` | `console.log("Média:", media);` |

O programa completo:

```javascript
// ===== ENTRADA =====
const MEDIA_MINIMA = 7.0;
const nome = prompt("Nome do aluno:");
const nota1 = Number(prompt("1ª nota:"));
const nota2 = Number(prompt("2ª nota:"));
const nota3 = Number(prompt("3ª nota:"));

// ===== PROCESSAMENTO =====
const media = (nota1 + nota2 + nota3) / 3;

// ===== SAÍDA =====
console.log("----- BOLETIM -----");
console.log("Aluno:", nome);
console.log("Notas:", nota1, "|", nota2, "|", nota3);
console.log("Média:", media);
console.log("Média mínima para aprovação:", MEDIA_MINIMA);
```

Com `Bia`, `6.5`, `8.0` e `9.5`:

```text
----- BOLETIM -----
Aluno: Bia
Notas: 6.5 | 8 | 9.5
Média: 8
Média mínima para aprovação: 7
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| Sem `programa` e sem `funcao inicio()` | Em JavaScript, os comandos do arquivo executam de cima para baixo, direto. |
| `const nome = prompt("Nome do aluno:");` | A mensagem que era um `escreva` antes do `leia` vai **dentro** do `prompt`. O nome fica como texto, e é isso que queremos. |
| `const nota1 = Number(prompt("1ª nota:"));` | Lê o texto e converte em número na mesma linha. As notas não mudam depois de lidas, então são `const`. |
| `const media = (nota1 + nota2 + nota3) / 3;` | O processamento é **idêntico** ao do Portugol, letra por letra. |
| `console.log("Notas:", nota1, "\|", ...)` | Cada vírgula vira um espaço na saída. |
| Saída `8` e `7` | O JavaScript não mostra o `.0`. A média continua sendo 8. |

> **Curiosidade:** para mostrar sempre uma casa decimal, existe `media.toFixed(1)`, que devolve o **texto** `"8.0"`. Ele também arredonda: `(6.625).toFixed(1)` dá `"6.6"`, o mesmo papel do `mat.arredondar` do capítulo 14.

---

## Testes de mesa

### Teste 1 – O mesmo programa em Portugol e em JavaScript, coluna a coluna

O Exemplo 16.1 com as entradas `Caio`, `5`, `7` e `9`. Nas colunas, o valor de cada variável **e o seu tipo** em cada linguagem.

| Passo | Comando (JavaScript) | Valor em Portugol | Valor em JavaScript | Tipo em JavaScript |
| --- | --- | --- | --- | --- |
| 1 | `nome = prompt(...)` | `"Caio"` (cadeia) | `"Caio"` | string |
| 2 | `prompt("1ª nota:")` | – | `"5"` | **string** |
| 3 | `nota1 = Number(...)` | 5.0 (real) | 5 | number |
| 4 | `nota2 = Number(...)` | 7.0 (real) | 7 | number |
| 5 | `nota3 = Number(...)` | 9.0 (real) | 9 | number |
| 6 | `media = (5 + 7 + 9) / 3` | 7.0 | 7 | number |
| 7 | `console.log("Média:", media)` | `Média: 7.0` | `Média: 7` | – |

O passo 2 é o que não existe no Portugol: o valor passa um instante como **texto** antes de virar número. Os passos 3 a 6 são iguais nas duas linguagens; só o passo 7 mostra uma diferença visível, de formatação.

### Teste 2 – O erro clássico "7" + "8" = "78"

O programa do Caio, sem `Number`, com as entradas `7` e `8`:

| Passo | Comando | nota1 | nota2 | Expressão | Resultado | Tipo |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `nota1 = prompt(...)` | `"7"` | | | | string |
| 2 | `nota2 = prompt(...)` | `"7"` | `"8"` | | | string |
| 3 | `nota1 + nota2` | `"7"` | `"8"` | `"7" + "8"` | `"78"` | string |
| 4 | `(nota1 + nota2) / 2` | `"7"` | `"8"` | `"78" / 2` | 39 | number |

O passo 4 é ainda mais traiçoeiro: o `/` não existe para textos, então o JavaScript **converte** `"78"` em 78 e divide. A média de 7 e 8 sai **39**, sem nenhum aviso de erro. No Portugol, um programa assim nem compilaria.

---

## Erros comuns

**1. Esquecer o Number() no prompt.**
Somas viram concatenações (`"7" + "8"` = `"78"`).
**Como corrigir:** `Number(prompt(...))` em toda leitura de número.

**2. Escrever com vírgula decimal.**
`Number("7,5")` dá `NaN`, e toda conta depois dá `NaN`.
**Como corrigir:** digite com ponto; avise o usuário na mensagem do `prompt`.

**3. Esperar divisão inteira com /.**
`287 / 100` dá 2.87, não 2.
**Como corrigir:** `Math.floor(287 / 100)`.

**4. Colocar "\n" no fim do console.log.**
Aparece uma linha em branco a mais, porque o `console.log` já quebra a linha.
**Como corrigir:** tire o `"\n"`.

**5. Usar var.**
Funciona, mas tem regras de escopo antigas que confundem.
**Como corrigir:** `let` para o que muda, `const` para o que não muda.

**6. Mudar uma const.**
`const media = 7; media = 8;` dá `TypeError: Assignment to constant variable`.
**Como corrigir:** se o valor precisa mudar, declare com `let`.

**7. Usar a variável sem declarar ou declarar duas vezes.**
`let nota = 5;` e depois `let nota = 6;` dá `SyntaxError: Identifier 'nota' has already been declared`. Usar sem declarar pode criar variáveis globais sem querer.
**Como corrigir:** declare uma vez, com `let` ou `const`; depois, só atribua.

**8. Escrever em português.**
`escreva`, `leia`, `verdadeiro`, `e`, `ou`.
**Como corrigir:** consulte a tabela da seção 16.2: `console.log`, `prompt`, `true`, `&&`, `||`.

**9. Rodar prompt() no Node.js sem o pacote.**
`ReferenceError: prompt is not defined`.
**Como corrigir:** `npm install prompt-sync` e `const prompt = require("prompt-sync")();` no topo do arquivo, ou rode no navegador.

---

## Para pensar

Sem executar, diga o que o programa mostra quando o usuário digita `10` e depois `4`. Explique cada linha da saída.

```javascript
const a = prompt("a:");
const b = prompt("b:");
console.log(a + b);
console.log(a - b);
console.log(Number(a) + Number(b));
console.log(a * 2 + b);
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Traduza para JavaScript:

a) `inteiro idade = 15` b) `const real PI = 3.14` c) `logico pagou = falso` d) `escreva("Idade: ", idade, "\n")` e) `leia(idade)` (com mensagem `Idade:`)

**2.** Diga o resultado e o tipo (`number`, `string` ou `boolean`):

a) `7 / 2` b) `Math.floor(7 / 2)` c) `"7" + 2` d) `"7" * 2` e) `Number("3.5") + 1` f) `parseInt("3.5") + 1` g) `Number("três")` h) `10 > 9`

**3.** O que está errado em cada linha?

a) `let nota = prompt("Nota:") + 1;` b) `const total = 0; total = total + 5;` c) `console.log("Média: ", media, "\n");`

**4.** Diga o que o programa abaixo mostra:

```javascript
let x = 5;
console.log(typeof x);
x = x + "5";
console.log(x, typeof x);
x = Number(x) / 5;
console.log(x, typeof x);
```

### Aplicação

**5.** Traduza para JavaScript, já corrigido, o conversor de Celsius para Fahrenheit do exercício 11 do capítulo 4, agora lendo a temperatura do teclado: ler a temperatura em Celsius e mostrar em Fahrenheit (`F = C * 9 / 5 + 32`).

**6.** Faça um programa em JavaScript que leia o preço de um lanche e a quantidade comprada e mostre o total a pagar.

**7.** Faça um programa em JavaScript que leia uma quantidade de segundos e mostre quantas horas, minutos e segundos ela representa (o problema dos capítulos 4 e 5). Use `Math.floor` e `%`.

**8.** Faça um programa que leia o nome e o ano de nascimento de uma pessoa e mostre `Bia, você faz 16 anos em 2026` (considere o ano atual numa constante).

**9.** Faça um programa que leia três notas e mostre a média com **uma** casa decimal, usando `toFixed(1)`.

### Desafio

**10.** Faça o teste de mesa de `parseInt("08")`, `Number("")`, `Number(" 7 ")` e `Number(null)` no console do navegador e explique os resultados. Por que `Number(prompt(...))` dá 0 quando o usuário clica em OK sem digitar nada?

**11.** Traduza para JavaScript o programa da troca de valores com variável auxiliar (capítulo 3). Depois, pesquise e teste a troca "sem auxiliar" do JavaScript: `[a, b] = [b, a];`.

**12.** O Caio escreveu `const media = Number(prompt("N1:")) + Number(prompt("N2:")) / 2;`. Faça o teste de mesa com 6 e 8 e explique o erro (dica: capítulo 4).

**13.** Monte uma tabela com cinco programas que você escreveu nos capítulos 2 a 5 e, para cada um, liste as linhas que mudam e as que ficam iguais na tradução para JavaScript. Qual parte de um programa muda mais: entrada, processamento ou saída?

---

## Problemas estilo olimpíada

Os dois problemas do capítulo 5, agora em JavaScript. Os enunciados são os mesmos; a leitura de cada linha da entrada é feita com um `prompt()`.

### Problema 1 – Ônibus da excursão (retomado)

- **Tarefa:** calcular o menor número de ônibus que leva todos os N alunos, se cada ônibus leva no máximo C alunos sentados.
- **Entrada:** duas linhas. A primeira contém o inteiro N; a segunda, o inteiro C.
- **Saída:** uma linha com o número de ônibus.
- **Restrições:** 1 ≤ N ≤ 10 000; 1 ≤ C ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `90`<br>`40` | `3` |
| 2 | `80`<br>`40` | `2` |
| 3 | `1`<br>`50` | `1` |

### Problema 2 – Troco na cantina (retomado)

- **Tarefa:** dado o troco em centavos, calcular quantas moedas de 100, 50, 25, 10, 5 e 1 centavo a máquina devolve, sempre usando o máximo possível das maiores.
- **Entrada:** uma linha com o inteiro V, o troco em centavos.
- **Saída:** uma linha com seis inteiros separados por um espaço, na ordem 100, 50, 25, 10, 5 e 1.
- **Restrições:** 0 ≤ V ≤ 100 000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `287` | `2 1 1 1 0 2` |
| 2 | `99` | `0 1 1 2 0 4` |
| 3 | `0` | `0 0 0 0 0 0` |

---

## Resumo do capítulo

- JavaScript roda no **console do navegador** (F12) e no **Node.js** (`node arquivo.js`). No Node, `prompt` precisa do pacote `prompt-sync`.
- A lógica é a mesma do Portugol; muda o vocabulário (tabela da seção 16.2).
- `let` declara variáveis; `const`, constantes. Não use `var`. O tipo vem do valor (**tipagem dinâmica**): `number`, `string`, `boolean`.
- `console.log(a, b)` mostra os valores separados por espaço e quebra a linha sozinho. Números redondos aparecem sem `.0`.
- `prompt("mensagem")` devolve **texto**. Converta com `Number(...)` (ou `parseInt` para inteiros). Conversões impossíveis dão `NaN`.
- `/` é sempre divisão real; para divisão inteira, `Math.floor(a / b)`. O `%` funciona como no Portugol.

---

## Gabarito comentado

**Para pensar.** Com `a = "10"` e `b = "4"` (textos):

| Passo | Expressão | Cálculo | Saída |
| --- | --- | --- | --- |
| 1 | `a + b` | concatenação de textos | `104` |
| 2 | `a - b` | `-` não existe para texto: converte os dois e subtrai | `6` |
| 3 | `Number(a) + Number(b)` | soma de números | `14` |
| 4 | `a * 2 + b` | `"10" * 2` = 20 (número); `20 + "4"` = `"204"` (texto!) | `204` |

A linha 4 é a mais traiçoeira: a multiplicação converte para número, mas o `+` seguinte encontra um texto e volta a concatenar. A regra prática: converta **logo na leitura** e não dependa das conversões automáticas.

**1.** a) `let idade = 15;` b) `const PI = 3.14;` c) `let pagou = false;` d) `console.log("Idade:", idade);` e) `idade = Number(prompt("Idade:"));`

**2.** a) 3.5, number b) 3, number c) `"72"`, string d) 14, number e) 4.5, number f) 4, number g) `NaN`, number (sim, `NaN` é do tipo `number`!) h) `true`, boolean

**3.** a) Falta `Number`: com `7`, o resultado é `"71"`. Correção: `Number(prompt("Nota:")) + 1`. b) Uma `const` não pode mudar: use `let total = 0;`. c) O `console.log` já põe um espaço entre os valores (sairia `Média:  7`, com dois espaços) e já quebra a linha. Correção: `console.log("Média:", media);`.

**4.** `number`, depois `55 string` (o número 5 foi concatenado com o texto `"5"`), depois `11 number` (`"55"` vira 55, e 55 / 5 = 11).

**5.**

```javascript
const celsius = Number(prompt("Temperatura em °C:"));
const fahrenheit = celsius * 9 / 5 + 32;
console.log(celsius, "°C =", fahrenheit, "°F");
```

Com 28, a saída é `28 °C = 82.4 °F`.

**6.**

```javascript
const preco = Number(prompt("Preço do lanche:"));
const quantidade = Number(prompt("Quantidade:"));
console.log("Total: R$", preco * quantidade);
```

**7.**

```javascript
const total = Number(prompt("Segundos:"));
const horas = Math.floor(total / 3600);
const minutos = Math.floor((total % 3600) / 60);
const segundos = total % 60;
console.log(horas, "h", minutos, "min", segundos, "s");
```

Com 3725, a saída é `1 h 2 min 5 s`. Comentário: em Portugol, `total / 3600` com inteiros já dava 1. Aqui, sem o `Math.floor`, daria 1.0347222222222223.

**8.**

```javascript
const ANO_ATUAL = 2026;
const nome = prompt("Nome:");
const nascimento = Number(prompt("Ano de nascimento:"));
console.log(nome + ", você faz " + (ANO_ATUAL - nascimento) + " anos em " + ANO_ATUAL);
```

Com `Bia` e `2010`, a saída é `Bia, você faz 16 anos em 2026`. Comentário: os parênteses em `(ANO_ATUAL - nascimento)` são essenciais. Sem eles, o `+` concatenaria primeiro, e a subtração receberia um texto.

**9.**

```javascript
const n1 = Number(prompt("Nota 1:"));
const n2 = Number(prompt("Nota 2:"));
const n3 = Number(prompt("Nota 3:"));
const media = (n1 + n2 + n3) / 3;
console.log("Média:", media.toFixed(1));
```

Com 7, 8 e 8, a saída é `Média: 7.7`.

**10.** `parseInt("08")` dá 8 (o zero à esquerda é ignorado). `Number("")` dá **0**: o texto vazio vira zero. `Number(" 7 ")` dá 7: espaços nas pontas são ignorados. `Number(null)` dá 0. Por isso, se o usuário clicar em OK sem digitar (texto vazio) ou em Cancelar (`null`), `Number(prompt(...))` dá 0, e o programa segue como se ele tivesse digitado 0. Para detectar isso, é preciso testar o texto antes de converter, com as decisões do capítulo 17.

**11.**

```javascript
let a = 5;
let b = 9;
let aux = a;
a = b;
b = aux;
console.log(a, b);
[a, b] = [b, a];
console.log(a, b);
```

A saída é `9 5` e depois `5 9` (a segunda troca desfaz a primeira).

**12.** Com 6 e 8, o resultado é 6 + 8 / 2 = 6 + 4 = **10**, porque a divisão tem prioridade sobre a soma (capítulo 4), em JavaScript também. Correção: `(Number(prompt("N1:")) + Number(prompt("N2:"))) / 2`, que dá 7.

**13.** Resposta pessoal. Em geral, o **processamento** quase não muda (as contas são escritas do mesmo jeito); a **entrada** muda mais (`leia` vira `Number(prompt(...))`); a **saída** muda na forma (`escreva` vira `console.log`), mas não na ideia.

### Problemas estilo olimpíada

**Problema 1.**

Em Portugol (capítulo 5), a solução era `escreva((N + C - 1) / C, "\n")`, com N e C inteiros. Em JavaScript:

```javascript
const N = Number(prompt());
const C = Number(prompt());
console.log(Math.floor((N + C - 1) / C));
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
let V = Number(prompt());

const m100 = Math.floor(V / 100);
V = V % 100;
const m50 = Math.floor(V / 50);
V = V % 50;
const m25 = Math.floor(V / 25);
V = V % 25;
const m10 = Math.floor(V / 10);
V = V % 10;
const m5 = Math.floor(V / 5);
const m1 = V % 5;

console.log(m100, m50, m25, m10, m5, m1);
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
