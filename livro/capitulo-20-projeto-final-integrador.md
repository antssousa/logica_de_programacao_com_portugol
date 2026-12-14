# Capítulo 20 – Projeto final integrador

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Transformar uma lista de requisitos em funções, variáveis e elementos de página.
2. Planejar um sistema em Portugol e traduzi-lo, parte por parte, para uma página com JavaScript.
3. Construir o sistema em etapas pequenas, testando cada etapa antes de seguir.
4. Testar o sistema com casos escolhidos de propósito, inclusive os casos-limite, e registrar os resultados em testes de mesa.

---

## Situação-problema: o sistema completo

Desde o capítulo 1, o "Sistema de Notas da Turma 1A" cresceu aos pedaços: a média (capítulo 4), a leitura do teclado (capítulo 5), a situação do aluno (capítulos 6 e 7), o menu (capítulos 8 e 10), os vetores da turma (capítulo 12), o boletim com funções (capítulo 15), a página (capítulo 19).

A professora Helena juntou a turma:

> — Agora é a hora de montar tudo numa coisa só. Quero usar na próxima reunião de pais: eu lanço as notas de cada aluno, e a página mostra o boletim da turma e o resumo, tudo na hora.

A Bia abriu um arquivo novo e começou a digitar `<!DOCTYPE html>`. A professora a interrompeu:

> — Calma. Quem começa digitando código termina apagando código. Primeiro: o que exatamente o sistema precisa fazer?

O Caio, que já tinha apagado muito código ao longo do ano, concordou com a cabeça.

![Figura 20.1 – Aonde vamos chegar: o sistema pronto, com os quatro alunos de teste lançados.](figuras/cap20-pagina-final.png){.captura}

---

## 20.1 Requisitos

Um requisito é uma frase que descreve algo que o sistema deve fazer, de um jeito que dê para conferir depois. A professora e a turma chegaram a esta lista:

| Código | Requisito |
| --- | --- |
| R1 | Lançar um aluno com nome, três notas (de 0 a 10) e frequência (de 0 a 100%). |
| R2 | Recusar o lançamento, com uma mensagem clara, se o nome estiver vazio ou algum número estiver fora da faixa. |
| R3 | Calcular a média do aluno: a média aritmética das três notas. |
| R4 | Definir a situação: frequência abaixo de 75% é Reprovado por falta; senão, média a partir de 7 é Aprovado, a partir de 5 é Recuperação, abaixo de 5 é Reprovado por nota. |
| R5 | Mostrar o boletim da turma: uma linha por aluno, com nome, média (uma casa decimal) e situação, na ordem do lançamento. |
| R6 | Mostrar o resumo: quantidade de alunos, média da turma, quantos em cada situação e o nome de quem teve a maior média. |
| R7 | Atualizar o boletim e o resumo a cada lançamento, sem recarregar a página. |

> **Dica:** um bom requisito responde "como eu confiro que isso está funcionando?". "O sistema deve ser fácil de usar" não é conferível; "o sistema deve recusar nota 11 com uma mensagem" é.

Repare no que não está na lista: editar um aluno, guardar os dados depois de fechar a página, imprimir. Ficam como melhorias (seção 20.4 e exercícios). Saber o que fica de fora é parte do planejamento.

---

## 20.2 Planejando: do Portugol à página

A parte principal do sistema (R3 e R4) não depende da página: é só lógica. Por isso, a professora pediu que ele fosse escrito primeiro em Portugol, onde a turma já sabe testar tudo. Os dados estão fixos no código para que o teste seja sempre o mesmo.

```portugol
programa {
	inclua biblioteca Matematica --> mat

	const inteiro FREQUENCIA_MINIMA = 75

	funcao real media(real n1, real n2, real n3) {
		retorne (n1 + n2 + n3) / 3
	}

	funcao cadeia situacao(real m, inteiro frequencia) {
		se (frequencia < FREQUENCIA_MINIMA) {
			retorne "Reprovado por falta"
		} senao se (m >= 7) {
			retorne "Aprovado"
		} senao se (m >= 5) {
			retorne "Recuperação"
		}
		retorne "Reprovado por nota"
	}

	funcao inicio() {
		cadeia nomes[4] = {"Ana", "Bia", "Caio", "Davi"}
		real notas[4][3] = {{8.0, 7.0, 9.0}, {10.0, 9.5, 9.0}, {6.0, 5.0, 4.0}, {9.0, 9.0, 8.0}}
		inteiro frequencias[4] = {90, 100, 80, 60}

		para (inteiro i = 0; i < 4; i++) {
			real m = media(notas[i][0], notas[i][1], notas[i][2])
			escreva(nomes[i], " | ", mat.arredondar(m, 1), " | ", situacao(m, frequencias[i]), "\n")
		}
	}
}
```

