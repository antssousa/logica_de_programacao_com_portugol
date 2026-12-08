# Introdução à Programação usando Portugol Studio

## Sumário detalhado (proposta para aprovação)

> **Status:** proposta. Nenhum capítulo foi escrito ainda. Depois da sua aprovação, os capítulos serão escritos um por vez, seguindo o modelo obrigatório (objetivos, situação-problema, conceito, exemplos, teste de mesa, erros comuns, "Para pensar", exercícios em três níveis, resumo e gabarito).

**Público:** 1º ano do Técnico em Informática, sem experiência com programação.
**Extensão estimada:** 18 capítulos, cerca de 218 páginas (cerca de 81% dos capítulos em Portugol e 19% em JavaScript).
**Problema recorrente:** o **Sistema de Notas da Turma 1A**, que nasce no capítulo 3 como três variáveis e termina no capítulo 18 como uma página web. Personagens fixos: **Bia** (estudante que programa o sistema), **Caio** (colega que comete os "erros comuns") e **professora Helena** (que pede cada nova funcionalidade).

### Como ler a coluna "Material de apoio"

- `Ex N` = `exemplo_N.por` já existente neste repositório.
- `Exerc N` = `exercicio_N.por` já existente neste repositório.
- `Aula…` = arquivos de aula do professor (pasta de materiais do projeto).
- **Novo** = conteúdo que ainda não existe e precisa ser criado.

---

## Elementos pré-textuais (≈ 6 p.)

- Apresentação: para quem é este livro e como usá-lo
- Como cada capítulo está organizado (o modelo de 10 seções)
- Convenções: caixas **Dica**, **Atenção**, **Curiosidade**; blocos `portugol` e `javascript`
- Conheça a Bia, o Caio e a professora Helena

---

## Parte I – Primeiros passos (≈ 50 p.)

### Capítulo 1 – Algoritmos e pensamento computacional (10 p.)
1.1 O que é um algoritmo (receita, rota para a escola, fila da cantina)
1.2 Pensamento computacional: decomposição, padrões, abstração e algoritmo
1.3 Entrada, processamento e saída
1.4 Descrição narrativa e pseudocódigo
1.5 Fluxogramas: símbolos e como ler um
1.6 Do algoritmo ao programa: o que é uma linguagem de programação
- **Situação-problema:** a professora Helena pede para a turma explicar, passo a passo, como calcular a média do bimestre.
- **Material de apoio:** Aula01 – Algoritmos. Exemplos e exercícios **novos** (capítulo sem código).

### Capítulo 2 – Conhecendo o Portugol Studio e o comando escreva (12 p.)
2.1 Instalando o Portugol Studio (Windows, Linux) e a versão web
2.2 Tour pela interface: editor, console, botão executar, árvore de símbolos
2.3 Estrutura de um programa: `programa { funcao inicio() { … } }`
2.4 Seu primeiro programa: `escreva("Olá, mundo!")`
2.5 Quebra de linha `\n` e tabulação `\t`
2.6 Comentários `//` e `/* */`
2.7 Lendo mensagens de erro de sintaxe
- **Situação-problema:** Bia quer imprimir o cabeçalho do boletim da turma.
- **Material de apoio:** Ex 1 a Ex 8; Exerc 3 e 4; Aula02 – Introdução ao Portugol.

### Capítulo 3 – Variáveis, tipos e constantes (12 p.)
3.1 Memória como um armário de gavetas etiquetadas
3.2 Tipos: `inteiro`, `real`, `caracter`, `cadeia`, `logico`
3.3 Declaração e regras de nomes (sem acento, sem espaço, camelCase)
3.4 Atribuição: valor fixo e valor de outra variável
3.5 Constantes com `const`
3.6 Mostrando variáveis com `escreva`
- **Situação-problema:** guardar nome, turma e três notas da Bia.
- **Material de apoio:** Ex 9 a Ex 18; Exerc 5 a 7. Constantes: **novo**.

