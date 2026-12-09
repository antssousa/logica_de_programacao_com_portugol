# Capítulo 20 – Projeto final integrador

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Transformar** uma lista de requisitos em funções, variáveis e elementos de página.
2. **Planejar** um sistema em Portugol e traduzi-lo, parte por parte, para uma página com JavaScript.
3. **Construir** o sistema em etapas pequenas, testando cada etapa antes de seguir.
4. **Testar** o sistema com casos escolhidos de propósito, inclusive os casos-limite, e registrar os resultados em testes de mesa.

---

## Situação-problema: o Sistema de Notas da Turma 1A

Desde o capítulo 1, o "Sistema de Notas da Turma 1A" cresceu aos pedaços: a média (capítulo 4), a leitura do teclado (capítulo 5), a situação do aluno (capítulos 6 e 7), o menu (capítulos 8 e 10), os vetores da turma (capítulo 12), o boletim com funções (capítulo 15), a página (capítulo 19).

A professora Helena juntou a turma:

> — Agora é a hora de montar tudo numa coisa só. Quero usar na próxima reunião de pais: eu lanço as notas de cada aluno, e a página mostra o boletim da turma e o resumo, tudo na hora.

A Bia abriu um arquivo novo e começou a digitar `<!DOCTYPE html>`. A professora a interrompeu:

> — Calma. Quem começa digitando código termina apagando código. Primeiro: o que exatamente o sistema precisa fazer?

O Caio, que já tinha apagado muito código ao longo do ano, concordou com a cabeça.

---

## 20.1 Requisitos

Um **requisito** é uma frase que descreve algo que o sistema **deve fazer**, de um jeito que dê para conferir depois. A professora e a turma chegaram a esta lista:

| Código | Requisito |
| --- | --- |
| R1 | Lançar um aluno com nome, três notas (de 0 a 10) e frequência (de 0 a 100%). |
| R2 | Recusar o lançamento, com uma mensagem clara, se o nome estiver vazio ou algum número estiver fora da faixa. |
| R3 | Calcular a média do aluno: a média aritmética das três notas. |
| R4 | Definir a situação: frequência abaixo de 75% é **Reprovado por falta**; senão, média a partir de 7 é **Aprovado**, a partir de 5 é **Recuperação**, abaixo de 5 é **Reprovado por nota**. |
| R5 | Mostrar o boletim da turma: uma linha por aluno, com nome, média (uma casa decimal) e situação, na ordem do lançamento. |
| R6 | Mostrar o resumo: quantidade de alunos, média da turma, quantos em cada situação e o nome de quem teve a maior média. |
| R7 | Atualizar o boletim e o resumo a cada lançamento, sem recarregar a página. |

> **Dica:** um bom requisito responde "como eu confiro que isso está funcionando?". "O sistema deve ser fácil de usar" não é conferível; "o sistema deve recusar nota 11 com uma mensagem" é.

Repare no que **não** está na lista: editar um aluno, guardar os dados depois de fechar a página, imprimir. Ficam como melhorias (seção 20.4 e exercícios). Saber o que fica de fora é parte do planejamento.

---

## 20.2 Planejando: do algoritmo em Portugol para a página

