# Apêndice D – Como treinar para olimpíadas de programação

Desde o capítulo 1, todo capítulo terminou com uma seção de **Treino olímpico**, com problemas que trazem uma história, uma tarefa, a entrada, a saída, as restrições e exemplos. Este apêndice explica de onde vem esse formato, como funciona a principal olimpíada de programação do Brasil e como usar os problemas do livro para treinar.

> **Atenção:** as regras de uma olimpíada mudam de um ano para outro. As informações abaixo foram conferidas no site oficial da OBI em dezembro de 2026. Antes de se inscrever, leia o regulamento do ano no site oficial.

---

## D.1 A OBI

A **Olimpíada Brasileira de Informática (OBI)** é promovida pela Sociedade Brasileira de Computação e organizada pelo Instituto de Computação da Unicamp. O site oficial é `olimpiada.ic.unicamp.br`. A inscrição é feita pela escola, que indica um professor como coordenador local.

Ela tem duas modalidades:

| Modalidade | Como é a prova | Níveis e quem participa |
| --- | --- | --- |
| **Iniciação** | No papel, com questões de múltipla escolha de lógica e raciocínio. Não precisa saber programar. | Júnior: 4º e 5º anos do Ensino Fundamental. Nível 1: 6º e 7º anos. Nível 2: 8º e 9º anos. |
| **Programação** | No computador. Você escreve programas que são corrigidos automaticamente. | Mirim (novo em 2026): até o 7º ano do Ensino Fundamental. Júnior: 8º e 9º anos. Nível 1: até o 1º ano do Ensino Médio. Nível 2: até o 3º ano do Ensino Médio. Sênior: 4º ano do Ensino Técnico e quem cursa pela primeira vez o 1º ano da graduação. |

Cada estudante participa de uma só modalidade e um só nível. A competição tem várias fases, da escola até a fase nacional, e as melhores pontuações recebem medalhas. Os melhores colocados podem ser convidados para os treinamentos e as seletivas das olimpíadas internacionais de informática.

Os problemas dos capítulos 1 a 4 (os "desafios de lógica", resolvidos no papel) treinam para a **Iniciação**. A partir do capítulo 5, quando o `leia` entrou, os problemas treinam para a **Programação**.

---

## D.2 Como funciona a prova de Programação

Na prova de 2026 do Nível Júnior, por exemplo, foram 2 horas para 3 tarefas, cada uma valendo 100 pontos. Estas são as regras que mais mudam o jeito de escrever o programa:

| Regra | O que significa para você |
| --- | --- |
| **Linguagens** | As provas de 2026 aceitaram C, C++, Pascal, Java, JavaScript e Python 3. **Portugol não é aceito.** Por isso este livro termina em JavaScript. |
| **Entrada e saída padrão** | O programa lê do teclado e escreve na tela, como o `leia` e o `escreva`. Não se usam arquivos nem interface gráfica. |
| **Nada de mensagens** | A correção é feita por um programa que compara a sua saída com a resposta certa, caractere por caractere. Um `"Digite N: "` a mais deixa a resposta **errada**. |
| **Casos de teste secretos** | O programa roda com várias entradas além dos exemplos do enunciado. Passar nos exemplos não garante nota. |
| **Limite de tempo** | Cada caso tem um tempo máximo. Um programa certo, mas lento demais nas entradas grandes, perde pontos. |
| **Subtarefas** | A tarefa é dividida em partes, cada uma com restrições menores. Resolver só os casos pequenos já garante parte dos pontos. |
| **Várias submissões** | Você pode enviar até 50 vezes por tarefa. Vale a melhor nota de cada subtarefa. |

> **Dica:** leia as **restrições** antes de começar. Elas dizem o tamanho das entradas e, portanto, quão rápido o programa precisa ser. Com N até 100, quase qualquer solução serve. Com N até 1 000 000, dois laços aninhados de 1 até N (capítulo 11) são lentos demais.

---

## D.3 Do Portugol para a prova

O jeito de treinar que este livro propõe tem três passos:

1. **Resolva em Portugol.** Faça o algoritmo, o teste de mesa com os exemplos e rode no Portugol Studio. É aqui que está o raciocínio.
2. **Traduza para JavaScript** com o Apêndice B.
3. **Troque o `prompt` pela entrada padrão.** O `prompt` que usamos nos capítulos 16 a 18 existe no navegador. No ambiente de correção, o programa roda no Node.js e lê o que foi digitado de uma vez.

