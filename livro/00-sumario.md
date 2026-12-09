# Introdução à Programação usando Portugol Studio

## Sumário detalhado (proposta para aprovação, versão 2)

> **Status:** proposta. Depois da sua aprovação, os capítulos serão escritos um por vez.

**Público:** 1º ano do Técnico em Informática, sem experiência com programação.
**Extensão estimada:** 20 capítulos, **300 páginas** (cerca de 75% dos capítulos em Portugol e 25% em JavaScript).
**Problema recorrente:** o **Sistema de Notas da Turma 1A**, que nasce no capítulo 3 como três variáveis e termina no capítulo 20 como uma página web. Personagens fixos: **Bia** (estudante que programa o sistema), **Caio** (colega que comete os "erros comuns") e **professora Helena** (que pede cada nova funcionalidade).

---

## Modelo de cada capítulo

1. Objetivos de aprendizagem (3 a 5, com verbos observáveis)
2. Situação-problema de abertura
3. Explicação do conceito, em blocos curtos e com analogia
4. **Códigos explicados:** cada exemplo completo vem com comentários no código e uma explicação linha a linha logo abaixo
5. **Testes de mesa:** pelo menos dois por capítulo, em tabela com as variáveis passo a passo e a saída na tela
6. Erros comuns (sempre cometidos pelo Caio)
7. Para pensar: prever o resultado antes de executar
8. **Exercícios sugeridos:** pelo menos 12, em três níveis (fixação, aplicação e desafio)
9. **Problemas estilo olimpíada:** 2 ou 3 por capítulo, no formato da OBI
10. Resumo em tópicos
11. Gabarito comentado, incluindo a solução e um teste de mesa de cada problema olímpico

### Formato dos problemas estilo olimpíada

Cada problema traz:

- **Título e história** curta (escola, cantina, jogos, futebol)
- **Tarefa:** o que o programa deve calcular
- **Entrada:** o que é lido e em que ordem, sem mensagens do tipo "Digite…"
- **Saída:** exatamente o que deve ser impresso
- **Restrições:** limites dos valores (por exemplo, 1 ≤ N ≤ 1000)
- **Exemplos:** dois ou três pares de entrada e saída
- **Dica de estratégia** (opcional, nos primeiros capítulos)

Nos capítulos 1 a 4, que ainda não têm `leia`, os desafios são de lógica ou usam valores fixos no código, como nas provas da modalidade Iniciação da OBI.

### Como ler a coluna "Material de apoio"

- `Ex N` = `exemplo_N.por` já existente neste repositório.
- `Exerc N` = `exercicio_N.por` já existente neste repositório.
- `Aula…` = arquivos de aula do professor (pasta de materiais do projeto).
- **Novo** = conteúdo que ainda não existe e precisa ser criado.

---

## Elementos pré-textuais (≈ 8 p.)

- Apresentação: para quem é este livro e como usá-lo
- Como cada capítulo está organizado
- Como ler um problema de olimpíada (entrada, saída, restrições, exemplos)
- Convenções: caixas **Dica**, **Atenção**, **Curiosidade**; blocos `portugol` e `javascript`
- Conheça a Bia, o Caio e a professora Helena

---

## Parte I – Primeiros passos (≈ 64 p.)

### Capítulo 1 – Algoritmos e pensamento computacional (12 p.)
1.1 O que é um algoritmo (receita, rota para a escola, fila da cantina)
1.2 Pensamento computacional: decomposição, padrões, abstração e algoritmo
1.3 Entrada, processamento e saída
1.4 Descrição narrativa e pseudocódigo
1.5 Fluxogramas: símbolos e como ler um
1.6 Teste de mesa sem computador: seguindo um fluxograma
1.7 Do algoritmo ao programa: o que é uma linguagem de programação
- **Situação-problema:** explicar, passo a passo, como calcular a média do bimestre.
- **Testes de mesa:** fluxograma da média; fluxograma "aprovado ou não".
- **Desafios de lógica (estilo OBI Iniciação):** *Travessia do rio* (levar três itens sem deixar dois incompatíveis sozinhos); *A fila da cantina* (descobrir a ordem dos alunos a partir de pistas).
- **Material de apoio:** Aula01 – Algoritmos. Exemplos e exercícios **novos**.