O coração do sistema (R3 e R4) não tem nada de página: é lógica pura. Por isso, a professora pediu que ele fosse escrito primeiro em Portugol, onde a turma já sabe testar tudo. Os dados estão fixos no código para que o teste seja sempre o mesmo.

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	const inteiro FREQUENCIA_MINIMA = 75

	funcao real media(real n1, real n2, real n3)
	{
		retorne (n1 + n2 + n3) / 3
	}

	funcao cadeia situacao(real m, inteiro frequencia)
	{
		se (frequencia < FREQUENCIA_MINIMA)
		{
			retorne "Reprovado por falta"
		}
		senao se (m >= 7)
		{
			retorne "Aprovado"
		}
		senao se (m >= 5)
		{
			retorne "Recuperação"
		}
		retorne "Reprovado por nota"
	}

	funcao inicio()
	{
		cadeia nomes[4] = {"Ana", "Bia", "Caio", "Davi"}
		real notas[4][3] = {{8.0, 7.0, 9.0}, {10.0, 9.5, 9.0}, {6.0, 5.0, 4.0}, {9.0, 9.0, 8.0}}
		inteiro frequencias[4] = {90, 100, 80, 60}

		para (inteiro i = 0; i < 4; i++)
		{
			real m = media(notas[i][0], notas[i][1], notas[i][2])
			escreva(nomes[i], " | ", mat.arredondar(m, 1), " | ", situacao(m, frequencias[i]), "\n")
		}
	}
}
```

Saída:

```text
Ana | 8.0 | Aprovado
Bia | 9.5 | Aprovado
Caio | 5.0 | Recuperação
Davi | 8.7 | Reprovado por falta
```

Com a lógica testada, o plano da página é uma tabela de "de → para":

| Parte | Em Portugol | Na página |
| --- | --- | --- |
| Entrada (R1) | `leia(...)` | cinco `input` e um botão **Lançar** |
| Validação (R2) | `faca...enquanto` repetindo a leitura | `if` no clique; mensagem numa `div` e `return` |
| Média e situação (R3, R4) | `funcao media`, `funcao situacao` | as mesmas funções, traduzidas |
| Dados da turma | vetores `nomes`, `medias`, `situacoes` com tamanho fixo | arrays com `push` |
| Boletim (R5) | `para` com `escreva` | `for` montando linhas de texto num `<pre>` |
| Resumo (R6) | contadores e "maior" (capítulos 9 e 12) | os mesmos contadores, numa função `resumo()` |
| Atualizar (R7) | (não existe: o programa terminava) | uma função `atualizar()` chamada a cada lançamento |

**Explicação linha a linha (do programa em Portugol):**

| Linha | O que faz |
| --- | --- |
| `funcao cadeia situacao(real m, inteiro frequencia)` | Devolve o texto da situação. Testar a frequência primeiro é o que faz o Davi, com média 8.7, sair como "Reprovado por falta" (R4). |
| `retorne "Reprovado por nota"` | Último caso, alcançado quando nenhum `retorne` anterior executou. |
| `real notas[4][3] = {...}` | Uma linha por aluno, uma coluna por prova (capítulo 13). |
| `media(notas[i][0], notas[i][1], notas[i][2])` | Passa as três notas da linha `i`. |
| `mat.arredondar(m, 1)` | Uma casa decimal, como pede o R5. |

> **Atenção:** os quatro alunos foram escolhidos **de propósito**: um de cada situação, e o Davi testa a regra mais traiçoeira (nota boa, frequência baixa). Escolher os dados de teste é tão importante quanto escrever o código.

---

## 20.3 Construindo passo a passo

A página foi construída em quatro etapas. Ao fim de cada uma, a turma abria a página e conferia se o que já existia funcionava. Abaixo está o resultado final; os comentários `// Etapa N` mostram onde cada etapa começou.

**Exemplo 20.1 – O Sistema de Notas da Turma 1A na web**