```saida
Ana | 8.0 | Aprovado
Bia | 9.5 | Aprovado
Caio | 5.0 | Recuperação
Davi | 8.7 | Reprovado por falta
```

Com a lógica testada, o plano da página é uma tabela de "de → para":

| Parte | Em Portugol | Na página |
| --- | --- | --- |
| Entrada (R1) | `leia(...)` | cinco `input` e um botão Lançar |
| Validação (R2) | `faca...enquanto` repetindo a leitura | `if` no clique; mensagem numa `div` e `return` |
| Média e situação (R3, R4) | `funcao media`, `funcao situacao` | as mesmas funções, traduzidas |
| Dados da turma | vetores `nomes`, `medias`, `situacoes` com tamanho fixo | arrays com `push` |
| Boletim (R5) | `para` com `escreva` | `for` montando linhas de texto num `<pre>` |
| Resumo (R6) | contadores e "maior" (capítulos 9 e 12) | os mesmos contadores, numa função `resumo()` |
| Atualizar (R7) | (não existe: o programa terminava) | uma função `atualizar()` chamada a cada lançamento |

![Figura 20.2 – O caminho de um lançamento: da página às funções e de volta à página.](figuras/cap20-arquitetura.svg)

**Explicação linha a linha (do programa em Portugol):**

| Linha | O que faz |
| --- | --- |
| `funcao cadeia situacao(real m, inteiro frequencia)` | Devolve o texto da situação. Testar a frequência primeiro é o que faz o Davi, com média 8.7, sair como "Reprovado por falta" (R4). |
| `retorne "Reprovado por nota"` | Último caso, alcançado quando nenhum `retorne` anterior executou. |
| `real notas[4][3] = {...}` | Uma linha por aluno, uma coluna por prova (capítulo 13). |
| `media(notas[i][0], notas[i][1], notas[i][2])` | Passa as três notas da linha `i`. |
| `mat.arredondar(m, 1)` | Uma casa decimal, como pede o R5. |

> **Atenção:** os quatro alunos foram escolhidos de propósito: um de cada situação, e o Davi testa a regra mais traiçoeira (nota boa, frequência baixa). Escolher os dados de teste é tão importante quanto escrever o código.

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
      const FREQUENCIA_MINIMA = 75

      function media(n1, n2, n3) {
        return (n1 + n2 + n3) / 3
      }

      function situacao(m, frequencia) {
        if (frequencia < FREQUENCIA_MINIMA) {
          return "Reprovado por falta"
        } else if (m >= 7) {
          return "Aprovado"
        } else if (m >= 5) {
          return "Recuperação"
        }
        return "Reprovado por nota"
      }

      // Etapa 2: os dados da turma
      const nomes = []
      const medias = []
      const situacoes = []

      // Etapa 3: boletim e resumo
      function boletim() {
        let texto = ""
        for (let i = 0; i < nomes.length; i++) {
          texto = texto + nomes[i] + " | " + medias[i].toFixed(1) + " | " + situacoes[i] + "\n"
        }
        return texto
      }

      function contar(s) {
        let c = 0
        for (const x of situacoes) {
          if (x === s) {
            c++
          }
        }
        return c
      }

      function resumo() {
        let soma = 0
        let melhor = 0
        for (let i = 0; i < medias.length; i++) {
          soma = soma + medias[i]
          if (medias[i] > medias[melhor]) {
            melhor = i
          }
        }
        return "Alunos: " + nomes.length + "\n" +
          "Média da turma: " + (soma / medias.length).toFixed(1) + "\n" +
          "Aprovados: " + contar("Aprovado") + "\n" +
          "Recuperação: " + contar("Recuperação") + "\n" +
          "Reprovados por nota: " + contar("Reprovado por nota") + "\n" +
          "Reprovados por falta: " + contar("Reprovado por falta") + "\n" +
          "Maior média: " + nomes[melhor]
      }

      function atualizar() {
        document.querySelector("#boletim").textContent = boletim()
        document.querySelector("#resumo").textContent = resumo()
      }

      // Etapa 4: o clique, com validação
      const mensagem = document.querySelector("#mensagem")

      function lerNumero(id, minimo, maximo) {
        const campo = document.querySelector(id)
        if (campo.value === "") {
          return NaN
        }
        const x = Number(campo.value)
        if (x < minimo || x > maximo) {
          return NaN
        }
        return x
      }

      function lancar() {
        const nome = document.querySelector("#nome").value
        const n1 = lerNumero("#n1", 0, 10)
        const n2 = lerNumero("#n2", 0, 10)
        const n3 = lerNumero("#n3", 0, 10)
        const freq = lerNumero("#freq", 0, 100)

        if (nome === "") {
          mensagem.textContent = "Digite o nome do aluno."
          return
        }
        if (Number.isNaN(n1) || Number.isNaN(n2) || Number.isNaN(n3)) {
          mensagem.textContent = "As notas devem estar entre 0 e 10."
          return
        }
        if (Number.isNaN(freq)) {
          mensagem.textContent = "A frequência deve estar entre 0 e 100."
          return
        }

        const m = media(n1, n2, n3)
        nomes.push(nome)
        medias.push(m)
        situacoes.push(situacao(m, freq))
        mensagem.textContent = ""
        atualizar()
      }

      document.querySelector("#lancar").addEventListener("click", lancar)
    </script>
  </body>