### Capítulo 2 – Conhecendo o Portugol Studio e o comando escreva (14 p.)
2.1 Instalando o Portugol Studio (Windows, Linux) e a versão web
2.2 Tour pela interface: editor, console, botão executar, árvore de símbolos
2.3 Estrutura de um programa: `programa { funcao inicio() { … } }`
2.4 Seu primeiro programa: `escreva("Olá, mundo!")`
2.5 Quebra de linha `\n` e tabulação `\t`
2.6 Comentários `//` e `/* */`
2.7 Lendo mensagens de erro de sintaxe
- **Situação-problema:** imprimir o cabeçalho do boletim da turma.
- **Códigos explicados:** Olá mundo linha a linha; cabeçalho do boletim com `\n` e `\t`.
- **Testes de mesa:** acompanhar o cursor do console a cada `escreva`.
- **Desafios de saída exata:** *Placar eletrônico* (imprimir um placar exatamente no formato pedido); *Troféu em ASCII*.
- **Material de apoio:** Ex 1 a Ex 8; Exerc 3 e 4; Aula02 – Introdução ao Portugol.

### Capítulo 3 – Variáveis, tipos e constantes (14 p.)
3.1 Memória como um armário de gavetas etiquetadas
3.2 Tipos: `inteiro`, `real`, `caracter`, `cadeia`, `logico`
3.3 Declaração e regras de nomes (sem acento, sem espaço, camelCase)
3.4 Atribuição: valor fixo e valor de outra variável
3.5 Constantes com `const`
3.6 Mostrando variáveis com `escreva`
- **Situação-problema:** guardar nome, turma e três notas da Bia.
- **Códigos explicados:** ficha do aluno; cálculo da idade pelo ano de nascimento.
- **Testes de mesa:** sequência de atribuições; troca de valores entre duas variáveis.
- **Desafio com valores fixos:** *Troca de lugares* (trocar os valores de duas variáveis usando uma auxiliar).
- **Material de apoio:** Ex 9 a Ex 18; Exerc 5 a 7. Constantes: **novo**.

### Capítulo 4 – Operadores aritméticos e expressões (10 p.)
4.1 `+ - * / %` e a divisão entre inteiros
4.2 Precedência e uso de parênteses
4.3 Incremento e operadores compostos (`++`, `+=`)
4.4 Concatenação de textos com `+`
- **Situação-problema:** calcular a média da Bia (e descobrir por que `7 + 8 + 9 / 3` dá errado).
- **Códigos explicados:** média com e sem parênteses; separar horas, minutos e segundos com `/` e `%`.
- **Testes de mesa:** expressão com precedência; conversão de segundos.
- **Desafios com valores fixos:** *Pacotes de figurinhas* (quantos pacotes completos e quantas sobram); *Relógio da escola* (segundos para h:min:s).
- **Material de apoio:** Ex 19 a Ex 21; Exerc 8 e 9.

### Capítulo 5 – Entrada de dados com leia (14 p.)
5.1 O programa conversando com o usuário
5.2 `leia()` com cada tipo de dado
5.3 Mensagem antes da leitura: o par `escreva` + `leia`
5.4 Montando o ciclo entrada, processamento e saída
5.5 Entrada e saída no estilo olimpíada: ler sem mensagens e imprimir só o pedido
- **Situação-problema:** o sistema de notas passa a pedir as notas pelo teclado.
- **Códigos explicados:** boletim com leitura; o mesmo programa no formato de olimpíada.
- **Testes de mesa:** leitura de três notas e cálculo da média.
- **Problemas estilo olimpíada:** *Ônibus da excursão* (dados N alunos e a capacidade C, quantos ônibus são necessários); *Troco na cantina* (menor número de moedas usando `/` e `%`).
- **Material de apoio:** Ex 22 a Ex 26; Exerc 10 a 12; Exercícios02 – Entrada e saída.