```html
<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <title>Turma 1A</title>
    <style>
      body { font-family: sans-serif; max-width: 600px; margin: 30px auto; }
      input { width: 70px; margin: 2px; }
      #nome { width: 150px; }
      #mensagem { color: red; min-height: 1.2em; }
      pre { background: #f4f4f4; padding: 10px; }
    </style>
  </head>
  <body>
    <h1>Sistema de Notas da Turma 1A</h1>

    <input id="nome" placeholder="Nome">
    <input id="n1" type="number" placeholder="Nota 1">
    <input id="n2" type="number" placeholder="Nota 2">
    <input id="n3" type="number" placeholder="Nota 3">
    <input id="freq" type="number" placeholder="Freq. %">
    <button id="lancar">Lançar</button>
    <div id="mensagem"></div>

    <h2>Boletim</h2>
    <pre id="boletim">Nenhum aluno lançado.</pre>

    <h2>Resumo</h2>
    <pre id="resumo"></pre>

    <script>
      // Etapa 1: a lógica, traduzida do Portugol
      const FREQUENCIA_MINIMA = 75;

      function media(n1, n2, n3) {
        return (n1 + n2 + n3) / 3;
      }

      function situacao(m, frequencia) {
        if (frequencia < FREQUENCIA_MINIMA) {
          return "Reprovado por falta";
        } else if (m >= 7) {
          return "Aprovado";
        } else if (m >= 5) {
          return "Recuperação";
        }
        return "Reprovado por nota";
      }

      // Etapa 2: os dados da turma
      const nomes = [];
      const medias = [];
      const situacoes = [];

      // Etapa 3: boletim e resumo
      function boletim() {
        let texto = "";
        for (let i = 0; i < nomes.length; i++) {
          texto = texto + nomes[i] + " | " + medias[i].toFixed(1) + " | " + situacoes[i] + "\n";
        }
        return texto;
      }

      function contar(s) {
        let c = 0;
        for (const x of situacoes) {
          if (x === s) {
            c++;
          }
        }
        return c;
      }

      function resumo() {
        let soma = 0;
        let melhor = 0;
        for (let i = 0; i < medias.length; i++) {
          soma = soma + medias[i];
          if (medias[i] > medias[melhor]) {
            melhor = i;
          }
        }
        return "Alunos: " + nomes.length + "\n" +
          "Média da turma: " + (soma / medias.length).toFixed(1) + "\n" +
          "Aprovados: " + contar("Aprovado") + "\n" +
          "Recuperação: " + contar("Recuperação") + "\n" +
          "Reprovados por nota: " + contar("Reprovado por nota") + "\n" +
          "Reprovados por falta: " + contar("Reprovado por falta") + "\n" +
          "Maior média: " + nomes[melhor];
      }

      function atualizar() {
        document.querySelector("#boletim").textContent = boletim();
        document.querySelector("#resumo").textContent = resumo();
      }

      // Etapa 4: o clique, com validação
      const mensagem = document.querySelector("#mensagem");

      function lerNumero(id, minimo, maximo) {
        const campo = document.querySelector(id);
        if (campo.value === "") {
          return NaN;
        }
        const x = Number(campo.value);
        if (x < minimo || x > maximo) {
          return NaN;
        }
        return x;
      }

      function lancar() {
        const nome = document.querySelector("#nome").value;
        const n1 = lerNumero("#n1", 0, 10);
        const n2 = lerNumero("#n2", 0, 10);
        const n3 = lerNumero("#n3", 0, 10);
        const freq = lerNumero("#freq", 0, 100);

        if (nome === "") {
          mensagem.textContent = "Digite o nome do aluno.";
          return;
        }
        if (Number.isNaN(n1) || Number.isNaN(n2) || Number.isNaN(n3)) {
          mensagem.textContent = "As notas devem estar entre 0 e 10.";
          return;
        }
        if (Number.isNaN(freq)) {
          mensagem.textContent = "A frequência deve estar entre 0 e 100.";
          return;
        }

        const m = media(n1, n2, n3);
        nomes.push(nome);
        medias.push(m);
        situacoes.push(situacao(m, freq));
        mensagem.textContent = "";
        atualizar();
      }

      document.querySelector("#lancar").addEventListener("click", lancar);
    </script>
  </body>
</html>
```

Depois de lançar os quatro alunos da seção 20.2, o boletim mostra:

```text
Ana | 8.0 | Aprovado
Bia | 9.5 | Aprovado
Caio | 5.0 | Recuperação
Davi | 8.7 | Reprovado por falta
```

E o resumo:

```text
Alunos: 4
Média da turma: 7.8
Aprovados: 2
Recuperação: 1
Reprovados por nota: 0
Reprovados por falta: 1
Maior média: Bia
```

As mesmas saídas do Portugol: a tradução não mudou a lógica.

**Explicação linha a linha:**

| Trecho | O que faz |
| --- | --- |
| `<pre id="boletim">` | O `pre` mostra o texto **como está**, respeitando as quebras de linha `"\n"`. Numa `div`, as linhas apareceriam todas juntas. |
| `placeholder="Nota 1"` | O texto cinza que aparece no campo vazio, para o usuário saber o que digitar. |
| Etapa 1 | `media` e `situacao` são cópias diretas das funções em Portugol, sem tipos. |
| Etapa 2 | Três **arrays paralelos**: a posição `i` de cada um fala do mesmo aluno, como os vetores do capítulo 12. |
| `boletim()` | Monta o texto inteiro com um acumulador de texto e o **devolve**; quem decide onde mostrar é `atualizar`. |
| `contar(s)` | Conta quantas vezes a situação `s` aparece: é o exercício 7 do capítulo 18. |
| `resumo()` | Soma e "maior" num só laço. `melhor` guarda o **índice** da maior média, para depois pegar o nome. Com `>` estrito, no empate fica o primeiro lançado. |
| `lerNumero(id, minimo, maximo)` | Lê, confere vazio e faixa, e devolve o número ou `NaN` para "inválido". Evita repetir a mesma validação quatro vezes. |
| `Number.isNaN(n1)` | A forma certa de testar `NaN`. `n1 === NaN` é **sempre** `false`, porque `NaN` não é igual nem a si mesmo. |
| `return;` nos `if` | Se algo é inválido, mostra a mensagem e sai, **sem** lançar o aluno (R2). |
| `atualizar()` | Redesenha boletim e resumo a cada lançamento (R7). |

