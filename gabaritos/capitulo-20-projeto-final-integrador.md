# Gabarito comentado – Capítulo 20 – Projeto final integrador

**Para pensar.** Com três notas por aluno, sim: a média das médias é (soma de cada aluno / 3) somada e dividida por N, que é igual à soma de todas as notas dividida por 3N. Com quantidades diferentes de notas, não. Exemplo: o aluno A tem as notas 10 e 10 (média 10); o aluno B tem 4, 4 e 4 (média 4).

| Passo | Cálculo | Conta | Resultado |
| --- | --- | --- | --- |
| 1 | média das médias | (10 + 4) / 2 | 7 |
| 2 | média de todas as notas | (10 + 10 + 4 + 4 + 4) / 5 | 6.4 |

Qual é a "certa" depende do que a escola decide: na primeira, cada aluno pesa igual; na segunda, cada nota. É uma decisão que vira requisito.

**Exercício 20.1**

a) não conferível
b) conferível
c) conferível
d) não conferível (seria conferível com um número: "deve mostrar o boletim em menos de 1 segundo").

**Exercício 20.2** 6.9 (ou um valor logo abaixo de 7), 7 exatamente e 7.1. O 7 é o mais importante: ele separa `>` de `>=`.

**Exercício 20.3** O nome da Bia entraria em `nomes`, mas a média não entraria em `medias`. A partir daí, `nomes[1]` seria a Bia e `medias[1]` seria a média do próximo aluno lançado: o boletim passaria a mostrar médias com os nomes errados.

**Exercício 20.4** Para separar cálculo de exibição: as funções podem ser testadas no console, e a forma de mostrar (um `pre`, uma tabela) pode mudar sem mexer nos cálculos.

**Exercício 20.5** No fim de `lancar`, depois de `atualizar()`:

```javascript nao-executar
for (const id of ["#nome", "#n1", "#n2", "#n3", "#freq"]) {
  document.querySelector(id).value = ""
}
document.querySelector("#nome").focus()
```

**Exercício 20.6** Um botão `<button id="desfazer">Desfazer</button>` e:

```javascript nao-executar
function desfazer() {
  if (nomes.length > 0) {
    nomes.pop()
    medias.pop()
    situacoes.pop()
  }
  if (nomes.length > 0) {
    atualizar()
  } else {
    document.querySelector("#boletim").textContent = "Nenhum aluno lançado."
    document.querySelector("#resumo").textContent = ""
  }
}

document.querySelector("#desfazer").addEventListener("click", desfazer)
```

Comentário: `pop()` remove o último elemento. Os três arrays perdem o último juntos, mantendo a correspondência. Com a turma vazia, `resumo()` dividiria por zero e mostraria `NaN`; por isso o caso especial.

**Exercício 20.7** Dentro do laço de `resumo()`, uma variável `pior` igual a `melhor`, com `if (medias[i] < medias[pior]) { pior = i }`, e uma linha a mais no texto: `"Menor média: " + nomes[pior]`.

**Exercício 20.8**

```javascript
function media(n1, n2, n3) {
  return (n1 + n2 + n3) / 3
}

function situacao(m, frequencia) {
  if (frequencia < 75) {
    return "Reprovado por falta"
  } else if (m >= 7) {
    return "Aprovado"
  } else if (m >= 5) {
    return "Recuperação"
  }
  return "Reprovado por nota"
}

function testar(nomeDoCaso, obtido, esperado) {
  if (obtido === esperado) {
    console.log("OK     ", nomeDoCaso)
  } else {
    console.log("FALHOU ", nomeDoCaso, "obtido:", obtido, "esperado:", esperado)
  }
}

testar("T1 Ana", situacao(media(8, 7, 9), 90), "Aprovado")
testar("T1 Caio", situacao(media(6, 5, 4), 80), "Recuperação")
testar("T1 Davi", situacao(media(9, 9, 8), 60), "Reprovado por falta")
testar("T5", situacao(media(7, 7, 7), 75), "Aprovado")
testar("T6", situacao(media(5, 5, 5), 74), "Reprovado por falta")
testar("T7", situacao(media(0, 0, 0), 100), "Reprovado por nota")
```

Saída: seis linhas começando com `OK`. Comentário: isso é um teste automatizado em miniatura. Mude `m >= 7` para `m > 7` e rode de novo: o T5 passa a mostrar `FALHOU`. Testes assim avisam na hora quando uma mudança quebra uma regra.

**Exercício 20.9** Requisito: "Recusar nota com mais de uma casa decimal." Em `lerNumero`, antes do `return x`:

```javascript nao-executar
if (!Number.isInteger(x * 10)) {
  return NaN
}
```

Comentário: 7.3 × 10 = 73 é inteiro; 7.25 × 10 = 72.5 não é. Conferimos todos os valores de 0.0 a 10.0 digitados com uma casa, e o teste funciona para todos. Mas cuidado com números que vêm de contas: `0.1 * 3` dá `0.30000000000000004`, e `0.1 * 3 * 10` não é inteiro. Reais guardados no computador podem ter pequenos erros de arredondamento, e esse teste só é seguro com o valor exatamente como foi digitado.