---

## Parte II – Tomando decisões (≈ 44 p.)

### Capítulo 6 – Operadores relacionais e a estrutura se/senao (16 p.)
6.1 Expressões que valem `verdadeiro` ou `falso`
6.2 Operadores relacionais: `> < >= <= == !=`
6.3 Condicional simples: `se`
6.4 Condicional composta: `se … senao`
6.5 Blocos e indentação
- **Situação-problema:** o sistema diz se a Bia está aprovada (média ≥ 7) ou não.
- **Códigos explicados:** aprovado ou reprovado; maior de dois números.
- **Testes de mesa:** o mesmo programa com duas entradas diferentes, mostrando qual caminho foi seguido.
- **Problemas estilo olimpíada:** *Elevador lotado* (o peso total cabe no limite?); *Par ou ímpar na hora do recreio* (quem ganha a disputa).
- **Material de apoio:** Ex 27 a Ex 37; Exerc 13 a 20; Aula03 – Estruturas de seleção.

### Capítulo 7 – Decisões encadeadas, aninhadas e operadores lógicos (16 p.)
7.1 `senao se`: várias faixas de resultado
7.2 `se` dentro de `se` (aninhamento) e quando evitar
7.3 Operadores lógicos `e`, `ou`, `nao`
7.4 Tabela-verdade sem medo
7.5 Simplificando condições com operadores lógicos
- **Situação-problema:** aprovado, recuperação ou reprovado, agora considerando também a frequência.
- **Códigos explicados:** situação final com nota e frequência; versão aninhada e versão com `e`.
- **Testes de mesa:** tabela-verdade de uma condição composta; quatro alunos passando pelo mesmo programa.
- **Problemas estilo olimpíada:** *Ano bissexto*; *Triângulo* (os três lados formam um triângulo? equilátero, isósceles ou escaleno?); *Desempate do campeonato* (pontos, depois saldo, depois gols marcados).
- **Material de apoio:** Ex 38 a Ex 46; Exerc 21 a 28.

### Capítulo 8 – Escolha/caso: menus e opções (12 p.)
8.1 Quando trocar vários `senao se` por `escolha`
8.2 `caso`, `pare` e `caso contrario`
8.3 `escolha` com `inteiro` e com `caracter`
8.4 Construindo um menu de opções
- **Situação-problema:** o sistema ganha um menu (1 – lançar notas, 2 – ver situação, 0 – sair).
- **Códigos explicados:** menu do sistema de notas; sabores de sorvete com `caracter`.
- **Testes de mesa:** o que acontece quando se esquece o `pare`.
- **Problemas estilo olimpíada:** *Calculadora de bolso* (ler dois números e um operador `+ - * /`); *Dia da semana* (número de 1 a 7 para o nome do dia).
- **Material de apoio:** Ex 47 e Ex 48; Exerc 29 a 31.

---

## Parte III – Repetindo tarefas (≈ 46 p.)

### Capítulo 9 – A estrutura enquanto: contadores, acumuladores e flags (16 p.)
9.1 Por que repetir: digitar 35 notas à mão
9.2 `enquanto (condição)`: teste antes de entrar
9.3 Contadores e acumuladores
9.4 Repetição controlada por sentinela e por flag (`logico`)
9.5 Laço infinito: como acontece e como sair
- **Situação-problema:** calcular a média de uma turma inteira, sem saber quantos alunos virão.
- **Códigos explicados:** média da turma com sentinela; contagem de multados no radar.
- **Testes de mesa:** acumulador volta a volta; laço que nunca termina (e por quê).
- **Problemas estilo olimpíada:** *Soma até o zero*; *Sequência de Collatz* (quantos passos até chegar a 1); *Dígitos* (quantos dígitos e qual a soma deles).
- **Material de apoio:** Ex 55 a Ex 57; Exerc 37 a 40; Aula04 – Estruturas de repetição.