> **Curiosidade:** separar "calcular" (`boletim`, `resumo`, que devolvem texto) de "mostrar" (`atualizar`, que mexe no DOM) é uma prática que profissionais seguem em sistemas enormes. A vantagem aparece já aqui: as funções de cálculo podem ser testadas no console, sem página nenhuma.

---

## 20.4 Testando e melhorando

### Plano de testes

Para cada requisito, pelo menos um caso de teste:

| Caso | Entrada | Requisito | Esperado |
| --- | --- | --- | --- |
| T1 | os quatro alunos da seção 20.2 | R1, R3 a R7 | boletim e resumo da seção 20.3 |
| T2 | nome vazio | R2 | `Digite o nome do aluno.`, nada lançado |
| T3 | nota 11 | R2 | `As notas devem estar entre 0 e 10.` |
| T4 | frequência 120 | R2 | `A frequência deve estar entre 0 e 100.` |
| T5 | notas 7, 7 e 7, frequência 75 | R4, limites | `Aprovado` (7 e 75 estão **dentro**) |
| T6 | notas 5, 5 e 5, frequência 74 | R4, limites | `Reprovado por falta` |
| T7 | notas 0, 0 e 0, frequência 100 | R1, limite | `Reprovado por nota`; nota 0 é válida |

Os casos T5 a T7 testam **limites**: os valores exatos onde a regra muda. É lá que moram os erros de `>` no lugar de `>=`.

> **Atenção:** o T7 pegou um erro na primeira versão do Caio, que testava `if (!n1)` para saber se a nota era inválida. Como 0 conta como falso (capítulo 17), a nota 0 era recusada. Por isso o sistema usa `NaN` e `Number.isNaN`.

### Melhorias possíveis

1. **Objetos.** Os três arrays paralelos podem virar um array de **objetos**, `{ nome: "Ana", media: 8, situacao: "Aprovado" }`, em que cada aluno é uma "ficha" com campos nomeados. É o próximo passo natural depois deste livro.
2. **Guardar os dados.** Ao fechar a página, tudo se perde. O navegador oferece o `localStorage`, que guarda textos entre uma visita e outra.
3. **Tabela de verdade.** O `<pre>` pode virar uma `<table>` montada com `document.createElement`.
4. **Ordenar o boletim** por média ou por nome (Problema 3).

---

## Testes de mesa

### Teste 1 – O DOM a cada lançamento

| Passo | Ação | nomes | medias | Mensagem | Primeira linha do resumo |
| --- | --- | --- | --- | --- | --- |
| 1 | abre a página | [] | [] | `""` | (vazio) |
| 2 | lança Ana (8, 7, 9, 90) | [Ana] | [8] | `""` | `Alunos: 1` |
| 3 | clica com nome vazio | [Ana] | [8] | `Digite o nome do aluno.` | `Alunos: 1` |
| 4 | lança Bia com nota 11 | [Ana] | [8] | `As notas devem estar entre 0 e 10.` | `Alunos: 1` |
| 5 | corrige e lança Bia (10, 9.5, 9, 100) | [Ana, Bia] | [8, 9.5] | `""` | `Alunos: 2` |

Nos passos 3 e 4, o `return` sai de `lancar` antes do `push` e do `atualizar`: os arrays e o resumo não mudam, só a mensagem.

### Teste 2 – O resumo com os quatro alunos

Dentro de `resumo()`, com `medias` = [8, 9.5, 5, 8.666…]:

| Passo | i | medias[i] | soma | medias[i] > medias[melhor]? | melhor |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 8 | 8 | 8 > 8? false | 0 |
| 2 | 1 | 9.5 | 17.5 | 9.5 > 8? true | 1 |
| 3 | 2 | 5 | 22.5 | 5 > 9.5? false | 1 |
| 4 | 3 | 8.666… | 31.166… | 8.666… > 9.5? false | 1 |

Média da turma: 31.166… / 4 = 7.79…, mostrada como `7.8`; maior média: `nomes[1]`, a Bia.

---

## Erros comuns

**1. Começar pelo código.**
Sem requisitos, não há como saber quando o sistema está pronto nem o que testar.
**Como corrigir:** escreva a lista de requisitos e os casos de teste antes.

**2. Construir tudo de uma vez.**
Com 150 linhas novas e um erro, ninguém sabe onde ele está.
**Como corrigir:** etapas pequenas, testando cada uma.

**3. Esquecer de atualizar a tela.**
O aluno entra no array, mas o boletim não muda.
**Como corrigir:** chame `atualizar()` ao fim de toda ação que altera os dados.

**4. Comparar com NaN usando ===.**
`if (n1 === NaN)` nunca é verdadeiro.
**Como corrigir:** `Number.isNaN(n1)`.