Veja os três passos com o Problema 1 do capítulo 5, "Ônibus da excursão" (N alunos, ônibus com C lugares, quantos ônibus?).

**Passo 1, em Portugol**, sem nenhuma mensagem antes do `leia`:

```portugol
programa
{
	funcao inicio()
	{
		inteiro N, C

		leia(N)
		leia(C)
		escreva((N + C - 1) / C, "\n")
	}
}
```

**Passo 2, em JavaScript com `prompt`**, como nos capítulos 16 a 18:

```javascript
const N = Number(prompt());
const C = Number(prompt());
console.log(Math.floor((N + C - 1) / C));
```

**Passo 3, em JavaScript lendo a entrada padrão:**

```javascript nao-executar
const dados = require("fs").readFileSync(0, "utf8").trim().split(/\s+/).map(Number);
const N = dados[0];
const C = dados[1];
console.log(Math.floor((N + C - 1) / C));
```

| Trecho | O que faz |
| --- | --- |
| `require("fs").readFileSync(0, "utf8")` | Lê **toda** a entrada de uma vez, como um texto só. O `0` é a entrada padrão. |
| `.trim()` | Tira espaços e quebras de linha do começo e do fim. |
| `.split(/\s+/)` | Separa o texto em pedaços em cada espaço ou quebra de linha. Assim tanto faz se os números vieram na mesma linha ou em linhas separadas. |
| `.map(Number)` | Converte cada pedaço em número, como o `Number(prompt())` fazia um por um. |
| `Math.floor(...)` | A divisão inteira do Portugol, que em JavaScript precisa ser pedida (Apêndice B). |

Com a entrada `90` e `40`, as três versões mostram `3`. Para testar a versão do passo 3 no seu computador, salve como `onibus.js` e rode `node onibus.js` no terminal; digite os números e termine com Ctrl+D (Linux e macOS) ou Ctrl+Z seguido de Enter (Windows).

> **Curiosidade:** quando a entrada tem muitos valores, como uma lista de N notas, use um contador que avança: `let pos = 0;` e, a cada valor, `dados[pos++]`. É o mesmo papel que o `leia` cumpria a cada chamada.

---

## D.4 Antes de enviar: lista de conferência

1. O programa mostra **só** o que a seção "Saída" pede? Nada de "Digite", "Resultado:" ou espaços a mais.
2. Rodou com **todos** os exemplos do enunciado, comparando a saída caractere por caractere?
3. Testou os **casos extremos** das restrições? O menor valor (N = 1, uma lista com um só elemento, zero) e o maior.
4. As variáveis comportam o **maior valor** possível? Em Portugol, `inteiro` vai até pouco mais de 2 bilhões. Em JavaScript, `number` é exato até cerca de 9 quatrilhões (2^53).
5. O programa é **rápido o bastante** para o maior N? Conte quantas voltas os laços dão no pior caso. Como regra prática, algumas dezenas de milhões de operações por segundo é um bom limite para JavaScript.
6. Se não conseguiu a solução completa, envie uma que resolva **pelo menos as subtarefas menores**. Ponto parcial é ponto.

---

## D.5 Onde treinar

| Site | O que tem |
| --- | --- |
| **OBI, seção "Pratique"** (`olimpiada.ic.unicamp.br/pratique`) | Problemas das provas anteriores, separados por modalidade e nível, e as provas em PDF. É o primeiro lugar para treinar. |
| **OBI, seções "Estude" e "Ementas"** | Materiais de estudo e o conteúdo esperado em cada nível. |
| **NEPS Academy** (`neps.academy`) | Juiz on-line em português, com muitos problemas de provas da OBI e cursos. Você envia o código e recebe a correção na hora. |
| **beecrowd** (`beecrowd.com`) | Juiz on-line com milhares de problemas em português, organizados por assunto e dificuldade. |
| **NOIC** (`noic.com.br`) | Roteiro de estudos e guias gratuitos para a OBI, feitos por ex-olímpicos. |

> **Atenção:** não copie soluções da internet para "passar" um problema. O juiz aceita, mas você não aprende. Se travar, faça o teste de mesa (capítulo 1), resolva um caso menor à mão e só depois procure uma dica.