### Capítulo 4 – Operadores aritméticos e expressões (8 p.)
4.1 `+ - * / %` e a divisão entre inteiros
4.2 Precedência e uso de parênteses
4.3 Incremento e operadores compostos (`++`, `+=`)
4.4 Concatenação de textos com `+`
- **Situação-problema:** calcular a média da Bia (e descobrir por que `7 + 8 + 9 / 3` dá errado).
- **Material de apoio:** Ex 19 a Ex 21; Exerc 8 e 9.

### Capítulo 5 – Entrada de dados com leia (8 p.)
5.1 O programa conversando com o usuário
5.2 `leia()` com cada tipo de dado
5.3 Mensagem antes da leitura: o par `escreva` + `leia`
5.4 Montando o ciclo entrada, processamento e saída
- **Situação-problema:** o sistema de notas passa a pedir as notas pelo teclado.
- **Material de apoio:** Ex 22 a Ex 26; Exerc 10 a 12; Exercícios02 – Entrada e saída.

---

## Parte II – Tomando decisões (≈ 34 p.)

### Capítulo 6 – Operadores relacionais e a estrutura se/senao (12 p.)
6.1 Expressões que valem `verdadeiro` ou `falso`
6.2 Operadores relacionais: `> < >= <= == !=`
6.3 Condicional simples: `se`
6.4 Condicional composta: `se … senao`
6.5 Blocos e indentação
- **Situação-problema:** o sistema diz se a Bia está aprovada (média ≥ 7) ou não.
- **Material de apoio:** Ex 27 a Ex 37; Exerc 13 a 20; Aula03 – Estruturas de seleção.

### Capítulo 7 – Decisões encadeadas, aninhadas e operadores lógicos (14 p.)
7.1 `senao se`: várias faixas de resultado
7.2 `se` dentro de `se` (aninhamento) e quando evitar
7.3 Operadores lógicos `e`, `ou`, `nao`
7.4 Tabela-verdade sem medo
7.5 Simplificando condições com operadores lógicos
- **Situação-problema:** aprovado, recuperação ou reprovado, agora considerando também a frequência.
- **Material de apoio:** Ex 38 a Ex 46; Exerc 21 a 28.

### Capítulo 8 – Escolha/caso: menus e opções (8 p.)
8.1 Quando trocar vários `senao se` por `escolha`
8.2 `caso`, `pare` e `caso contrario`
8.3 `escolha` com `inteiro` e com `caracter`
8.4 Construindo um menu de opções
- **Situação-problema:** o sistema ganha um menu (1 – lançar notas, 2 – ver situação, 0 – sair).
- **Material de apoio:** Ex 47 e Ex 48; Exerc 29 a 31.

---

## Parte III – Repetindo tarefas (≈ 34 p.)

### Capítulo 9 – A estrutura enquanto: contadores, acumuladores e flags (12 p.)
9.1 Por que repetir: digitar 35 notas à mão
9.2 `enquanto (condição)`: teste antes de entrar
9.3 Contadores e acumuladores
9.4 Repetição controlada por sentinela e por flag (`logico`)
9.5 Laço infinito: como acontece e como sair
- **Situação-problema:** calcular a média de uma turma inteira, sem saber quantos alunos virão.
- **Material de apoio:** Ex 55 a Ex 57; Exerc 37 a 40; Aula04 – Estruturas de repetição.

### Capítulo 10 – A estrutura faca-enquanto: menus e validação (8 p.)
10.1 `faca { … } enquanto (…)`: executa pelo menos uma vez
10.2 Diferença prática entre `enquanto` e `faca-enquanto`
10.3 Repetindo o menu até o usuário escolher sair
10.4 Validando a entrada (nota entre 0 e 10)
- **Situação-problema:** o menu do sistema de notas passa a se repetir, e notas inválidas são recusadas.
- **Material de apoio:** Ex 58 a Ex 61; Exerc 41 e 42.