**5. Recusar valores válidos.**
`if (!n1)` recusa a nota 0.
**Como corrigir:** teste o campo vazio e a faixa explicitamente.

**6. Arrays paralelos desencontrados.**
Dar `push` em `nomes` antes da validação e em `medias` depois faz as posições deixarem de corresponder ao mesmo aluno.
**Como corrigir:** valide tudo primeiro; só depois faça todos os `push`, juntos.

**7. Testar só o "caminho feliz".**
Testar apenas alunos válidos e aprovados.
**Como corrigir:** um caso por regra e um por limite, como no plano de testes.

---

## Para pensar

O resumo calcula a média da turma como a média das **médias** dos alunos. A professora poderia, em vez disso, somar **todas as notas** de todos os alunos e dividir pelo total de notas. Com três notas por aluno, os dois cálculos dão sempre o mesmo resultado? E se alguns alunos tivessem duas notas e outros, três?

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Classifique cada frase como requisito conferível ou não: a) "O sistema deve ser bonito." b) "O sistema deve recusar frequência negativa." c) "O boletim deve mostrar a média com uma casa decimal." d) "O sistema deve ser rápido."

**2.** Para a regra "média a partir de 7 é Aprovado", quais valores de média você escolheria para testar o limite?

**3.** No Teste 1, o que aconteceria no passo 4 se o `push` de `nomes` estivesse **antes** das validações?

**4.** Por que `boletim()` e `resumo()` devolvem texto em vez de escrever direto na página?

### Aplicação

**5.** Acrescente ao sistema o requisito R8: "Depois de um lançamento válido, os cinco campos ficam vazios e o cursor volta ao nome."

**6.** Acrescente um botão **Desfazer** que remove o último aluno lançado. Pesquise o método `pop()` dos arrays.

**7.** Faça o resumo mostrar também a **menor** média e o nome de quem a teve.

**8.** Escreva, em JavaScript para o console, o teste automático das funções `media` e `situacao`: um programa que chama as funções com os casos T1 e T5 a T7 e mostra `OK` ou `FALHOU` para cada um.

**9.** O R2 aceita nota 7.25. Escreva o requisito e a validação para aceitar apenas notas com no máximo uma casa decimal (dica: `x * 10` precisa ser inteiro; `Number.isInteger`).

### Desafio

**10.** Troque os três arrays paralelos por um array de objetos (melhoria 1). Pesquise "objetos JavaScript" no MDN.

**11.** Faça os dados sobreviverem ao recarregar a página com `localStorage` (melhoria 2). Pesquise `localStorage.setItem`, `getItem` e `JSON.stringify`.

**12.** Acrescente ao sistema um botão **Ordenar por média**, usando a função do Problema 3.

**13.** Escreva o seu próprio projeto integrador: escolha um sistema pequeno da sua escola (biblioteca, cantina, campeonato), escreva de 5 a 7 requisitos, o plano de testes e construa-o em etapas.

---

## Problemas estilo olimpíada

As partes do sistema, no formato de juiz automático. Resolva em JavaScript para o console (com `prompt`) ou em Portugol (com `leia`).

### Problema 1 – Situação da turma

- **Tarefa:** contar quantos alunos estão em cada situação, com a regra R4.
- **Entrada:** a primeira linha contém o inteiro N. Depois, para cada aluno, quatro linhas: as três notas (reais) e a frequência (inteiro).
- **Saída:** uma linha com quatro inteiros separados por um espaço: aprovados, em recuperação, reprovados por nota e reprovados por falta.
- **Restrições:** 1 ≤ N ≤ 50; 0 ≤ nota ≤ 10; 0 ≤ frequência ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `4`<br>`8`<br>`7`<br>`9`<br>`90`<br>`10`<br>`9.5`<br>`9`<br>`100`<br>`6`<br>`5`<br>`4`<br>`80`<br>`9`<br>`9`<br>`8`<br>`60` | `2 1 0 1` |
| 2 | `2`<br>`7`<br>`7`<br>`7`<br>`75`<br>`0`<br>`0`<br>`0`<br>`100` | `1 0 1 0` |

### Problema 2 – Melhor aluno

