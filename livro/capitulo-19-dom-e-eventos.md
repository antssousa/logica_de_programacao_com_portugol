# Capítulo 19 – JavaScript na página: DOM e eventos

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Montar** uma página HTML mínima com campo de texto (`input`), botão (`button`) e área de resultado (`div`).
2. **Ler e alterar** a página pelo JavaScript com `document.querySelector`, `value` e `textContent`.
3. **Executar** código quando o usuário clica, com `addEventListener`.
4. **Aplicar** um pouco de CSS para deixar a página apresentável.
5. **Fazer testes de mesa** de uma página, acompanhando o que muda a cada clique.

---

## Situação-problema: a calculadora que a coordenação vai usar

A coordenação gostou do programa do ônibus da excursão (capítulo 5, refeito em JavaScript no capítulo 16), mas fez um pedido:

> — Ninguém aqui vai abrir o console para digitar `prompt`. Dá para ter uma página com dois campos e um botão?

A Bia já sabia que o JavaScript nasceu para isso: rodar **dentro das páginas**. O Caio desconfiou:

> — Mas como o programa "lê" o que está no campo? Não tem `prompt` nenhum...

> — Não tem — disse a professora Helena. — Na página, quem manda é o usuário. O programa não pergunta nada: ele **espera** um clique e, quando o clique acontece, vai buscar os valores nos campos. É outra forma de pensar.

---

## 19.1 HTML mínimo

Uma página é um arquivo de texto com extensão `.html`, escrito em **HTML**, a linguagem que descreve o conteúdo da página. O HTML é feito de **elementos**, marcados por **tags** entre `<` e `>`:

```html
<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <title>Excursão</title>
  </head>
  <body>
    <h1>Ônibus da excursão</h1>
    <p>Quantos alunos vão?</p>
    <input id="alunos" type="number">
    <p>Quantos lugares tem cada ônibus?</p>
    <input id="lugares" type="number">
    <button id="calcular">Calcular</button>
    <div id="resultado"></div>
  </body>
</html>
```

Salve esse texto como `excursao.html` (no Bloco de Notas, escolha "Todos os arquivos" e a codificação UTF-8) e dê dois cliques no arquivo: ele abre no navegador. Os campos e o botão já aparecem, mas o botão ainda não faz nada.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `<!DOCTYPE html>` | Avisa ao navegador que é uma página HTML moderna. |
| `<html lang="pt-BR">` ... `</html>` | Envolve a página inteira. Quase toda tag tem uma de **abertura** e uma de **fechamento**, com `/`. |
| `<head>` ... `</head>` | Informações **sobre** a página, que não aparecem no corpo: codificação (`UTF-8`, para os acentos) e o título da aba. |
| `<body>` ... `</body>` | O conteúdo que aparece. |
| `<h1>`, `<p>` | Título e parágrafo. |
| `<input id="alunos" type="number">` | Um campo para digitar. `type="number"` faz o navegador aceitar só números (e mostrar setinhas). O `input` não tem tag de fechamento. |
| `id="alunos"` | O **identificador** do elemento: um nome único na página, que o JavaScript vai usar para encontrá-lo. É como o nome de uma variável. |
| `<button id="calcular">Calcular</button>` | Um botão; o texto entre as tags é o que aparece nele. |
| `<div id="resultado"></div>` | Uma "caixa" vazia, onde o programa vai escrever a resposta. |

> **Dica:** dê `id` a todo elemento que o JavaScript precisa ler ou alterar, com nomes que dizem o que ele guarda, como você faz com variáveis.

---

## 19.2 DOM: encontrar e alterar elementos

Quando o navegador abre a página, ele monta na memória uma "árvore" com todos os elementos, chamada **DOM** (*Document Object Model*). O JavaScript não mexe no arquivo `.html`: ele mexe nesse DOM, e o navegador redesenha a tela na hora.

| Comando | O que faz |
| --- | --- |
| `document.querySelector("#alunos")` | Devolve o elemento com `id="alunos"`. O `#` indica que é um `id`. |
| `campo.value` | O texto digitado num `input`. É **sempre texto** (string), mesmo com `type="number"`. |
| `caixa.textContent = "..."` | Troca o texto que aparece dentro de um elemento, como a `div`. |