### Capítulo 11 – A estrutura para e laços aninhados (14 p.)
11.1 `para (inteiro i = 0; i < n; i++)`: inicialização, condição, atualização
11.2 Contagem crescente e decrescente (tabuada)
11.3 Maior e menor valor de uma série
11.4 Laços aninhados (tabuada completa, quadro de horários)
11.5 Qual laço usar? Quadro comparativo dos três
- **Situação-problema:** a turma tem exatamente 35 alunos; mostrar a maior e a menor média.
- **Material de apoio:** Ex 49 a Ex 54; Exerc 32 a 36; Exercícios05 – Repetições; Aula04.5 – Revisão. Laços aninhados: **novo**.

---

## Parte IV – Organizando dados e código (≈ 46 p.)

### Capítulo 12 – Vetores (12 p.)
12.1 O problema das 35 variáveis
12.2 Declaração, índice começando em 0, tamanho fixo
12.3 Preenchendo e percorrendo um vetor com `para`
12.4 Busca, soma, média e valores acima da média
12.5 Vetores paralelos (nome e nota)
- **Situação-problema:** guardar as notas da turma para listar quem ficou acima da média.
- **Material de apoio:** Ex 62 a Ex 68; Exerc 43 a 46; Aula05 – Vetores; Exercícios06 – Vetores (com resolvidos).

### Capítulo 13 – Matrizes (8 p.)
13.1 Linhas e colunas: tabela de notas por bimestre
13.2 Declaração e acesso `m[linha][coluna]`
13.3 Percorrendo com dois `para`
13.4 Totais por linha e por coluna
- **Situação-problema:** notas dos 4 bimestres de cada aluno e a média final.
- **Material de apoio:** Ex 69 a Ex 72; Exerc 47 e 48.

### Capítulo 14 – Cadeias e bibliotecas do Portugol Studio (10 p.)
14.1 O que é uma biblioteca e como usar `inclua biblioteca … --> apelido`
14.2 Biblioteca `Matematica`: potência, raiz, arredondamento
14.3 Biblioteca `Texto`: tamanho, maiúsculas, extrair caracteres
14.4 Biblioteca `Util`: números sorteados e pausas
14.5 Biblioteca `Tipos`: converter texto em número
- **Situação-problema:** arredondar médias e padronizar os nomes dos alunos em maiúsculas.
- **Material de apoio:** Ex 73. Restante **novo**.

### Capítulo 15 – Funções e passagem de parâmetros (16 p.)
15.1 Por que dividir o programa em funções (receita dentro de receita)
15.2 Função sem parâmetro e sem retorno
15.3 Função com parâmetros
15.4 Função com retorno (`retorne`)
15.5 Escopo: variáveis locais e globais
15.6 Passagem por valor e por referência (`&`)
15.7 Vetores como parâmetro
- **Situação-problema:** o sistema de notas é reorganizado em `lerNotas`, `calcularMedia` e `mostrarSituacao`.
- **Material de apoio:** Ex 74 a Ex 85; Exerc 49 a 55; Aula06 – Funções; Exercícios07 – Funções (com resolvidos).

---

## Parte V – De Portugol para JavaScript (≈ 38 p.)

### Capítulo 16 – A mesma lógica, outra linguagem: JavaScript no console (14 p.)
16.1 Onde o JavaScript roda: console do navegador e VS Code + Node.js
16.2 Tabela de equivalências Portugol × JavaScript
16.3 `let` e `const` (e por que não usar `var`); tipagem dinâmica
16.4 Saída com `console.log` e entrada com `prompt()`
16.5 Texto para número: `Number()` e `parseInt()`
16.6 Decisões: `if/else`, `switch`, `===` versus `==`
16.7 Repetições: `while`, `do…while`, `for`
- **Situação-problema:** reescrever as versões do sistema de notas dos capítulos 5 a 11, lado a lado.
- **Material de apoio:** Aula07A – JavaScript Fundamentos (versões 1 e revisada).