</html>
```

Depois de lançar os quatro alunos da seção 20.2, o boletim mostra:

```saida
Ana | 8.0 | Aprovado
Bia | 9.5 | Aprovado
Caio | 5.0 | Recuperação
Davi | 8.7 | Reprovado por falta
```

E o resumo:

```saida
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
| `<pre id="boletim">` | O `pre` mostra o texto como está, respeitando as quebras de linha `"\n"`. Numa `div`, as linhas apareceriam todas juntas. |
| `placeholder="Nota 1"` | O texto cinza que aparece no campo vazio, para o usuário saber o que digitar. |
| Etapa 1 | `media` e `situacao` são cópias diretas das funções em Portugol, sem tipos. |
| Etapa 2 | Três arrays paralelos: a posição `i` de cada um fala do mesmo aluno, como os vetores do capítulo 12. |
| `boletim()` | Monta o texto inteiro com um acumulador de texto e o devolve; quem decide onde mostrar é `atualizar`. |
| `contar(s)` | Conta quantas vezes a situação `s` aparece: é o Exercício 18.7. |
| `resumo()` | Soma e "maior" num só laço. `melhor` guarda o índice da maior média, para depois pegar o nome. Com `>` estrito, no empate fica o primeiro lançado. |
| `lerNumero(id, minimo, maximo)` | Lê, confere vazio e faixa, e devolve o número ou `NaN` para "inválido". Evita repetir a mesma validação quatro vezes. |
| `Number.isNaN(n1)` | A forma certa de testar `NaN`. `n1 === NaN` é sempre `false`, porque `NaN` não é igual nem a si mesmo. |
| `return` nos `if` | Se algo é inválido, mostra a mensagem e sai, sem lançar o aluno (R2). |
| `atualizar()` | Redesenha boletim e resumo a cada lançamento (R7). |

> **Curiosidade:** separar "calcular" (`boletim`, `resumo`, que devolvem texto) de "mostrar" (`atualizar`, que mexe no DOM) é comum em sistemas grandes, e a vantagem aparece já aqui: as funções de cálculo podem ser testadas no console, sem página nenhuma.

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
| T5 | notas 7, 7 e 7, frequência 75 | R4, limites | `Aprovado` (7 e 75 estão dentro) |
| T6 | notas 5, 5 e 5, frequência 74 | R4, limites | `Reprovado por falta` |
| T7 | notas 0, 0 e 0, frequência 100 | R1, limite | `Reprovado por nota`; nota 0 é válida |

Os casos T5 a T7 testam limites: os valores exatos onde a regra muda. É lá que moram os erros de `>` no lugar de `>=`.