As três linhas abaixo são o "`leia` e `escreva`" da página:

```javascript nao-executar
const campoAlunos = document.querySelector("#alunos");
const N = Number(campoAlunos.value);
document.querySelector("#resultado").textContent = "Você digitou " + N;
```

> **Atenção:** `Number("")` é **0**, não `NaN`. Se o usuário clicar com o campo vazio, o programa vai achar que ele digitou zero. Por isso, confira `campo.value === ""` antes de converter.

---

## 19.3 Eventos: reagir ao clique

Um **evento** é algo que acontece na página: um clique, uma tecla, o mouse passando. Com `addEventListener`, você diz ao navegador: "quando acontecer tal evento neste elemento, execute esta função".

```javascript nao-executar
botao.addEventListener("click", calcular);
```

Repare: `calcular` vai **sem parênteses**. Você não está chamando a função agora; está **entregando** a função ao navegador, para que ele a chame a cada clique. Com parênteses, `calcular()` executaria uma vez, no carregamento, e o botão não faria nada depois (erro comum 3).

**Exemplo 19.1 – A calculadora do ônibus**

```html
<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <title>Excursão</title>
  </head>
  <body>
    <h1>Ônibus da excursão</h1>
    <p>Quantos alunos vão?</p>
    <input id="alunos" type="number">
    <p>Quantos lugares tem cada ônibus?</p>
    <input id="lugares" type="number">
    <button id="calcular">Calcular</button>
    <div id="resultado"></div>

    <script>
      const campoAlunos = document.querySelector("#alunos");
      const campoLugares = document.querySelector("#lugares");
      const botao = document.querySelector("#calcular");
      const resultado = document.querySelector("#resultado");

      function calcular() {
        if (campoAlunos.value === "" || campoLugares.value === "") {
          resultado.textContent = "Preencha os dois campos.";
          return;
        }
        const N = Number(campoAlunos.value);
        const C = Number(campoLugares.value);
        if (N < 1 || C < 1) {
          resultado.textContent = "Os valores precisam ser maiores que zero.";
          return;
        }
        const onibus = Math.floor((N + C - 1) / C);
        resultado.textContent = "São necessários " + onibus + " ônibus.";
      }

      botao.addEventListener("click", calcular);
    </script>
  </body>
</html>
```

Digitando 90 e 40 e clicando em **Calcular**, a `div` passa a mostrar `São necessários 3 ônibus.`

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `<script>` ... `</script>` | O JavaScript da página. Fica no **fim** do `body`, para que todos os elementos já existam quando o código procurar por eles. |
| `const campoAlunos = document.querySelector("#alunos");` | Guarda o **elemento** (não o valor!) numa constante. O elemento é sempre o mesmo; o valor dele é que muda. |
| `function calcular() { ... }` | Tudo o que deve acontecer a cada clique. |
| `campoAlunos.value === ""` | Campo vazio? O `value` é lido **dentro** da função, no momento do clique, para pegar o que está digitado agora. |
| `return;` | Encerra a função sem devolver nada. Aqui funciona como "pare por aqui": a mensagem já foi mostrada. |
| `Math.floor((N + C - 1) / C)` | A fórmula do capítulo 5. |
| `resultado.textContent = ...` | O "escreva" da página: substitui o texto da `div`. Cada clique **troca** o texto, não acrescenta. |
| `botao.addEventListener("click", calcular);` | Liga o clique à função. Esta linha executa uma vez, quando a página carrega; depois disso, o programa fica **esperando**. |

> **Curiosidade:** o programa da página não tem um "fim" como o `inicio` do Portugol. Depois de executar o `<script>`, ele fica parado, e só volta a executar quando um evento acontece. Esse jeito de programar se chama **programação orientada a eventos**, e é como funcionam praticamente todos os aplicativos com botões, do celular ao caixa eletrônico.

---

## 19.4 Um pouco de CSS