- **Tarefa:** encontrar o aluno com a maior média.
- **Entrada:** a primeira linha contém o inteiro N. Depois, para cada aluno, quatro linhas: o nome (uma palavra) e as três notas.
- **Saída:** uma linha com o nome e a média com uma casa decimal, separados por um espaço. Em caso de empate, o que aparece primeiro na entrada.
- **Restrições:** 1 ≤ N ≤ 50; 0 ≤ nota ≤ 10.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`Ana`<br>`8`<br>`7`<br>`9`<br>`Bia`<br>`10`<br>`9.5`<br>`9`<br>`Caio`<br>`6`<br>`5`<br>`4` | `Bia 9.5` |
| 2 | `2`<br>`Davi`<br>`7`<br>`8`<br>`9`<br>`Eva`<br>`9`<br>`8`<br>`7` | `Davi 8.0` |

### Problema 3 – Ranking da turma

- **Tarefa:** ordenar os alunos da maior para a menor média. Em caso de empate, em ordem alfabética do nome.
- **Entrada:** a primeira linha contém o inteiro N. Depois, para cada aluno, duas linhas: o nome (uma palavra, só letras sem acento, começando com maiúscula) e a média (real).
- **Saída:** N linhas, cada uma com a posição, o nome e a média, separados por um espaço, na ordem do ranking. A média é mostrada como foi lida.
- **Restrições:** 1 ≤ N ≤ 50; 0 ≤ média ≤ 10.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `4`<br>`Caio`<br>`5`<br>`Ana`<br>`8`<br>`Davi`<br>`8`<br>`Bia`<br>`9.5` | `1 Bia 9.5`<br>`2 Ana 8`<br>`3 Davi 8`<br>`4 Caio 5` |
| 2 | `1`<br>`Eva`<br>`7` | `1 Eva 7` |

> **Dica:** use a ordenação por seleção do capítulo 12, com uma função `vemAntes(i, j)` que diz se o aluno `i` deve vir antes do aluno `j`. Em JavaScript, `"Ana" < "Davi"` compara textos em ordem alfabética.

---

## Resumo do capítulo

- Um sistema começa pelos **requisitos**: frases conferíveis sobre o que ele deve fazer, e sobre o que fica de fora.
- A lógica (cálculos e regras) pode ser escrita e testada primeiro em Portugol; a tradução para JavaScript é quase linha a linha.
- Construa em **etapas** pequenas: lógica, dados, exibição, eventos. Teste ao fim de cada uma.
- Separe funções que **calculam** (devolvem valores) de funções que **mostram** (mexem no DOM).
- Valide tudo antes de alterar os dados; use `Number.isNaN` para testar `NaN`.
- Um plano de testes tem um caso por requisito e casos nos **limites** de cada regra.

---

## Gabarito comentado

**Para pensar.** Com três notas por aluno, sim: a média das médias é (soma de cada aluno / 3) somada e dividida por N, que é igual à soma de todas as notas dividida por 3N. Com quantidades diferentes de notas, não. Exemplo: o aluno A tem as notas 10 e 10 (média 10); o aluno B tem 4, 4 e 4 (média 4).

| Passo | Cálculo | Conta | Resultado |
| --- | --- | --- | --- |
| 1 | média das médias | (10 + 4) / 2 | 7 |
| 2 | média de todas as notas | (10 + 10 + 4 + 4 + 4) / 5 | 6.4 |

Qual é a "certa" depende do que a escola decide: na primeira, cada **aluno** pesa igual; na segunda, cada **nota**. É uma decisão que vira requisito.

**1.** a) não conferível b) conferível c) conferível d) não conferível (seria conferível com um número: "deve mostrar o boletim em menos de 1 segundo").

**2.** 6.9 (ou um valor logo abaixo de 7), 7 exatamente e 7.1. O 7 é o mais importante: ele separa `>` de `>=`.

**3.** O nome da Bia entraria em `nomes`, mas a média não entraria em `medias`. A partir daí, `nomes[1]` seria a Bia e `medias[1]` seria a média do próximo aluno lançado: o boletim passaria a mostrar médias com os nomes errados.

**4.** Para separar cálculo de exibição: as funções podem ser testadas no console, e a forma de mostrar (um `pre`, uma tabela) pode mudar sem mexer nos cálculos.

**5.** No fim de `lancar`, depois de `atualizar()`:

```javascript nao-executar
for (const id of ["#nome", "#n1", "#n2", "#n3", "#freq"]) {
  document.querySelector(id).value = "";
}
document.querySelector("#nome").focus();
```

**6.** Um botão `<button id="desfazer">Desfazer</button>` e:

```javascript nao-executar
function desfazer() {
  if (nomes.length > 0) {
    nomes.pop();
    medias.pop();
    situacoes.pop();
  }
  if (nomes.length > 0) {
    atualizar();
  } else {
    document.querySelector("#boletim").textContent = "Nenhum aluno lançado.";
    document.querySelector("#resumo").textContent = "";
  }
}

document.querySelector("#desfazer").addEventListener("click", desfazer);
```

