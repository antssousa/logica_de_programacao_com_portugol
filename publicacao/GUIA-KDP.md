# Guia: publicar o livro na Amazon KDP (a partir do Brasil)

Pesquisado em 9 de dezembro de 2026 nas páginas de ajuda do KDP (links no fim). As regras do KDP mudam com frequência: confira os números de preço e de margem na tela de cadastro antes de publicar.

## 1. Cinco decisões antes de começar

1. **O livro impresso do KDP não é vendido na Amazon.com.br.** A ajuda do KDP diz que Amazon.com.br, .in e .com.mx não oferecem distribuição de capa comum nem de capa dura. A capa comum do KDP só aparece nas lojas dos EUA, Europa, Reino Unido, Japão etc. Para o leitor brasileiro, o caminho no KDP é o **eBook Kindle**. Se quiser o impresso vendido no Brasil, use uma gráfica de impressão sob demanda nacional (por exemplo, Clube de Autores ou UICLAP; não pesquisei as condições delas aqui) com o mesmo PDF de miolo.
2. **Royalties de 70% no Brasil exigem KDP Select.** Para vendas na Amazon.com.br, os 70% só valem se o eBook estiver no KDP Select **e** com preço entre **R$ 5,99 e R$ 31,99**. Fora disso, 35% (preço de R$ 1,99 a R$ 400; o mínimo sobe para R$ 3,99 acima de 3 MB e R$ 5,99 acima de 10 MB). No plano de 70% o KDP também desconta um custo de entrega por MB do arquivo.
3. **KDP Select é exclusividade do digital.** Enquanto o eBook estiver inscrito (períodos de 90 dias, que renovam sozinhos), você **não pode distribuir a versão digital em nenhum outro lugar**, nem no seu site, nem um PDF no Drive ou no SUAP para os alunos. Em troca, o livro entra no Kindle Unlimited e você recebe por páginas lidas. O impresso não entra na exclusividade. Se você quer dar o PDF aos alunos, fique fora do Select e aceite os 35% no Brasil.
4. **Declaração de conteúdo gerado por IA.** No cadastro, o KDP pergunta se o texto, as imagens ou a tradução foram gerados por IA. Pela definição do KDP, texto produzido por uma ferramenta de IA conta como "gerado" mesmo que tenha sido muito editado depois; "assistido" é quando você escreveu e usou IA para revisar ou dar ideias. Como os capítulos deste livro foram redigidos com IA e revisados por você, a resposta honesta para **texto** é "sim". Segundo as notícias da época da regra (2023), a informação não aparece para o comprador. Você continua responsável pelo conteúdo e por direitos autorais.
5. **ISBN.** O eBook não precisa de ISBN (a Amazon dá um ASIN). Para a capa comum, o KDP dá um **ISBN gratuito**, que só vale no KDP e mostra a editora como "Independently published". Se você quer o mesmo ISBN na gráfica brasileira e ficha catalográfica, compre o seu na **CBL** (única agência no Brasil desde 2020; veja o preço atual em cblservicos.org.br). Cada formato (eBook, impresso) usa um ISBN diferente.

## 2. Requisitos técnicos

### eBook Kindle

| Item | Requisito / recomendação |
| --- | --- |
| Arquivo do miolo | **EPUB** (recomendado), DOCX ou KPF (Kindle Create). MOBI não serve para layout fixo desde março/2025. |
| Layout | Refluível (o leitor muda a fonte e o tamanho). Não use PDF para eBook. |
| Conferência | Abra o EPUB no **Kindle Previewer** (gratuito) e olhe celular, tablet e Kindle e-ink antes de enviar. |
| Capa | JPEG ou TIFF, RGB, ideal **1600 × 2560 px** (proporção 1,6:1), mínimo 625 × 1000 px. Capa branca: borda cinza fina. |
| Código | Linhas curtas (até ~60 colunas), sem tabulação, fonte monoespaçada. O pipeline abaixo já troca tabulação por espaços e corrige a "linha em branco entre linhas de código" do Kindle. |
| Diagramas | Viram PNG (o pipeline renderiza os Mermaid). Coloque texto alternativo. |
| Tabelas | Até 4 ou 5 colunas. Testes de mesa largos ficam ilegíveis no celular: confira no Previewer. |