### Capítulo 17 – Arrays e funções em JavaScript (10 p.)
17.1 Arrays: o vetor do JavaScript (tamanho variável, `push`, `length`)
17.2 Percorrendo arrays com `for` e `for…of`
17.3 Funções com `function`, parâmetros e `return`
17.4 Arrow functions (depois de `function`)
17.5 Diferenças: não há passagem por referência como no Portugol
- **Situação-problema:** portar as funções do capítulo 15 para JavaScript.
- **Material de apoio:** **novo** (aproveitar exemplos das aulas 07A).

### Capítulo 18 – JavaScript na página e projeto final integrador (14 p.)
18.1 HTML mínimo: `input`, `button` e `div` de resultado
18.2 DOM: `document.querySelector`, `value` e `textContent`
18.3 Eventos: `addEventListener("click", …)`
18.4 Um pouco de CSS para deixar apresentável
18.5 **Projeto final:** página do Sistema de Notas da Turma 1A (lançar notas, calcular médias, mostrar situação)
- **Material de apoio:** Aula07B – JavaScript na página; Aula07C – Eventos e formulários; Aula07D – Exercícios HTML/JS; Aula07E – CSS básico; Lista 07B e gabarito.

---

## Elementos pós-textuais (≈ 10 p.)

- Apêndice A – Gabaritos comentados (se não ficarem no fim de cada capítulo)
- Apêndice B – Referência rápida da sintaxe do Portugol Studio
- Apêndice C – Referência rápida Portugol × JavaScript
- Apêndice D – Mensagens de erro mais comuns do Portugol Studio e o que significam
- Referências

---

## Resumo de páginas

| Parte | Capítulos | Páginas |
|---|---|---|
| Pré-textuais | — | 6 |
| I – Primeiros passos | 1 a 5 | 50 |
| II – Tomando decisões | 6 a 8 | 34 |
| III – Repetindo tarefas | 9 a 11 | 34 |
| IV – Organizando dados e código | 12 a 15 | 46 |
| V – De Portugol para JavaScript | 16 a 18 | 38 |
| Pós-textuais | — | 10 |
| **Total** | **18** | **≈ 218** |

---

## Pontos para você decidir

1. **Número de capítulos.** Sua proposta fala em 12 a 15. Para chegar a 15, dá para juntar os capítulos 4 e 5 (operadores + leia), 9 e 10 (enquanto + faca-enquanto) e 16 e 17 (JavaScript no console + arrays e funções).
2. **Ordem dos laços.** Segui a sua proposta (`enquanto`, `faca-enquanto`, `para`). O repositório atual usa a ordem inversa (`para` primeiro).
3. **Bibliotecas antes do uso.** Hoje `exercicio_27` (operadores lógicos) e `exercicio_48` (matriz) usam `inclua biblioteca` antes do capítulo de bibliotecas. Na nova ordem, ou eles mudam de lugar ou o capítulo 14 sobe.
4. **Origem dos exemplos atuais.** O `exercicio_4.por` imprime "Sejam bem-vindos ao livro sobre Algoritmos da Casa do Código", o que sugere que parte dos 85 exemplos acompanha outro livro publicado. Recomendo usar os arquivos como base de ideias e reescrever os enunciados e o contexto em torno do sistema de notas e dos personagens deste livro.
5. **Peso do JavaScript.** Sua proposta pede de 25% a 30% em JavaScript; aqui ficou em 19%. Se quiser chegar a 25%, a Parte V ganharia cerca de 14 páginas (por exemplo, um capítulo só de DOM e eventos, separado do projeto final).
6. **Exemplo 83.** Está na pasta de passagem por referência, mas é a versão "por valor" do mesmo programa do exemplo 84. Faz sentido como comparação "antes e depois" dentro do capítulo 15.