Comentário: `pop()` remove o último elemento. Os três arrays perdem o último juntos, mantendo a correspondência. Com a turma vazia, `resumo()` dividiria por zero e mostraria `NaN`; por isso o caso especial.

**7.** Dentro do laço de `resumo()`, uma variável `pior` igual a `melhor`, com `if (medias[i] < medias[pior]) { pior = i; }`, e uma linha a mais no texto: `"Menor média: " + nomes[pior]`.

**8.**

```javascript
function media(n1, n2, n3) {
  return (n1 + n2 + n3) / 3;
}

function situacao(m, frequencia) {
  if (frequencia < 75) {
    return "Reprovado por falta";
  } else if (m >= 7) {
    return "Aprovado";
  } else if (m >= 5) {
    return "Recuperação";
  }
  return "Reprovado por nota";
}

function testar(nomeDoCaso, obtido, esperado) {
  if (obtido === esperado) {
    console.log("OK     ", nomeDoCaso);
  } else {
    console.log("FALHOU ", nomeDoCaso, "obtido:", obtido, "esperado:", esperado);
  }
}

testar("T1 Ana", situacao(media(8, 7, 9), 90), "Aprovado");
testar("T1 Caio", situacao(media(6, 5, 4), 80), "Recuperação");
testar("T1 Davi", situacao(media(9, 9, 8), 60), "Reprovado por falta");
testar("T5", situacao(media(7, 7, 7), 75), "Aprovado");
testar("T6", situacao(media(5, 5, 5), 74), "Reprovado por falta");
testar("T7", situacao(media(0, 0, 0), 100), "Reprovado por nota");
```

Saída: seis linhas começando com `OK`. Comentário: isso é um **teste automatizado** em miniatura. Mude `m >= 7` para `m > 7` e rode de novo: o T5 passa a mostrar `FALHOU`. Testes assim avisam na hora quando uma mudança quebra uma regra.

**9.** Requisito: "Recusar nota com mais de uma casa decimal." Em `lerNumero`, antes do `return x;`:

```javascript nao-executar
if (!Number.isInteger(x * 10)) {
  return NaN;
}
```

Comentário: 7.3 × 10 = 73 é inteiro; 7.25 × 10 = 72.5 não é. Conferimos todos os valores de 0.0 a 10.0 digitados com uma casa, e o teste funciona para todos. Mas cuidado com números que vêm de **contas**: `0.1 * 3` dá `0.30000000000000004`, e `0.1 * 3 * 10` não é inteiro. Reais guardados no computador podem ter pequenos erros de arredondamento, e esse teste só é seguro com o valor exatamente como foi digitado.

**10.** A estrutura de dados vira:

```javascript nao-executar
const alunos = [];
alunos.push({ nome: nome, media: m, situacao: situacao(m, freq) });
```

e, no boletim, `alunos[i].nome`, `alunos[i].media`, `alunos[i].situacao`. Um array só, sem risco de desencontro (erro comum 6).

**11.** Depois de cada alteração, `localStorage.setItem("turma1A", JSON.stringify(alunos));`. Ao carregar a página: `const salvo = localStorage.getItem("turma1A"); if (salvo !== null) { alunos.push(...JSON.parse(salvo)); atualizar(); }`. O `JSON.stringify` transforma o array em texto, porque o `localStorage` só guarda textos.

**12.** Adapte a solução do Problema 3 para os três arrays paralelos: a cada troca de posição, troque nos **três** arrays, e chame `atualizar()` no fim.

**13.** Resposta pessoal. Confira se cada requisito é conferível e se cada um tem pelo menos um caso de teste.

### Problemas estilo olimpíada

**Problema 1.**

```javascript
const N = Number(prompt());
let aprovados = 0;
let recuperacao = 0;
let reprovNota = 0;
let reprovFalta = 0;

for (let k = 0; k < N; k++) {
  const n1 = Number(prompt());
  const n2 = Number(prompt());
  const n3 = Number(prompt());
  const freq = Number(prompt());
  const m = (n1 + n2 + n3) / 3;

  if (freq < 75) {
    reprovFalta++;
  } else if (m >= 7) {
    aprovados++;
  } else if (m >= 5) {
    recuperacao++;
  } else {
    reprovNota++;
  }
}

console.log(aprovados, recuperacao, reprovNota, reprovFalta);
```

Teste de mesa com o exemplo 2:

