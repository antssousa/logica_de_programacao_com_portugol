# Gabarito comentado – Capítulo 19 – JavaScript na página: DOM e eventos

**Para pensar.**

| Passo | Clique com | onibus | resultado.textContent (depois) |
| --- | --- | --- | --- |
| 1 | (carregamento) | | `""` |
| 2 | 90 e 40 | 3 | `3 ônibus; ` |
| 3 | 80 e 40 | 2 | `3 ônibus; 2 ônibus; ` |
| 4 | 1 e 50 | 1 | `3 ônibus; 2 ônibus; 1 ônibus; ` |

É o padrão do acumulador (capítulo 9), aplicado a texto: o novo valor é o valor antigo mais um pedaço. Para cada cálculo ficar numa linha, uma forma simples é usar um elemento `<ul>` e acrescentar `<li>`, assunto que você encontra no MDN ao pesquisar `createElement`.

**Exercício 19.1**

a) HTML
b) CSS
c) JavaScript
d) HTML
e) CSS

**Exercício 19.2**

a) `"17"` (texto)
b) `18`
c) `"171"`

**Exercício 19.3** Falta o `#` em `"saida"`; uma `div` usa `textContent`, não `value`; `mostrar()` com parênteses no `addEventListener`. Correção:

```javascript nao-executar
const saida = document.querySelector("#saida")
function mostrar() {
  saida.textContent = "Olá!"
}
document.querySelector("#botao").addEventListener("click", mostrar)
```

**Exercício 19.4**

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

**Exercício 19.5**

```html
<body>
  <input id="nome">
  <button id="cumprimentar">Cumprimentar</button>
  <div id="saida"></div>
  <script>
    const campoNome = document.querySelector("#nome")
    const saida = document.querySelector("#saida")

    function cumprimentar() {
      if (campoNome.value === "") {
        saida.textContent = "Digite seu nome."
      } else {
        saida.textContent = "Olá, " + campoNome.value + "!"
      }
    }

    document.querySelector("#cumprimentar").addEventListener("click", cumprimentar)
  </script>
</body>
```

Com `Bia`, a `div` mostra `Olá, Bia!`. Comentário: sem `type`, o `input` aceita qualquer texto.

**Exercício 19.6** A solução abaixo já inclui o Exercício 19.7. Sem a parte da situação e das cores, ela é a resposta do 6.

**Exercício 19.7**

```html
<body>
  <input id="n1" type="number">
  <input id="n2" type="number">
  <input id="n3" type="number">
  <button id="calcular">Calcular</button>
  <div id="saida"></div>
  <script>
    const saida = document.querySelector("#saida")

    function calcular() {
      const n1 = Number(document.querySelector("#n1").value)
      const n2 = Number(document.querySelector("#n2").value)
      const n3 = Number(document.querySelector("#n3").value)
      const media = (n1 + n2 + n3) / 3

      let situacao
      if (media >= 7) {
        situacao = "Aprovado"
        saida.style.color = "green"
      } else if (media >= 5) {
        situacao = "Recuperação"
        saida.style.color = "black"
      } else {
        situacao = "Reprovado"
        saida.style.color = "red"
      }
      saida.textContent = "Média " + media.toFixed(1) + ": " + situacao
    }

    document.querySelector("#calcular").addEventListener("click", calcular)
  </script>
</body>
```

Com 8, 6.5 e 9, a `div` mostra `Média 7.8: Aprovado`, em verde. Comentário: o `toFixed(1)` usa ponto decimal, como o `escreva` do Portugol. A cor da recuperação é definida também, para que um aprovado seguido de uma recuperação não continue verde.

**Exercício 19.8**

```html
<body>
  <input id="temp" type="number">
  <button id="paraF">Para Fahrenheit</button>
  <button id="paraC">Para Celsius</button>
  <div id="saida"></div>
  <script>
    const campo = document.querySelector("#temp")
    const saida = document.querySelector("#saida")

    function paraFahrenheit() {
      const c = Number(campo.value)
      saida.textContent = c + " °C = " + (c * 9 / 5 + 32) + " °F"
    }

    function paraCelsius() {
      const f = Number(campo.value)
      saida.textContent = f + " °F = " + ((f - 32) * 5 / 9) + " °C"
    }

    document.querySelector("#paraF").addEventListener("click", paraFahrenheit)
    document.querySelector("#paraC").addEventListener("click", paraCelsius)
  </script>
</body>
```

Com 100 e Para Fahrenheit, a `div` mostra `100 °C = 212 °F`. Comentário: os parênteses em volta das contas são obrigatórios: sem eles, o `+` juntaria textos antes de fazer a soma.

**Exercício 19.9** É o Problema 2 com outro formato de saída: troque a linha que escreve o placar por `placar.textContent = "A " + golsA + " x " + golsB + " B"`.

**Exercício 19.10**