### Capítulo 10 – A estrutura faca-enquanto: menus e validação (12 p.)
10.1 `faca { … } enquanto (…)`: executa pelo menos uma vez
10.2 Diferença prática entre `enquanto` e `faca-enquanto`
10.3 Repetindo o menu até o usuário escolher sair
10.4 Validando a entrada (nota entre 0 e 10)
- **Situação-problema:** o menu do sistema de notas passa a se repetir, e notas inválidas são recusadas.
- **Códigos explicados:** menu com `faca-enquanto`; validação de nota.
- **Testes de mesa:** usuário que digita duas notas inválidas antes da válida.
- **Problemas estilo olimpíada:** *Senha do cofre* (quantas tentativas até acertar); *Caixa eletrônico* (menor número de cédulas para um saque).
- **Material de apoio:** Ex 58 a Ex 61; Exerc 41 e 42.

### Capítulo 11 – A estrutura para e laços aninhados (18 p.)
11.1 `para (inteiro i = 0; i < n; i++)`: inicialização, condição, atualização
11.2 Contagem crescente e decrescente (tabuada)
11.3 Maior e menor valor de uma série
11.4 Laços aninhados (tabuada completa, quadro de horários)
11.5 Qual laço usar? Quadro comparativo dos três
- **Situação-problema:** a turma tem exatamente 35 alunos; mostrar a maior e a menor média.
- **Códigos explicados:** tabuada; maior e menor média; tabuleiro com laços aninhados.
- **Testes de mesa:** variável `i` a cada volta; laço aninhado com `i` e `j`.
- **Problemas estilo olimpíada:** *Número primo*; *Tabuleiro de xadrez* (desenhar um tabuleiro N×N com `#` e `.`); *Maior sequência crescente* (tamanho da maior sequência de notas que só sobem).
- **Material de apoio:** Ex 49 a Ex 54; Exerc 32 a 36; Exercícios05 – Repetições; Aula04.5 – Revisão. Laços aninhados: **novo**.

---

## Parte IV – Organizando dados e código (≈ 56 p.)

### Capítulo 12 – Vetores (16 p.)
12.1 O problema das 35 variáveis
12.2 Declaração, índice começando em 0, tamanho fixo
12.3 Preenchendo e percorrendo um vetor com `para`
12.4 Busca, soma, média e valores acima da média
12.5 Vetores paralelos (nome e nota)
12.6 Vetor de contagem (frequência)
- **Situação-problema:** guardar as notas da turma para listar quem ficou acima da média.
- **Códigos explicados:** notas acima da média; artilheiro do time com vetores paralelos.
- **Testes de mesa:** vetor sendo preenchido posição por posição; busca de um valor.
- **Problemas estilo olimpíada:** *Eleição do grêmio* (contar votos com vetor de contagem); *Lista invertida*; *Quem esperou mais na fila*.
- **Material de apoio:** Ex 62 a Ex 68; Exerc 43 a 46; Aula05 – Vetores; Exercícios06 – Vetores (com resolvidos).

### Capítulo 13 – Matrizes (12 p.)
13.1 Linhas e colunas: tabela de notas por bimestre
13.2 Declaração e acesso `m[linha][coluna]`
13.3 Percorrendo com dois `para`
13.4 Totais por linha e por coluna; diagonais
- **Situação-problema:** notas dos 4 bimestres de cada aluno e a média final.
- **Códigos explicados:** boletim em matriz; mapa de poltronas do teatro.
- **Testes de mesa:** soma por linha em uma matriz 3×4.
- **Problemas estilo olimpíada:** *Campo minado* (contar as minas vizinhas de cada casa); *Quadrado mágico* (todas as linhas, colunas e diagonais têm a mesma soma?).
- **Material de apoio:** Ex 69 a Ex 72; Exerc 47 e 48.