O **CSS** é a linguagem que descreve a **aparência** da página: cores, tamanhos, espaçamentos. Ele vai num elemento `<style>`, dentro do `<head>`:

```html nao-executar
<style>
  body {
    font-family: sans-serif;
    max-width: 400px;
    margin: 40px auto;
  }
  input, button {
    font-size: 1.1em;
    padding: 6px;
  }
  button {
    background: #2e7d32;
    color: white;
    border: none;
    cursor: pointer;
  }
  #resultado {
    margin-top: 16px;
    font-weight: bold;
  }
</style>
```

| Trecho | O que faz |
| --- | --- |
| `body { ... }` | Regras para o elemento `body`. Entre as chaves, pares `propriedade: valor;`. |
| `font-family: sans-serif;` | Uma fonte sem serifa, mais limpa na tela. |
| `max-width: 400px; margin: 40px auto;` | Limita a largura e centraliza o conteúdo. |
| `input, button { ... }` | A mesma regra para dois tipos de elemento. |
| `background: #2e7d32; color: white;` | Fundo verde e letra branca. `#2e7d32` é uma cor escrita em hexadecimal (vermelho, verde e azul). |
| `#resultado { ... }` | Regra para o elemento de `id="resultado"`: o mesmo `#` do `querySelector`. |

O JavaScript também pode mudar o estilo: `resultado.style.color = "red";` deixa o texto vermelho. É útil para destacar mensagens de erro.

> **Dica:** o CSS é um mundo à parte, com centenas de propriedades. Para este livro, o importante é a lógica; use as regras acima como ponto de partida e, quando quiser ir além, consulte o MDN (*developer.mozilla.org*), a referência gratuita mais usada por quem desenvolve para a web.

---

## Testes de mesa

Numa página, o teste de mesa acompanha o **DOM**: o que está nos campos e o que aparece na `div` depois de cada ação do usuário.

### Teste 1 – A calculadora a cada clique (Exemplo 19.1)

| Passo | Ação do usuário | alunos.value | lugares.value | Caminho em `calcular` | resultado.textContent |
| --- | --- | --- | --- | --- | --- |
| 1 | abre a página | `""` | `""` | (não executa) | `""` |
| 2 | clica em Calcular | `""` | `""` | campo vazio | `Preencha os dois campos.` |
| 3 | digita 90 e 40 | `"90"` | `"40"` | (não executa) | `Preencha os dois campos.` |
| 4 | clica em Calcular | `"90"` | `"40"` | N = 90, C = 40, ônibus = 3 | `São necessários 3 ônibus.` |
| 5 | troca 40 por 0 e clica | `"90"` | `"0"` | C < 1 | `Os valores precisam ser maiores que zero.` |
| 6 | troca 0 por 30 e clica | `"90"` | `"30"` | N = 90, C = 30, ônibus = 3 | `São necessários 3 ônibus.` |

Repare no passo 3: digitar **não** muda a `div`. Só o clique executa `calcular`.

### Teste 2 – Um contador de cliques

```html
<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <title>Presentes</title>
  </head>
  <body>
    <button id="mais">Chegou um aluno</button>
    <button id="zerar">Zerar</button>
    <div id="total">Presentes: 0</div>

    <script>
      let presentes = 0;
      const total = document.querySelector("#total");

      function chegou() {
        presentes++;
        total.textContent = "Presentes: " + presentes;
      }

      function zerar() {
        presentes = 0;
        total.textContent = "Presentes: 0";
      }

      document.querySelector("#mais").addEventListener("click", chegou);
      document.querySelector("#zerar").addEventListener("click", zerar);
    </script>
  </body>
</html>
```

Cliques: Chegou, Chegou, Chegou, Zerar, Chegou.

| Passo | Clique | Função executada | presentes | total.textContent |
| --- | --- | --- | --- | --- |
| 1 | (carregamento) | | 0 | `Presentes: 0` |
| 2 | Chegou | `chegou` | 1 | `Presentes: 1` |
| 3 | Chegou | `chegou` | 2 | `Presentes: 2` |
| 4 | Chegou | `chegou` | 3 | `Presentes: 3` |
| 5 | Zerar | `zerar` | 0 | `Presentes: 0` |
| 6 | Chegou | `chegou` | 1 | `Presentes: 1` |

