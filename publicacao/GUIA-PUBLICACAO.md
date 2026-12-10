# Guia: publicar o livro impresso sob demanda no Brasil

Pesquisado em 9 de dezembro de 2026 nas centrais de ajuda da UICLAP e do Clube de Autores (links no fim). As duas plataformas mudam regras e preços com frequência: confira na hora de publicar.

## 1. Recomendação

**Publique primeiro na UICLAP.** Depois, se quiser alcançar mais lojas, publique também no Clube de Autores com o mesmo PDF. Nenhuma das duas exige exclusividade.

Por que a UICLAP:

- É gratuita, sem exclusividade e sem tiragem mínima. O livro fica à venda **na hora** na Loja UICLAP.
- **Você escolhe quanto ganha em reais por exemplar.** O preço final é custo de produção + seu ganho + taxas e impostos, e o seu valor não sofre comissão.
- Leva o livro à **Amazon.com.br** depois de **10 exemplares vendidos**, e **não exige ISBN** para isso.
- Você compra exemplares a **preço de custo**, com desconto de até 50% por quantidade. Isso serve para vender direto aos alunos, à escola ou em eventos.
- Aceita o livro do jeito que ele é: até 1.000 páginas, qualquer tamanho entre 7 × 11 cm e A4, PDF de até 150 MB.

Quando usar também o Clube de Autores: ele distribui para Amazon, Mercado Livre, Americanas, Submarino e outros canais, e também vende eBook. Mas nos canais parceiros exige **ISBN da CBL**, o livro só entra **60 dias** depois de publicado, as vendas aparecem em até 90 dias e você recebe **20% do preço de capa** nesses canais.

Outras opções: a Amazon KDP imprime, mas **não vende o livro impresso na Amazon.com.br**. Não encontrei informação atual de que a Agbook ainda funcione. Não pesquisei a fundo editoras que cobram pela publicação, como a PerSe.

## 2. Comparação

| | UICLAP | Clube de Autores |
| --- | --- | --- |
| Custo para publicar | Grátis | Grátis |
| Exclusividade | Não | Não |
| Seu ganho na loja própria | Valor em R$ que você escolhe | Valor em R$ que você escolhe |
| Amazon.com.br | Após 10 vendas, sem ISBN, 3 a 10 dias úteis | Com ISBN da CBL, após 60 dias; você recebe 20% do preço de capa |
| Outros canais | Hotmart (em conta separada) | Mercado Livre, Americanas, Submarino, lojas no exterior |
| eBook | Não | Sim (EPUB ou PDF) |
| Páginas | 4 a 1.000 (múltiplo de 4) | 20 a 700 |
| Tamanho | Livre, de 7 × 11 cm até A4; mais usados 14 × 21 e 16 × 23 | A5, 16 × 23, bolso, quadrado, A4 |
| Miolo | PDF até 150 MB, fontes embutidas | PDF até 50 MB, de preferência PDF/X-1a ou X-4 |
| Margens | Interna 2,0–2,5 cm; externas 1,5–2,0 cm | No mínimo 2 cm |
| Papel P&B | Offset branco 75 g ou Avena creme 80 g | Opções no site |
| Capa | JPG aberto (contracapa + lombada + frente), 300–600 dpi, sangria de 5 mm | Arquivo único ou por partes; margem de segurança de 2 cm |
| ISBN | Opcional; se informar, a UICLAP gera o código de barras | Opcional no site; obrigatório nos parceiros |
| Recebimento | Saldo liberado 35 dias após a venda; saque a partir de R$ 50, por Pix ou TED | Pelo site; IR retido só acima de R$ 5.000 no mês |
| Prova | 1 exemplar teste a preço de custo | Oferece prova ou "boneco" |

O custo de impressão de um livro de 444 páginas só aparece na calculadora do portal da UICLAP (precisa de cadastro gratuito) e no simulador do Clube. Simule antes de decidir o seu ganho por exemplar.

## 3. Como o livro ficou para a gráfica

O pipeline do repositório já gera o miolo no formato que serve às duas plataformas:

- **16 × 23 cm**, formato comum em livros técnicos, com **444 páginas** (múltiplo de 4).
- Margens de **2,3 cm na lombada e 2,0 cm** nos outros lados, dentro da faixa da UICLAP e do mínimo do Clube.
- **Tons de cinza**, para impressão P&B. Recomendo papel **offset branco**, que deixa código e tabelas mais nítidos que o creme.
- Fontes embutidas. Folha de rosto, créditos no verso e sumário com números de página.
- **Cada capítulo começa em página ímpar**, do lado direito do livro aberto. O script põe uma página em branco quando precisa.
- Os 14 fluxogramas viram imagem.

## 4. ISBN e ficha catalográfica

Nenhuma das duas plataformas exige ISBN para vender na própria loja, e a UICLAP não exige nem para a Amazon. Mesmo assim, recomendo comprar na **CBL** (cblservicos.org.br), com cadastro de "editor autor" (pessoa física):

- O ISBN é obrigatório para os canais parceiros do Clube de Autores.
- Ele e a **ficha catalográfica** dão cara de livro "de verdade", o que conta se escolas, bibliotecas ou a sua instituição forem comprar ou citar o livro.
- Cada formato precisa de um ISBN próprio: impresso e eBook são números diferentes.

Na UICLAP, se você digitar o ISBN no portal, ela gera o código de barras na contracapa. Nesse caso, reserve na arte uma área livre de **7 × 5 cm** no canto inferior direito da contracapa. Sem ISBN, a área é de 7 × 2 cm.

## 5. Capa

A capa é a única parte que o pipeline não faz. Na UICLAP:

1. Comece a publicação no portal e envie o miolo. O portal mostra as **medidas da capa aberta**, com a largura da lombada calculada pelo número de páginas e pelo papel.
2. Monte a capa aberta: sangria de 0,5 cm + contracapa + lombada + frente + sangria de 0,5 cm, com orelhas opcionais de 5 a 10 cm. A largura total pode ter no máximo 63 cm.
3. Salve em **JPG de 300 a 600 dpi**. Deixe livre a área do código de barras.
4. Título, subtítulo e nome do autor devem ser idênticos na capa, na folha de rosto e nos metadados. Título: **Lógica de Programação com Portugol**; subtítulo: **do algoritmo à página web** (já estão em `metadados.yaml` e em `textos/00-direitos-autorais.md`).

Canva ou um designer resolvem bem. O Clube de Autores tem um editor de capa próprio, com gabarito.

## 6. Passo a passo na UICLAP

1. Preencha `publicacao/textos/` (créditos, ISBN, ficha, "Sobre o autor") e `publicacao/metadados.yaml`. Rode `python3 publicacao/checar_livro.py` até não sobrar marca `TROCAR`.
2. Termine a revisão (skill de revisão).
3. Gere o miolo com `bash publicacao/gerar.sh` e confira `publicacao/build/miolo-16x23-pb.pdf` página por página.
4. Crie a conta em portal.uiclap.com. Cadastre CPF, documento, comprovante de residência e dados bancários ou Pix.
5. Use a **Calculadora** do portal para ver o custo de 16 × 23 cm, 444 páginas e papel branco, e decida o seu ganho por exemplar.
6. **Novo Título**. Preencha título ("Lógica de Programação com Portugol"), subtítulo ("do algoritmo à página web"), sinopse, autor, categorias (Informática / Programação; Didáticos), idioma, faixa etária (a partir de 14 anos), palavras-chave e ISBN (opcional).
7. Envie o miolo (`miolo-16x23-pb.pdf`) e a capa (JPG). Escolha brochura, papel offset branco e laminação fosca.
8. Revise a prévia e publique. Compre o **exemplar teste** a preço de custo e confira o livro impresso antes de divulgar.
9. Divulgue o link da Loja UICLAP. Ao chegar a 10 vendas, clique em **Publicar na Amazon** em Títulos > Finalizados. Faça todas as correções **antes**: cada alteração depois exige reenviar o livro para a Amazon.

Para o Clube de Autores, o roteiro é parecido. Escolha 16 × 23, envie o mesmo PDF e autorize os parceiros na etapa 6 do cadastro deles.

## 7. Impostos