### Capa comum (paperback)

| Item | Requisito / recomendação |
| --- | --- |
| Formato (trim) | Recomendo **6 × 9 pol. (15,24 × 22,86 cm)**, comum em livros técnicos. Com o pipeline atual o livro dá **428 páginas** nesse formato. |
| Arquivo | **PDF** com fontes embutidas, páginas do tamanho do trim (sem sangria no miolo; sangria só se alguma imagem for até a borda). |
| Margens mínimas | Lado da lombada: 0,375" (24–150 p.), 0,5" (151–300), **0,625" (301–500)**, 0,75" (501–700). Externas, topo e base: 0,25" sem sangria. O nosso PDF usa 0,8" na lombada e 0,55" fora. |
| Papel | Branco (melhor para código e tabelas) ou creme. Miolo preto e branco. |
| Capa | **PDF único** com contracapa + lombada + frente, sangria de 0,125" (3,2 mm) em volta. A largura da lombada depende do número de páginas e do papel: use a calculadora e o modelo de capa do KDP. Texto na lombada só a partir de ~80 páginas (o nosso caso). Deixe livre a área do código de barras na contracapa. |
| Prova | Peça uma **cópia de prova** antes de publicar (chega dos EUA; demora e paga frete). |

## 3. Preço e royalties

**eBook (Amazon.com.br):** 70% com KDP Select e preço de R$ 5,99 a R$ 31,99; 35% nos outros casos. Em julho de 2026 a faixa de 70% na Amazon.com subiu para US$ 2,99–12,99, com "mudanças equivalentes" nas outras lojas; confira na tela se o teto em reais mudou.

**Capa comum:** royalty = taxa × preço − custo de impressão. A taxa é **60%** a partir de US$ 9,99 / € 9,99 / £ 7,99 e **50%** abaixo disso (regra de junho/2025). O custo de impressão é um valor fixo mais um valor por página; para 428 páginas em P&B, use a calculadora do KDP para ver o preço mínimo.

## 4. Impostos (autor pessoa física no Brasil)

- No cadastro, faça a **entrevista fiscal** (formulário W-8BEN) informando o CPF como número de identificação fiscal estrangeiro. Ele vale até o fim do terceiro ano após a assinatura.
- **EUA:** o Brasil não tem tratado de imposto de renda com os EUA, então as vendas sujeitas à retenção americana (como eBooks na Amazon.com) têm **30% retidos na fonte**.
- **Brasil:** os pagamentos de vendas na loja Kindle do Brasil têm **IRRF** retido pela Amazon pela tabela progressiva, quando o pagamento do mês passa do mínimo.
- Receitas do exterior entram no carnê-leão e na declaração anual. Confirme a forma de declarar com um contador.

## 5. Metadados (o que digitar no cadastro)

- **Idioma:** Português. **Título e subtítulo** iguais aos da capa.
- **Autor** e, se quiser, colaboradores. **Descrição:** até 4.000 caracteres; diga para quem é o livro (ensino médio e técnico, iniciantes, professores), o que tem (testes de mesa, exercícios com gabarito, problemas estilo OBI, JavaScript no fim) e que os códigos foram testados.
- **Categorias:** até 3. Sugestões: Computação > Programação > Algoritmos; Computação > Programação > Introdutório/Para iniciantes; Livros didáticos > Ciência da computação.
- **Palavras-chave:** até 7, sem repetir o título nem usar "best-seller". Sugestões: "lógica de programação para iniciantes", "algoritmos e pseudocódigo", "exercícios resolvidos de programação", "olimpíada brasileira de informática OBI", "teste de mesa", "javascript para iniciantes", "ensino médio técnico informática".
- **Faixa etária:** a partir de 14 anos. **Conteúdo adulto:** não.

## 6. Passo a passo