A variável `presentes` é declarada **fora** das funções, por isso **guarda o valor entre um clique e outro**. É a variável global do capítulo 15. Se fosse declarada dentro de `chegou`, voltaria a 0 a cada clique, e a página mostraria sempre `Presentes: 1`.

---

## Erros comuns

**1. Esquecer o # no querySelector.**
`document.querySelector("resultado")` procura um elemento chamado `<resultado>`, que não existe, e devolve `null`. Na linha seguinte, `null.textContent` dá `TypeError: Cannot set properties of null`.
**Como corrigir:** `"#resultado"`. Abra o console do navegador (F12): o erro aparece lá, com o número da linha.

**2. Colocar o script antes dos elementos.**
Com o `<script>` no `<head>`, o `querySelector` executa antes de os campos existirem e devolve `null`.
**Como corrigir:** `<script>` no fim do `body`.

**3. Chamar a função no addEventListener.**
`botao.addEventListener("click", calcular());` executa `calcular` uma vez, no carregamento, e entrega ao navegador o **resultado** (`undefined`), não a função. O botão não faz nada.
**Como corrigir:** `addEventListener("click", calcular)`, sem parênteses.

**4. Ler o value fora da função.**
`const N = Number(campoAlunos.value);` no início do script lê o campo quando a página abre, ainda vazio: N fica 0 para sempre.
**Como corrigir:** leia os valores **dentro** da função do evento.

**5. Esquecer a conversão.**
`campoAlunos.value + 1` com 90 no campo dá `"901"`. É o `"7" + "8"` do capítulo 16.
**Como corrigir:** `Number(campoAlunos.value)`.

**6. Confiar no Number para campo vazio.**
`Number("")` é 0. A conta "funciona" com um valor que o usuário nunca digitou.
**Como corrigir:** teste `campo.value === ""` antes.

**7. Usar value numa div ou textContent num input.**
A `div` não tem `value`; o texto que o usuário digita num `input` não fica em `textContent`.
**Como corrigir:** `input` → `value`; `div`, `p`, `h1` → `textContent`.

**8. Repetir o mesmo id em dois elementos.**
O `querySelector` devolve só o **primeiro**; o segundo nunca é encontrado.
**Como corrigir:** cada `id` é único na página.

---

## Para pensar

A Bia queria mostrar o **histórico** de cálculos: cada clique acrescentaria uma linha nova, sem apagar as anteriores. Ela trocou

```javascript nao-executar
resultado.textContent = "São necessários " + onibus + " ônibus.";
```

por

```javascript nao-executar
resultado.textContent = resultado.textContent + onibus + " ônibus; ";
```

Faça o teste de mesa de três cliques, com 90 e 40, depois 80 e 40, depois 1 e 50. O que a `div` mostra no fim? Que padrão do capítulo 9 é esse?

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

Nos exercícios, escreva a página completa: HTML, `<script>` e, se quiser, CSS. No gabarito, mostramos só o `body`; o `head` é o mesmo do Exemplo 19.1.

### Fixação

**1.** Para cada item, diga se é HTML, CSS ou JavaScript: a) `<button id="ok">OK</button>` b) `color: red;` c) `document.querySelector("#ok")` d) `<div id="saida"></div>` e) `#saida { font-weight: bold; }`

**2.** Qual é o valor de `x` em cada caso, se o campo `#idade` contém o texto `17`? a) `const x = document.querySelector("#idade").value;` b) `const x = Number(document.querySelector("#idade").value) + 1;` c) `const x = document.querySelector("#idade").value + 1;`

**3.** Encontre os três erros:

```javascript nao-executar
const saida = document.querySelector("saida");
function mostrar() {
  saida.value = "Olá!";
}
document.querySelector("#botao").addEventListener("click", mostrar());
```

**4.** Escreva o CSS que deixa todos os botões com fundo azul (`blue`), letra branca e a `div` de `id="saida"` com letra tamanho `1.5em`.

### Aplicação