**Exercício 20.10** A estrutura de dados vira:

```javascript nao-executar
const alunos = []
alunos.push({ nome: nome, media: m, situacao: situacao(m, freq) })
```

e, no boletim, `alunos[i].nome`, `alunos[i].media`, `alunos[i].situacao`. Um array só, sem risco de desencontro (erro comum 6).

**Exercício 20.11** Depois de cada alteração, `localStorage.setItem("turma1A", JSON.stringify(alunos))`. Ao carregar a página: `const salvo = localStorage.getItem("turma1A"); if (salvo !== null) { alunos.push(...JSON.parse(salvo)); atualizar() }`. O `JSON.stringify` transforma o array em texto, porque o `localStorage` só guarda textos.

**Exercício 20.12** Adapte a solução do Problema 3 para os três arrays paralelos: a cada troca de posição, troque nos três arrays, e chame `atualizar()` no fim.

**Exercício 20.13** Resposta pessoal. Confira se cada requisito é conferível e se cada um tem pelo menos um caso de teste.

### Treino olímpico

**Problema 1.**

```javascript
const N = Number(prompt())
let aprovados = 0
let recuperacao = 0
let reprovNota = 0
let reprovFalta = 0

for (let k = 0; k < N; k++) {
  const n1 = Number(prompt())
  const n2 = Number(prompt())
  const n3 = Number(prompt())
  const freq = Number(prompt())
  const m = (n1 + n2 + n3) / 3

  if (freq < 75) {
    reprovFalta++
  } else if (m >= 7) {
    aprovados++
  } else if (m >= 5) {
    recuperacao++
  } else {
    reprovNota++
  }
}

console.log(aprovados, recuperacao, reprovNota, reprovFalta)
```

Teste de mesa com o exemplo 2:

| Passo | k | Notas | freq | m | Caminho | Contadores (A R N F) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7, 7, 7 | 75 | 7 | freq < 75? false; m >= 7? true | 1 0 0 0 |
| 2 | 1 | 0, 0, 0 | 100 | 0 | m >= 7? false; m >= 5? false | 1 0 1 0 |

Saída: `1 0 1 0`. Comentário: o exemplo 2 é feito de limites: 75 de frequência e média 7 exatas aprovam; nota 0 é válida.

**Problema 2.**

```javascript
const N = Number(prompt())
let melhorNome = ""
let melhorMedia = -1

for (let k = 0; k < N; k++) {
  const nome = prompt()
  const m = (Number(prompt()) + Number(prompt()) + Number(prompt())) / 3
  if (m > melhorMedia) {
    melhorMedia = m
    melhorNome = nome
  }
}

console.log(melhorNome, melhorMedia.toFixed(1))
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
const N = Number(prompt())
const nomes = []
const medias = []
const textos = []

for (let k = 0; k < N; k++) {
  nomes.push(prompt())
  const t = prompt()
  textos.push(t)
  medias.push(Number(t))
}

function vemAntes(i, j) {
  if (medias[i] !== medias[j]) {
    return medias[i] > medias[j]
  }
  return nomes[i] < nomes[j]
}

function trocar(v, i, j) {
  const aux = v[i]
  v[i] = v[j]
  v[j] = aux
}

for (let i = 0; i < N - 1; i++) {
  let primeiro = i
  for (let j = i + 1; j < N; j++) {
    if (vemAntes(j, primeiro)) {
      primeiro = j
    }
  }
  trocar(nomes, i, primeiro)
  trocar(medias, i, primeiro)
  trocar(textos, i, primeiro)
}

for (let i = 0; i < N; i++) {
  console.log(i + 1, nomes[i], textos[i])
}
```

Teste de mesa com o exemplo 1 (nomes = [Caio, Ana, Davi, Bia], medias = [5, 8, 8, 9.5]):

| Passo | i | Busca do primeiro (de i até o fim) | primeiro | nomes depois da troca |
| --- | --- | --- | --- | --- |
| 1 | 0 | Bia (9.5) vem antes de todos | 3 | [Bia, Ana, Davi, Caio] |
| 2 | 1 | Ana e Davi empatam com 8; `"Ana" < "Davi"` | 1 | [Bia, Ana, Davi, Caio] |
| 3 | 2 | Davi (8) vem antes de Caio (5) | 2 | [Bia, Ana, Davi, Caio] |

Saída: `1 Bia 9.5`, `2 Ana 8`, `3 Davi 8` e `4 Caio 5`. Comentário: a função `vemAntes` concentra todo o critério do ranking; para mudar a regra (por exemplo, ordenar só por nome), basta mudar essa função. O array `textos` guarda a média como foi lida, para que a saída mostre `9.5` e `8` exatamente como na entrada. Os três arrays são trocados juntos, como no Exercício 20.12. A comparação `nomes[i] < nomes[j]` funciona porque os nomes não têm acento e começam com maiúscula; com acentos, seria preciso `localeCompare`, assunto para pesquisar no MDN.