### Capítulo 14 – Cadeias e bibliotecas do Portugol Studio (10 p.)
14.1 O que é uma biblioteca e como usar `inclua biblioteca … --> apelido`
14.2 Biblioteca `Matematica`: potência, raiz, arredondamento
14.3 Biblioteca `Texto`: tamanho, maiúsculas, extrair caracteres
14.4 Biblioteca `Util`: números sorteados e pausas
14.5 Biblioteca `Tipos`: converter texto em número
- **Situação-problema:** arredondar médias e padronizar os nomes dos alunos em maiúsculas.
- **Códigos explicados:** nomes em maiúsculas; jogo de adivinhação com número sorteado.
- **Testes de mesa:** percorrendo uma cadeia caractere por caractere.
- **Problemas estilo olimpíada:** *Palíndromo*; *Cifra de César*; *Contando vogais*.
- **Material de apoio:** Ex 73. Restante **novo**.

### Capítulo 15 – Funções e passagem de parâmetros (18 p.)
15.1 Por que dividir o programa em funções (receita dentro de receita)
15.2 Função sem parâmetro e sem retorno
15.3 Função com parâmetros
15.4 Função com retorno (`retorne`)
15.5 Escopo: variáveis locais e globais
15.6 Passagem por valor e por referência (`&`)
15.7 Vetores como parâmetro
- **Situação-problema:** o sistema de notas é reorganizado em `lerNotas`, `calcularMedia` e `mostrarSituacao`.
- **Códigos explicados:** sistema de notas com funções; biscoitos por valor (Ex 83) e por referência (Ex 84) lado a lado.
- **Testes de mesa:** pilha de chamadas de uma função; valor da variável antes e depois da passagem por referência.
- **Problemas estilo olimpíada:** *MDC pelo algoritmo de Euclides*; *Primos gêmeos* (com a função `ehPrimo`); *Ordenar três números* (com troca por referência).
- **Material de apoio:** Ex 74 a Ex 85; Exerc 49 a 55; Aula06 – Funções; Exercícios07 – Funções (com resolvidos).

---

## Parte V – De Portugol para JavaScript (≈ 68 p.)

Cada capítulo desta parte retoma problemas olímpicos já resolvidos em Portugol e mostra a solução em JavaScript lado a lado, para o leitor ver que a lógica é a mesma e só a sintaxe muda.

### Capítulo 16 – A mesma lógica, outra linguagem: JavaScript no console (16 p.)
16.1 Onde o JavaScript roda: console do navegador e VS Code + Node.js
16.2 Tabela de equivalências Portugol × JavaScript
16.3 `let` e `const` (e por que não usar `var`); tipagem dinâmica
16.4 Saída com `console.log` e entrada com `prompt()`
16.5 Texto para número: `Number()` e `parseInt()`
- **Códigos explicados:** boletim do capítulo 5 em JavaScript; o erro clássico `"7" + "8" = "78"`.
- **Testes de mesa:** o mesmo programa em Portugol e em JavaScript, coluna a coluna.
- **Problemas retomados:** *Ônibus da excursão*; *Troco na cantina*.
- **Material de apoio:** Aula07A – JavaScript Fundamentos (versões 1 e revisada).

### Capítulo 17 – Decisões e repetições em JavaScript (14 p.)
17.1 `if/else`, `else if` e `switch`
17.2 `===` versus `==`
17.3 `while`, `do…while` e `for`
- **Códigos explicados:** situação final do aluno; menu com `do…while`.
- **Testes de mesa:** `for` com acumulador.
- **Problemas retomados:** *Ano bissexto*; *Sequência de Collatz*; *Número primo*.
- **Material de apoio:** Aula07A. Restante **novo**.

### Capítulo 18 – Arrays e funções em JavaScript (14 p.)
18.1 Arrays: o vetor do JavaScript (tamanho variável, `push`, `length`)
18.2 Percorrendo arrays com `for` e `for…of`; arrays de arrays (matrizes)
18.3 Funções com `function`, parâmetros e `return`
18.4 Arrow functions (depois de `function`)
18.5 Não existe passagem por referência como no Portugol
- **Códigos explicados:** notas acima da média; funções do sistema de notas.
- **Testes de mesa:** `push` e `length` volta a volta.
- **Problemas retomados:** *Eleição do grêmio*; *Campo minado*; *MDC*.
- **Material de apoio:** **novo** (aproveitar exemplos das aulas 07A).