**5.** Faça uma página com um campo de nome e um botão **Cumprimentar**, que mostra `Olá, <nome>!` numa `div`. Com o campo vazio, mostre `Digite seu nome.`

**6.** Faça a página da média: três campos de nota e um botão; a `div` mostra a média com uma casa decimal (use `toFixed(1)`, que devolve o número como texto com uma casa).

**7.** Acrescente ao exercício 6 a situação do aluno (Aprovado, Recuperação, Reprovado) e deixe o texto verde para aprovado e vermelho para reprovado, com `style.color`.

**8.** Faça um conversor de temperatura com um campo e **dois** botões: "Para Fahrenheit" e "Para Celsius". Cada botão tem a sua função.

**9.** Faça o placar de um jogo do recreio: dois botões "+1 Time A" e "+1 Time B" e uma `div` com o placar no formato `A 2 x 1 B`.

### Desafio

**10.** Faça a página do jogo de adivinhação: o número é sorteado quando a página carrega; a cada clique em **Chutar**, a `div` mostra "Mais alto", "Mais baixo" ou "Acertou em N tentativas!".

**11.** Faça uma página de lista de compras: um campo e um botão **Adicionar** que guarda o item num array e mostra, numa `div`, todos os itens separados por vírgula e a quantidade.

**12.** Em vez de um botão, use o evento `"input"` do campo, que acontece a cada tecla: faça uma página que mostra o dobro do número **enquanto** o usuário digita.

**13.** A coordenação quer que, depois do cálculo do ônibus, o campo de alunos fique vazio e pronto para o próximo cálculo. Pesquise o que fazem `campo.value = ""` e `campo.focus()` e acrescente isso ao Exemplo 19.1.

---

## Problemas estilo olimpíada

Numa página, a "entrada" é o que o usuário digita nos campos, e a "saída" é o texto exato que aparece na área de resultado depois do clique. Os enunciados abaixo seguem esse formato, e o seu programa deve produzir a saída **exatamente** como mostrada, como faria um juiz automático que testa a página.

### Problema 1 – Ano bissexto na página

- **Tarefa:** fazer uma página com um campo `#ano`, um botão `#verificar` e uma `div` `#resposta`. Ao clicar, a `div` diz se o ano é bissexto (regra do capítulo 7).
- **Entrada:** o texto do campo `#ano` no momento do clique.
- **Saída:** o `textContent` da `div` `#resposta`: `A é bissexto` ou `A não é bissexto`, com o ano no lugar de A; ou `Digite um ano` se o campo estiver vazio.
- **Restrições:** quando preenchido, o campo contém um inteiro entre 1583 e 9999.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `2024` | `2024 é bissexto` |
| 2 | `1900` | `1900 não é bissexto` |
| 3 | (vazio) | `Digite um ano` |

### Problema 2 – Placar do recreio

- **Tarefa:** fazer uma página com os botões `#golA`, `#golB` e `#zerar` e uma `div` `#placar`. Cada gol soma 1 ao time; zerar volta tudo a 0.
- **Entrada:** uma sequência de cliques.
- **Saída:** o `textContent` da `div` `#placar` depois do último clique, no formato `A x B`, com os gols de cada time. Ao abrir a página, a `div` mostra `0 x 0`.
- **Restrições:** no máximo 100 cliques.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `golA`, `golB`, `golA` | `2 x 1` |
| 2 | `golA`, `zerar`, `golB` | `0 x 1` |
| 3 | (nenhum clique) | `0 x 0` |

### Problema 3 – Lista de chamada

- **Tarefa:** fazer uma página com um campo `#nome`, um botão `#adicionar` e uma `div` `#lista`. Cada clique com o campo preenchido acrescenta o nome à lista; com o campo vazio, nada muda. Depois de cada clique, o campo fica vazio.
- **Entrada:** uma sequência de pares (texto do campo, clique).
- **Saída:** o `textContent` da `div` `#lista` depois do último clique: `N aluno(s): ` seguido dos nomes na ordem em que foram adicionados, separados por `, `. Antes do primeiro nome, a `div` mostra `0 aluno(s): `.
- **Restrições:** no máximo 50 nomes; cada nome tem até 30 caracteres.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `Ana` + clique, `Bia` + clique | `2 aluno(s): Ana, Bia` |
| 2 | `Caio` + clique, (vazio) + clique | `1 aluno(s): Caio` |