1. Crie a conta em kdp.amazon.com com seu login da Amazon. Preencha dados do autor, **conta bancária no Brasil** e a **entrevista fiscal**.
2. Termine a revisão do texto (use a skill de revisão) e preencha `publicacao/textos/` (créditos e "Sobre o autor") e `publicacao/metadados.yaml`.
3. Faça a capa do eBook (1600 × 2560 px) e salve em `publicacao/capa/capa-ebook.jpg`.
4. Gere os arquivos: `bash publicacao/gerar.sh`.
5. Abra `publicacao/build/livro.epub` no Kindle Previewer e corrija o que quebrar.
6. No KDP: **+ Criar > eBook Kindle**. Detalhes (metadados e declaração de IA) → Conteúdo (EPUB e capa) → Preço (KDP Select ou não, territórios mundiais, preço em R$ e nas outras lojas). Publique. A revisão leva até 72 horas.
7. Para o impresso: **+ Criar > Capa comum**. Mesmos metadados, ISBN (gratuito ou CBL), trim 6 × 9, papel branco, P&B, envie `miolo-6x9.pdf` e o PDF da capa feito com o modelo do KDP. Use o **Visualizador de livros** do KDP, peça a cópia de prova e depois publique.
8. Depois de publicado: reivindique o livro no **Author Central** e ligue o eBook ao impresso (o KDP costuma juntar sozinho).

## 7. Pipeline de conversão (já está no repositório)

Pasta `publicacao/`:

| Arquivo | O que faz |
| --- | --- |
| `metadados.yaml` | Título, autor, idioma, direitos. Marcas `TROCAR` onde falta dado. |
| `textos/` | Pré-textuais e pós-textuais (créditos, sobre o autor). |
| `preparar.mjs` | Junta capítulos e apêndices em ordem (o `00-sumario.md` é o plano e fica fora), troca Mermaid por PNG e tabulação por espaços. |
| `gerar.sh` | Pandoc → `build/livro.epub`; Pandoc → HTML → Chromium → `build/miolo-6x9.pdf`. |
| `estilos/` | CSS do EPUB (`comum.css`) e do impresso (`impresso.css`, margens e numeração). |
| `checar_kdp.py` | Lista código largo, tabelas largas, pendências, termos fora do padrão. |

Requisitos: Pandoc 3, Node 22 com Playwright e Chromium, internet (o Mermaid vem de um CDN). Num computador comum: instale Pandoc, rode `npm i playwright && npx playwright install chromium` e depois `bash publicacao/gerar.sh`.

Primeira checagem (9/12/2026): 154 linhas de código com mais de 64 colunas e 80 tabelas com mais de 5 colunas (quase todas testes de mesa). Esses são os pontos que mais podem quebrar no Kindle.

## Fontes

- [KDP: preços do eBook e royalties (pt-BR)](https://kdp.amazon.com/pt_BR/help/topic/G200634560)
- [KDP: formatos de eBook aceitos](https://kdp.amazon.com/en_US/help/topic/G200634390)
- [KDP: capa do eBook](https://kdp.amazon.com/es_ES/help/topic/G200645690)
- [KDP: margens e sangria do impresso](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6)
- [KDP: tamanhos de trim](https://kdp.amazon.com/help/topic/G201857950)
- [KDP: direitos de distribuição do impresso (Brasil sem capa comum)](https://kdp.amazon.com/en_US/help/topic/G201834280)
- [KDP: royalties do impresso](https://kdp.amazon.com/help/topic/G201834330)
- [KDP: ISBN gratuito](https://kdp.amazon.com/en_US/help/topic/G201834170)
- [KDP Select](https://kdp.amazon.com/pt_BR/select)
- [KDP: retenção de impostos dos EUA](https://kdp.amazon.com/pt_BR/help/topic/G201274750)
- [KDP: IRRF no Brasil](https://kdp.amazon.com/pt_BR/help/topic/G202072320)
- [The Bookseller: regra de divulgação de IA do KDP](https://thebookseller.com/news/amazon-revises-kdp-guidelines-to-compel-disclosure-of-ai-content)
- [ISBN International: mudança da agência de ISBN no Brasil](https://www.isbn-international.org/node/333)
- [Correção de código no Kindle com Pandoc (linhas em branco)](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/74025973/kindle-displays-source-code-with-blank-lines-after-each-line)