### Capítulo 19 – JavaScript na página: DOM e eventos (12 p.)
19.1 HTML mínimo: `input`, `button` e `div` de resultado
19.2 DOM: `document.querySelector`, `value` e `textContent`
19.3 Eventos: `addEventListener("click", …)`
19.4 Um pouco de CSS para deixar apresentável
- **Códigos explicados:** calculadora do ônibus da excursão na página.
- **Testes de mesa:** o que muda no DOM a cada clique.
- **Material de apoio:** Aula07B – JavaScript na página; Aula07C – Eventos e formulários; Aula07E – CSS básico; Lista 07B e gabarito.

### Capítulo 20 – Projeto final integrador (12 p.)
20.1 Requisitos do Sistema de Notas da Turma 1A na web
20.2 Planejando: do algoritmo em Portugol para a página
20.3 Construindo passo a passo (lançar notas, calcular médias, mostrar situação)
20.4 Testando e melhorando
- **Material de apoio:** Aula07D – Exercícios HTML/JS.

---

## Elementos pós-textuais (≈ 14 p.)

- Apêndice A – Referência rápida da sintaxe do Portugol Studio
- Apêndice B – Referência rápida Portugol × JavaScript
- Apêndice C – Mensagens de erro mais comuns do Portugol Studio e o que significam
- Apêndice D – Como treinar para olimpíadas de programação: a OBI, juízes on-line e a lista dos problemas do livro por dificuldade

Os gabaritos comentados ficaram no fim de cada capítulo, por isso não há apêndice de gabaritos.
- Referências

---

## Resumo de páginas

| Parte | Capítulos | Páginas |
|---|---|---|
| Pré-textuais | — | 8 |
| I – Primeiros passos | 1 a 5 | 64 |
| II – Tomando decisões | 6 a 8 | 44 |
| III – Repetindo tarefas | 9 a 11 | 46 |
| IV – Organizando dados e código | 12 a 15 | 56 |
| V – De Portugol para JavaScript | 16 a 20 | 68 |
| Pós-textuais | — | 14 |
| **Total** | **20** | **300** |

**Conteúdo previsto:** cerca de 40 códigos explicados, 30 testes de mesa, 240 exercícios sugeridos e 45 problemas e desafios estilo olimpíada (37 em Portugol e 8 retomados em JavaScript).

---

## Pontos para você decidir

1. **Número de capítulos.** Sua proposta original fala em 12 a 15; com 300 páginas ficaram 20. Se preferir menos capítulos e mais longos, dá para juntar 4 e 5, 9 e 10, 16 e 17, e 19 e 20 (ficariam 16).
2. **Ordem dos laços.** Segui a sua proposta (`enquanto`, `faca-enquanto`, `para`). O repositório atual usa a ordem inversa (`para` primeiro).
3. **Bibliotecas antes do uso.** Hoje `exercicio_27` (operadores lógicos) e `exercicio_48` (matriz) usam `inclua biblioteca` antes do capítulo de bibliotecas. Na nova ordem, ou eles mudam de lugar ou o capítulo 14 sobe.
4. **Origem dos exemplos atuais.** O `exercicio_4.por` imprime "Sejam bem-vindos ao livro sobre Algoritmos da Casa do Código", o que sugere que parte dos 85 exemplos acompanha outro livro publicado. Recomendo usar os arquivos como base de ideias e reescrever os enunciados e o contexto em torno do sistema de notas e dos personagens deste livro.
5. **Problemas olímpicos originais.** Os problemas listados são clássicos de treino (Collatz, primos, campo minado, palíndromo) com histórias novas. Não proponho copiar enunciados de provas da OBI; o Apêndice D indica onde encontrar as provas oficiais.