---

## Resumo do capítulo

- A página tem três camadas: **HTML** (o conteúdo), **CSS** (a aparência) e **JavaScript** (o comportamento).
- `document.querySelector("#id")` encontra um elemento; `input.value` lê o que foi digitado (sempre texto); `elemento.textContent = ...` escreve na tela.
- `botao.addEventListener("click", funcao)` liga um clique a uma função, passada **sem parênteses**. O programa fica esperando os eventos.
- Leia os campos **dentro** da função do evento; confira o campo vazio antes do `Number`, porque `Number("")` é 0.
- Variáveis que precisam durar entre um clique e outro ficam **fora** das funções.
- O teste de mesa de uma página acompanha, passo a passo, cada ação do usuário e o que muda no DOM.

---

## Gabarito comentado

**Para pensar.**

| Passo | Clique com | onibus | resultado.textContent (depois) |
| --- | --- | --- | --- |
| 1 | (carregamento) | | `""` |
| 2 | 90 e 40 | 3 | `3 ônibus; ` |
| 3 | 80 e 40 | 2 | `3 ônibus; 2 ônibus; ` |
| 4 | 1 e 50 | 1 | `3 ônibus; 2 ônibus; 1 ônibus; ` |

É o padrão do **acumulador** (capítulo 9), aplicado a texto: o novo valor é o valor antigo mais um pedaço. Para cada cálculo ficar numa linha, uma forma simples é usar um elemento `<ul>` e acrescentar `<li>`, assunto que você encontra no MDN ao pesquisar `createElement`.

**1.** a) HTML b) CSS c) JavaScript d) HTML e) CSS

**2.** a) `"17"` (texto) b) `18` c) `"171"`

**3.** Falta o `#` em `"saida"`; uma `div` usa `textContent`, não `value`; `mostrar()` com parênteses no `addEventListener`. Correção:

```javascript nao-executar
const saida = document.querySelector("#saida");
function mostrar() {
  saida.textContent = "Olá!";
}
document.querySelector("#botao").addEventListener("click", mostrar);
```

**4.**

```html nao-executar
<style>
  button {
    background: blue;
    color: white;
  }
  #saida {
    font-size: 1.5em;
  }
</style>
```

**5.**

```html
<body>
  <input id="nome">
  <button id="cumprimentar">Cumprimentar</button>
  <div id="saida"></div>
  <script>
    const campoNome = document.querySelector("#nome");
    const saida = document.querySelector("#saida");

    function cumprimentar() {
      if (campoNome.value === "") {
        saida.textContent = "Digite seu nome.";
      } else {
        saida.textContent = "Olá, " + campoNome.value + "!";
      }
    }

    document.querySelector("#cumprimentar").addEventListener("click", cumprimentar);
  </script>
</body>
```

Com `Bia`, a `div` mostra `Olá, Bia!`. Comentário: sem `type`, o `input` aceita qualquer texto.

**6.** A solução abaixo já inclui o exercício 7. Sem a parte da situação e das cores, ela é a resposta do 6.

**7.**

```html
<body>
  <input id="n1" type="number">
  <input id="n2" type="number">
  <input id="n3" type="number">
  <button id="calcular">Calcular</button>
  <div id="saida"></div>
  <script>
    const saida = document.querySelector("#saida");

    function calcular() {
      const n1 = Number(document.querySelector("#n1").value);
      const n2 = Number(document.querySelector("#n2").value);
      const n3 = Number(document.querySelector("#n3").value);
      const media = (n1 + n2 + n3) / 3;

      let situacao;
      if (media >= 7) {
        situacao = "Aprovado";
        saida.style.color = "green";
      } else if (media >= 5) {
        situacao = "Recuperação";
        saida.style.color = "black";
      } else {
        situacao = "Reprovado";
        saida.style.color = "red";
      }
      saida.textContent = "Média " + media.toFixed(1) + ": " + situacao;
    }

    document.querySelector("#calcular").addEventListener("click", calcular);
  </script>
</body>
```