Os dois pagam direitos autorais a pessoa física e retêm IR na fonte quando o valor do mês passa do limite da tabela. Abaixo disso, não há retenção, mas o valor entra na sua declaração anual. Confirme com um contador como declarar.

## 8. Pipeline (pasta `publicacao/`)

| Arquivo | O que faz |
| --- | --- |
| `gerar.sh` | Gera `build/miolo-16x23-pb.pdf` (gráfica), `build/miolo-16x23.pdf` (conferência) e `build/livro.epub` (opcional). |
| `preparar.mjs` | Junta capítulos e apêndices, transforma Mermaid em PNG e tabulação em espaços. |
| `abrir_na_direita.py` | Põe os capítulos em página ímpar e numera o sumário. |
| `estilos/impresso.css` | Tamanho 16 × 23 cm, margens, numeração e fontes. Para 14 × 21 ou outro tamanho, mude o `@page size`. |
| `textos/` | Créditos e "Sobre o autor", com marcas `TROCAR`. |
| `checar_livro.py` | Lista código largo, tabelas largas, pendências e termos fora do padrão. |

Requisitos: Pandoc 3, Node 22 com Playwright e Chromium, Ghostscript, poppler-utils (`pdfinfo`, `pdftotext`) e internet (o Mermaid vem de um CDN).

## Fontes

- [UICLAP: o que é e como funciona](https://suporte.uiclap.com/support/solutions/articles/67000432667-o-que-%C3%A9-e-como-funciona-a-uiclap-)
- [UICLAP: arquivos aceitos, tamanhos, papéis, capa e código de barras](https://suporte.uiclap.com/support/solutions/articles/67000453406-quais-os-tipos-de-arquivos-aceitos-qual-o-tamanho-m%C3%A1ximo-permitido-)
- [UICLAP: margens e sangria](https://suporte.uiclap.com/support/solutions/articles/67000747527-margens-sangrias-e-o-caminho-para-uma-impress%C3%A3o-perfeita)
- [UICLAP: como ela lucra e como o preço é formado](https://suporte.uiclap.com/support/solutions/articles/67000449593-como-a-uiclap-lucra-e-qual-a-porcentagem-)
- [UICLAP: recebimento e saque](https://suporte.uiclap.com/pt-BR/support/solutions/articles/67000467637)
- [UICLAP: custo de produção e papéis](https://suporte.uiclap.com/pt-BR/support/solutions/articles/67000467638)
- [UICLAP: calculadora](https://suporte.uiclap.com/support/solutions/articles/67000673813-como-funciona-a-calculadora-)
- [UICLAP: venda na Amazon](https://suporte.uiclap.com/support/solutions/articles/67000672822-quando-posso-vender-meu-livro-na-amazon-)
- [UICLAP: ISBN e ficha catalográfica](https://suporte.uiclap.com/support/solutions/articles/67000463869-a-uiclap-exige-ou-emite-o-isbn-)
- [Clube de Autores: como publicar (requisitos do PDF)](https://cloudchat3.cloudhumans.com/hc/clube-de-autores/articles/1767709833-como-publicar-no-clube-de-autores)
- [Clube de Autores: distribuição global (ISBN, 60 dias, 20%)](https://cloudchat3.cloudhumans.com/hc/clube-de-autores/articles/1765976927-como-funciona-a-distribuicao-global)
- [Clube de Autores: sem exclusividade](https://cloudchat3.cloudhumans.com/hc/clube-de-autores/articles/1767377671-posso-publicar-no-clube-de-autores-e-em-outros-locais)
- [Clube de Autores: IR sobre direitos autorais](https://cloudchat3.cloudhumans.com/hc/clube-de-autores/articles/1767376179-o-calculo-e-a-eventual-retencao-sao-feitos-somente-nos-meses-em-que-o-saldo-a-pagar-ultrapasse-o-valor-minimo-da-receita-federal-hoje-em-r-2-112-00-tendo-saldo-a-receber-abaixo-desse-valor-nao-ha-recolhimento-de-irpf)
- [KDP: Amazon.com.br não distribui capa comum](https://kdp.amazon.com/en_US/help/topic/G201834280)