> **Atenção:** o T7 pegou um erro na primeira versão do Caio, que testava `if (!n1)` para saber se a nota era inválida. Como 0 conta como falso (capítulo 17), a nota 0 era recusada. Por isso o sistema usa `NaN` e `Number.isNaN`.

### Melhorias possíveis

1. **Objetos.** Os três arrays paralelos podem virar um array de objetos, `{ nome: "Ana", media: 8, situacao: "Aprovado" }`, em que cada aluno é uma "ficha" com campos nomeados. É o próximo passo natural depois deste livro.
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

O resumo calcula a média da turma como a média das médias dos alunos. A professora poderia, em vez disso, somar todas as notas de todos os alunos e dividir pelo total de notas. Com três notas por aluno, os dois cálculos dão sempre o mesmo resultado? E se alguns alunos tivessem duas notas e outros, três?

---

## Exercícios sugeridos

### Fixação

**Exercício 20.1** Classifique cada frase como requisito conferível ou não:

a) "O sistema deve ser bonito."
b) "O sistema deve recusar frequência negativa."
c) "O boletim deve mostrar a média com uma casa decimal."
d) "O sistema deve ser rápido."

**Exercício 20.2** Para a regra "média a partir de 7 é Aprovado", quais valores de média você escolheria para testar o limite?

**Exercício 20.3** No Teste 1, o que aconteceria no passo 4 se o `push` de `nomes` estivesse antes das validações?

**Exercício 20.4** Por que `boletim()` e `resumo()` devolvem texto em vez de escrever direto na página?

### Aplicação

**Exercício 20.5** Acrescente ao sistema o requisito R8: "Depois de um lançamento válido, os cinco campos ficam vazios e o cursor volta ao nome."

**Exercício 20.6** Acrescente um botão Desfazer que remove o último aluno lançado. Pesquise o método `pop()` dos arrays.

**Exercício 20.7** Faça o resumo mostrar também a menor média e o nome de quem a teve.

**Exercício 20.8** Escreva, em JavaScript para o console, o teste automático das funções `media` e `situacao`: um programa que chama as funções com os casos T1 e T5 a T7 e mostra `OK` ou `FALHOU` para cada um.

**Exercício 20.9** O R2 aceita nota 7.25. Escreva o requisito e a validação para aceitar apenas notas com no máximo uma casa decimal (dica: `x * 10` precisa ser inteiro; `Number.isInteger`).

### Desafio

**Exercício 20.10** Troque os três arrays paralelos por um array de objetos (melhoria 1). Pesquise "objetos JavaScript" no MDN.

**Exercício 20.11** Faça os dados sobreviverem ao recarregar a página com `localStorage` (melhoria 2). Pesquise `localStorage.setItem`, `getItem` e `JSON.stringify`.

**Exercício 20.12** Acrescente ao sistema um botão Ordenar por média, usando a função do Problema 3.

**Exercício 20.13** Escreva o seu próprio projeto integrador: escolha um sistema pequeno da sua escola (biblioteca, cantina, campeonato), escreva de 5 a 7 requisitos, o plano de testes e construa-o em etapas.

---

## Treino olímpico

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

- Um sistema começa pelos requisitos: frases conferíveis sobre o que ele deve fazer, e sobre o que fica de fora.
- A lógica (cálculos e regras) pode ser escrita e testada primeiro em Portugol; a tradução para JavaScript é quase linha a linha.
- Construa em etapas pequenas: lógica, dados, exibição, eventos. Teste ao fim de cada uma.
- Separe funções que calculam (devolvem valores) de funções que mostram (mexem no DOM).
- Valide tudo antes de alterar os dados; use `Number.isNaN` para testar `NaN`.
- Um plano de testes tem um caso por requisito e casos nos limites de cada regra.

---

## Palavras finais

Você começou este livro escrevendo receitas de bolo e terminou com um sistema que roda no navegador de qualquer pessoa. No caminho, aprendeu o que não muda de uma linguagem para outra: variáveis, decisões, repetições, vetores, funções e, principalmente, o hábito de testar à mão antes de confiar no computador.

A Bia já está pensando no próximo sistema. O Caio, que errou em quase todos os capítulos, descobriu que errar, achar o erro e entender por que ele aconteceu é boa parte do trabalho de quem programa. E a professora Helena deixou um último recado no quadro:

> — Agora vocês sabem pensar como programadores. O resto é praticar. Comecem pelos problemas da OBI.