Com 8, 6.5 e 9, a `div` mostra `Média 7.8: Aprovado`, em verde. Comentário: o `toFixed(1)` usa ponto decimal, como o `escreva` do Portugol. A cor da recuperação é definida também, para que um aprovado seguido de uma recuperação não continue verde.

**8.**

```html
<body>
  <input id="temp" type="number">
  <button id="paraF">Para Fahrenheit</button>
  <button id="paraC">Para Celsius</button>
  <div id="saida"></div>
  <script>
    const campo = document.querySelector("#temp");
    const saida = document.querySelector("#saida");

    function paraFahrenheit() {
      const c = Number(campo.value);
      saida.textContent = c + " °C = " + (c * 9 / 5 + 32) + " °F";
    }

    function paraCelsius() {
      const f = Number(campo.value);
      saida.textContent = f + " °F = " + ((f - 32) * 5 / 9) + " °C";
    }

    document.querySelector("#paraF").addEventListener("click", paraFahrenheit);
    document.querySelector("#paraC").addEventListener("click", paraCelsius);
  </script>
</body>
```

Com 100 e **Para Fahrenheit**, a `div` mostra `100 °C = 212 °F`. Comentário: os parênteses em volta das contas são obrigatórios: sem eles, o `+` juntaria textos antes de fazer a soma.

**9.** É o Problema 2 com outro formato de saída: troque a linha que escreve o placar por `placar.textContent = "A " + golsA + " x " + golsB + " B";`.

**10.**

```html
<body>
  <input id="chute" type="number">
  <button id="chutar">Chutar</button>
  <div id="saida"></div>
  <script>
    const secreto = Math.floor(Math.random() * 100) + 1;
    let tentativas = 0;
    const saida = document.querySelector("#saida");

    function chutar() {
      const palpite = Number(document.querySelector("#chute").value);
      tentativas++;
      if (palpite < secreto) {
        saida.textContent = "Mais alto";
      } else if (palpite > secreto) {
        saida.textContent = "Mais baixo";
      } else {
        saida.textContent = "Acertou em " + tentativas + " tentativas!";
      }
    }

    document.querySelector("#chutar").addEventListener("click", chutar);
  </script>
</body>
```

Comentário: o sorteio fica **fora** da função, para acontecer uma vez só; dentro, cada clique sortearia outro número. Compare com o capítulo 17: não há `do...while`, porque quem repete agora é o usuário, clicando.

**11.**

```html
<body>
  <input id="item">
  <button id="adicionar">Adicionar</button>
  <div id="saida"></div>
  <script>
    const itens = [];
    const campo = document.querySelector("#item");
    const saida = document.querySelector("#saida");

    function adicionar() {
      if (campo.value !== "") {
        itens.push(campo.value);
      }
      saida.textContent = itens.length + " item(ns): " + itens.join(", ");
    }

    document.querySelector("#adicionar").addEventListener("click", adicionar);
  </script>
</body>
```

Com `pão` e depois `leite`, a `div` mostra `2 item(ns): pão, leite`.

**12.**

```html
<body>
  <input id="numero" type="number">
  <div id="saida"></div>
  <script>
    const campo = document.querySelector("#numero");
    const saida = document.querySelector("#saida");

    function mostrarDobro() {
      saida.textContent = "Dobro: " + Number(campo.value) * 2;
    }

    campo.addEventListener("input", mostrarDobro);
  </script>
</body>
```

Digitando `2` e depois `1` (o campo fica com `21`), a `div` mostra `Dobro: 4` e depois `Dobro: 42`. Comentário: o evento é do **campo**, não de um botão.

**13.** Acrescente ao fim da função `calcular`, depois de mostrar o resultado:

```javascript nao-executar
campoAlunos.value = "";
campoAlunos.focus();
```

Atribuir ao `value` troca o que está no campo; `focus()` coloca o cursor nele, para o usuário já digitar o próximo número.