```html
<body>
  <input id="chute" type="number">
  <button id="chutar">Chutar</button>
  <div id="saida"></div>
  <script>
    const secreto = Math.floor(Math.random() * 100) + 1
    let tentativas = 0
    const saida = document.querySelector("#saida")

    function chutar() {
      const palpite = Number(document.querySelector("#chute").value)
      tentativas++
      if (palpite < secreto) {
        saida.textContent = "Mais alto"
      } else if (palpite > secreto) {
        saida.textContent = "Mais baixo"
      } else {
        saida.textContent = "Acertou em " + tentativas + " tentativas!"
      }
    }

    document.querySelector("#chutar").addEventListener("click", chutar)
  </script>
</body>
```

Comentário: o sorteio fica fora da função, para acontecer uma vez só; dentro, cada clique sortearia outro número. Compare com o capítulo 17: não há `do...while`, porque quem repete agora é o usuário, clicando.

**Exercício 19.11**

```html
<body>
  <input id="item">
  <button id="adicionar">Adicionar</button>
  <div id="saida"></div>
  <script>
    const itens = []
    const campo = document.querySelector("#item")
    const saida = document.querySelector("#saida")

    function adicionar() {
      if (campo.value !== "") {
        itens.push(campo.value)
      }
      saida.textContent = itens.length + " item(ns): " + itens.join(", ")
    }

    document.querySelector("#adicionar").addEventListener("click", adicionar)
  </script>
</body>
```

Com `pão` e depois `leite`, a `div` mostra `2 item(ns): pão, leite`.

**Exercício 19.12**

```html
<body>
  <input id="numero" type="number">
  <div id="saida"></div>
  <script>
    const campo = document.querySelector("#numero")
    const saida = document.querySelector("#saida")

    function mostrarDobro() {
      saida.textContent = "Dobro: " + Number(campo.value) * 2
    }

    campo.addEventListener("input", mostrarDobro)
  </script>
</body>
```

Digitando `2` e depois `1` (o campo fica com `21`), a `div` mostra `Dobro: 4` e depois `Dobro: 42`. Comentário: o evento é do campo, não de um botão.

**Exercício 19.13** Acrescente ao fim da função `calcular`, depois de mostrar o resultado:

```javascript nao-executar
campoAlunos.value = ""
campoAlunos.focus()
```

Atribuir ao `value` troca o que está no campo; `focus()` coloca o cursor nele, para o usuário já digitar o próximo número.

### Treino olímpico

**Problema 1.**

```html
<body>
  <input id="ano" type="number">
  <button id="verificar">Verificar</button>
  <div id="resposta"></div>
  <script>
    const campoAno = document.querySelector("#ano")
    const resposta = document.querySelector("#resposta")

    function bissexto(a) {
      return (a % 4 === 0 && a % 100 !== 0) || a % 400 === 0
    }

    function verificar() {
      if (campoAno.value === "") {
        resposta.textContent = "Digite um ano"
        return
      }
      const A = Number(campoAno.value)
      if (bissexto(A)) {
        resposta.textContent = A + " é bissexto"
      } else {
        resposta.textContent = A + " não é bissexto"
      }
    }

    document.querySelector("#verificar").addEventListener("click", verificar)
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
    let golsA = 0
    let golsB = 0
    const placar = document.querySelector("#placar")

    function mostrar() {
      placar.textContent = golsA + " x " + golsB
    }

    document.querySelector("#golA").addEventListener("click", () => {
      golsA++
      mostrar()
    })
    document.querySelector("#golB").addEventListener("click", () => {
      golsB++
      mostrar()
    })
    document.querySelector("#zerar").addEventListener("click", () => {
      golsA = 0
      golsB = 0
      mostrar()
    })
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

Comentário: as funções curtas de cada botão foram escritas como funções de seta direto no `addEventListener` (capítulo 18). A função `mostrar` evita repetir a montagem do placar três vezes. Os gols ficam fora das funções para durar entre os cliques.

**Problema 3.**

```html
<body>
  <input id="nome">
  <button id="adicionar">Adicionar</button>
  <div id="lista">0 aluno(s): </div>
  <script>
    const nomes = []
    const campoNome = document.querySelector("#nome")
    const lista = document.querySelector("#lista")

    function adicionar() {
      if (campoNome.value !== "") {
        nomes.push(campoNome.value)
      }
      lista.textContent = nomes.length + " aluno(s): " + nomes.join(", ")
      campoNome.value = ""
    }

    document.querySelector("#adicionar").addEventListener("click", adicionar)
  </script>
</body>
```

Teste de mesa com o exemplo 2:

| Passo | Ação | nome.value (antes do clique) | nomes | lista.textContent | nome.value (depois) |
| --- | --- | --- | --- | --- | --- |
| 1 | (carregamento) | `""` | [] | `0 aluno(s): ` | `""` |
| 2 | digita Caio e clica | `"Caio"` | ["Caio"] | `1 aluno(s): Caio` | `""` |
| 3 | clica com o campo vazio | `""` | ["Caio"] | `1 aluno(s): Caio` | `""` |

Comentário: o array `nomes` é `const`, mas cresce com `push`: o `const` impede trocar o array, não alterar o conteúdo (capítulo 18). O `join(", ")` só põe a vírgula entre os nomes, então não sobra vírgula no fim.