---

## D.6 Os problemas do livro por dificuldade

Os problemas dos capítulos 16 a 18 retomam, em JavaScript, problemas de capítulos anteriores. Eles estão indicados na coluna "Também em".

### Desafios de lógica, no papel (treino para a Iniciação)

| Capítulo | Problema | Ideia principal |
| --- | --- | --- |
| 1 | Travessia do rio | Planejar uma sequência de passos com restrições |
| 1 | A fila da cantina | Ordem e posições |
| 1 | Álbum de figurinhas | Escrever um algoritmo com contas em pseudocódigo |

### Nível 1 – Aquecimento: contas e sequência

| Capítulo | Problema | Ideia principal | Também em |
| --- | --- | --- | --- |
| 2 | Placar eletrônico | Formatar a saída exatamente | |
| 2 | Troféu em ASCII | Saída com espaços contados | |
| 3 | Troca de lugares | Troca de valores com variável auxiliar | |
| 3 | Rodízio das cadeiras | Troca circular de três valores | |
| 4 | Pacotes de figurinhas | Divisão inteira e resto | |
| 4 | Relógio da escola | Conversão de unidades com `/` e `%` | |
| 5 | Ônibus da excursão | Divisão arredondada para cima | Cap. 16 |
| 5 | Troco na cantina | Decompor um valor em notas e moedas | Cap. 16 |
| 6 | Elevador lotado | Soma e uma decisão simples | |
| 6 | Par ou ímpar na hora do recreio | Resto da divisão por 2 | |

### Nível 2 – Decisões e repetições

| Capítulo | Problema | Ideia principal | Também em |
| --- | --- | --- | --- |
| 7 | Ano bissexto | Condições combinadas com `e` e `ou` | Cap. 17 e 19 |
| 7 | Triângulo | Várias condições ao mesmo tempo | |
| 7 | Desempate do campeonato | Critérios de desempate em ordem | |
| 8 | Calculadora de bolso | `escolha` por operador | |
| 8 | Dia da semana | `escolha` de número para nome | |
| 9 | Soma até o zero | Laço com valor de parada | |
| 9 | Sequência de Collatz | Laço até uma condição | Cap. 17 |
| 9 | Dígitos | Separar dígitos com `/` e `%` | |
| 10 | Senha do cofre | Repetir até acertar | |
| 10 | Caixa eletrônico | Contar cédulas de um saque | |
| 11 | Número primo | Laço contando divisores | Cap. 17 |
| 11 | Tabuleiro de xadrez | Laços aninhados | |
| 14 | Contando vogais | Percorrer uma cadeia | |
| 15 | MDC pelo algoritmo de Euclides | Função com laço | Cap. 18 |
| 15 | Ordenar três números | Funções e trocas | |
| 20 | Situação da turma | Contar por categoria | |

### Nível 3 – Vetores, matrizes e combinações

| Capítulo | Problema | Ideia principal | Também em |
| --- | --- | --- | --- |
| 11 | Maior sequência crescente | Guardar o melhor resultado até agora | |
| 12 | Eleição do grêmio | Vetor de contadores | Cap. 18 |
| 12 | Lista invertida | Percorrer o vetor ao contrário | |
| 12 | Quem esperou mais na fila | Média e comparação com cada elemento | |
| 13 | Campo minado | Vizinhos numa matriz | Cap. 18 |
| 13 | Quadrado mágico | Somas de linhas, colunas e diagonais | |
| 14 | Palíndromo | Comparar as duas pontas de uma cadeia | |
| 14 | Cifra de César | Converter caracteres e usar resto | |
| 15 | Primos gêmeos | Reaproveitar uma função | |
| 20 | Melhor aluno | Maior média da turma | |
| 20 | Ranking da turma | Ordenação por seleção, com desempate pelo nome | |

Os problemas do capítulo 19 (Ano bissexto na página, Placar do recreio e Lista de chamada) usam botões e campos de uma página. São ótimos para praticar o DOM, mas fogem do formato da OBI, que só usa entrada e saída padrão.

> **Dica:** um bom ritmo de treino é resolver dois ou três problemas por semana, sempre com o teste de mesa no papel antes de digitar. Quando um nível ficar fácil, passe para o seguinte e, depois, para os problemas da seção "Pratique" do site da OBI.
