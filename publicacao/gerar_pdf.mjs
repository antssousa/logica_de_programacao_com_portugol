// Imprime o HTML do miolo em PDF no Chromium, respeitando o @page do CSS.
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [entrada, saida] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto('file://' + path.resolve(entrada), { waitUntil: 'load' });
await page.pdf({ path: saida, preferCSSPageSize: true, printBackground: true });
await browser.close();