| Passo | k | Notas | freq | m | Caminho | Contadores (A R N F) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7, 7, 7 | 75 | 7 | freq < 75? false; m >= 7? true | 1 0 0 0 |
| 2 | 1 | 0, 0, 0 | 100 | 0 | m >= 7? false; m >= 5? false | 1 0 1 0 |

Saída: `1 0 1 0`. Comentário: o exemplo 2 é feito de limites: 75 de frequência e média 7 exatas aprovam; nota 0 é válida.

**Problema 2.**

```javascript
const N = Number(prompt());
let melhorNome = "";
let melhorMedia = -1;

for (let k = 0; k < N; k++) {
  const nome = prompt();
  const m = (Number(prompt()) + Number(prompt()) + Number(prompt())) / 3;
  if (m > melhorMedia) {
    melhorMedia = m;
    melhorNome = nome;
  }
}

console.log(melhorNome, melhorMedia.toFixed(1));
```

Teste de mesa com o exemplo 2:

| Passo | k | nome | m | m > melhorMedia? | melhorNome | melhorMedia |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | `""` | -1 |
| 2 | 0 | Davi | 8 | 8 > -1? true | Davi | 8 |
| 3 | 1 | Eva | 8 | 8 > 8? false | Davi | 8 |

Saída: `Davi 8.0`. Comentário: `melhorMedia` começa em −1, menor que qualquer média possível, para que o primeiro aluno sempre entre. O `>` estrito mantém o primeiro em caso de empate. O `toFixed(1)` mostra `8.0`, e não `8`, como pede a saída.

**Problema 3.**

```javascript
const N = Number(prompt());
const nomes = [];
const medias = [];
const textos = [];

for (let k = 0; k < N; k++) {
  nomes.push(prompt());
  const t = prompt();
  textos.push(t);
  medias.push(Number(t));
}

function vemAntes(i, j) {
  if (medias[i] !== medias[j]) {
    return medias[i] > medias[j];
  }
  return nomes[i] < nomes[j];
}

function trocar(v, i, j) {
  const aux = v[i];
  v[i] = v[j];
  v[j] = aux;
}

for (let i = 0; i < N - 1; i++) {
  let primeiro = i;
  for (let j = i + 1; j < N; j++) {
    if (vemAntes(j, primeiro)) {
      primeiro = j;
    }
  }
  trocar(nomes, i, primeiro);
  trocar(medias, i, primeiro);
  trocar(textos, i, primeiro);
}

for (let i = 0; i < N; i++) {
  console.log(i + 1, nomes[i], textos[i]);
}
```

Teste de mesa com o exemplo 1 (nomes = [Caio, Ana, Davi, Bia], medias = [5, 8, 8, 9.5]):

| Passo | i | Busca do primeiro (de i até o fim) | primeiro | nomes depois da troca |
| --- | --- | --- | --- | --- |
| 1 | 0 | Bia (9.5) vem antes de todos | 3 | [Bia, Ana, Davi, Caio] |
| 2 | 1 | Ana e Davi empatam com 8; `"Ana" < "Davi"` | 1 | [Bia, Ana, Davi, Caio] |
| 3 | 2 | Davi (8) vem antes de Caio (5) | 2 | [Bia, Ana, Davi, Caio] |

Saída: `1 Bia 9.5`, `2 Ana 8`, `3 Davi 8` e `4 Caio 5`. Comentário: a função `vemAntes` concentra **todo** o critério do ranking; para mudar a regra (por exemplo, ordenar só por nome), basta mudar essa função. O array `textos` guarda a média como foi lida, para que a saída mostre `9.5` e `8` exatamente como na entrada. Os três arrays são trocados juntos, como no exercício 12. A comparação `nomes[i] < nomes[j]` funciona porque os nomes não têm acento e começam com maiúscula; com acentos, seria preciso `localeCompare`, assunto para pesquisar no MDN.

---

## Palavras finais

Você começou este livro escrevendo receitas de bolo e terminou com um sistema que roda no navegador de qualquer pessoa. No caminho, aprendeu o que não muda de uma linguagem para outra: variáveis, decisões, repetições, vetores, funções e, principalmente, o hábito de **testar à mão** antes de confiar no computador.

A Bia já está pensando no próximo sistema. O Caio, que errou em quase todos os capítulos, descobriu que errar, achar o erro e entender por que ele aconteceu é exatamente o que um programador faz o dia inteiro. E a professora Helena deixou um último recado no quadro:

> — Agora vocês sabem pensar como programadores. O resto é praticar. Comecem pelos problemas da OBI.