### Problemas estilo olimpíada

**Problema 1.**

```html
<body>
  <input id="ano" type="number">
  <button id="verificar">Verificar</button>
  <div id="resposta"></div>
  <script>
    const campoAno = document.querySelector("#ano");
    const resposta = document.querySelector("#resposta");

    function bissexto(a) {
      return (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0;
    }

    function verificar() {
      if (campoAno.value === "") {
        resposta.textContent = "Digite um ano";
        return;
      }
      const A = Number(campoAno.value);
      if (bissexto(A)) {
        resposta.textContent = A + " é bissexto";
      } else {
        resposta.textContent = A + " não é bissexto";
      }
    }

    document.querySelector("#verificar").addEventListener("click", verificar);
  </script>
</body>
```

| Passo | Ação | ano.value | bissexto(A) | resposta.textContent |
| --- | --- | --- | --- | --- |
| 1 | clica com o campo vazio | `""` | (não chama) | `Digite um ano` |
| 2 | digita 2024 e clica | `"2024"` | true | `2024 é bissexto` |
| 3 | troca por 1900 e clica | `"1900"` | false | `1900 não é bissexto` |

Comentário: a função `bissexto` devolve diretamente o resultado da condição, que já é `true` ou `false`; não é preciso um `if` dentro dela.

**Problema 2.**

```html
<body>
  <button id="golA">Gol do A</button>
  <button id="golB">Gol do B</button>
  <button id="zerar">Zerar</button>
  <div id="placar">0 x 0</div>
  <script>
    let golsA = 0;
    let golsB = 0;
    const placar = document.querySelector("#placar");

    function mostrar() {
      placar.textContent = golsA + " x " + golsB;
    }

    document.querySelector("#golA").addEventListener("click", () => {
      golsA++;
      mostrar();
    });
    document.querySelector("#golB").addEventListener("click", () => {
      golsB++;
      mostrar();
    });
    document.querySelector("#zerar").addEventListener("click", () => {
      golsA = 0;
      golsB = 0;
      mostrar();
    });
  </script>
</body>
```

Teste de mesa com o exemplo 2:

| Passo | Clique | golsA | golsB | placar.textContent |
| --- | --- | --- | --- | --- |
| 1 | (carregamento) | 0 | 0 | `0 x 0` |
| 2 | golA | 1 | 0 | `1 x 0` |
| 3 | zerar | 0 | 0 | `0 x 0` |
| 4 | golB | 0 | 1 | `0 x 1` |

Comentário: as funções curtas de cada botão foram escritas como **funções de seta** direto no `addEventListener` (capítulo 18). A função `mostrar` evita repetir a montagem do placar três vezes. Os gols ficam fora das funções para durar entre os cliques.

**Problema 3.**

```html
<body>
  <input id="nome">
  <button id="adicionar">Adicionar</button>
  <div id="lista">0 aluno(s): </div>
  <script>
    const nomes = [];
    const campoNome = document.querySelector("#nome");
    const lista = document.querySelector("#lista");

    function adicionar() {
      if (campoNome.value !== "") {
        nomes.push(campoNome.value);
      }
      lista.textContent = nomes.length + " aluno(s): " + nomes.join(", ");
      campoNome.value = "";
    }

    document.querySelector("#adicionar").addEventListener("click", adicionar);
  </script>
</body>
```

Teste de mesa com o exemplo 2:

| Passo | Ação | nome.value (antes do clique) | nomes | lista.textContent | nome.value (depois) |
| --- | --- | --- | --- | --- | --- |
| 1 | (carregamento) | `""` | [] | `0 aluno(s): ` | `""` |
| 2 | digita Caio e clica | `"Caio"` | ["Caio"] | `1 aluno(s): Caio` | `""` |
| 3 | clica com o campo vazio | `""` | ["Caio"] | `1 aluno(s): Caio` | `""` |

Comentário: o array `nomes` é `const`, mas cresce com `push`: o `const` impede trocar o array, não alterar o conteúdo (capítulo 18). O `join(", ")` só põe a vírgula **entre** os nomes, então não sobra vírgula no fim.
