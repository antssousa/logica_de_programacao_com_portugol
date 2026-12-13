// Imprime o HTML do miolo em PDF no Chromium, respeitando o @page do CSS.
// Antes de imprimir, ajusta as tabelas (estilos/ajustar-tabelas.js), que mede
// cada tabela na largura da mancha. A janela fica no tamanho padrão: janela
// estreita faz o Chromium aumentar as letras do PDF inteiro.
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const aqui = path.dirname(fileURLToPath(import.meta.url));
const [entrada, saida] = process.argv.slice(2);
// Escala da impressão. Até 13/12/2026, o Chromium encolhia o livro inteiro
// sozinho (para cerca de 72%) porque algumas tabelas passavam da margem: o
// texto de 10,5 pt saía com cerca de 7,6 pt. Agora as tabelas cabem e a escala
// é escolhida aqui. 0.9 = texto com cerca de 9,5 pt. Para testar outra:
// ESCALA=1 bash publicacao/gerar.sh
const ESCALA = Number(process.env.ESCALA || 0.9);
const browser = await chromium.launch();
const page = await browser.newPage();
await page.emulateMedia({ media: 'print' });
await page.goto('file://' + path.resolve(entrada), { waitUntil: 'load' });
await page.evaluate(l => { window.LARGURA_MANCHA = l; }, (117 / ESCALA).toFixed(2) + 'mm');
const avisos = await page.evaluate(fs.readFileSync(path.join(aqui, 'estilos/ajustar-tabelas.js'), 'utf8'));
for (const a of avisos) console.warn('AVISO:', a);
await page.pdf({ path: saida, preferCSSPageSize: true, printBackground: true, scale: ESCALA });
await browser.close();
