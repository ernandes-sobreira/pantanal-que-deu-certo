// Sonda temporária: lê o SINASC com o leitor da rotina e grava dados/sinasc.csv no formato da rotina.
import fs from 'node:fs';
import { sinasc, SINASC, origem, passos, notas } from './sinasc.mjs';
const mapa = fs.readFileSync('fontes/atlas/mapa.js', 'utf8');
const cidades = JSON.parse(mapa.slice(mapa.indexOf('['), mapa.lastIndexOf(']') + 1)).sort((a, b) => a.id.localeCompare(b.id));
const out = [];
try {
  const { S, anos } = await sinasc(cidades, 2011);
  const L = [];
  for (const k of Object.keys(SINASC)) for (const c of cidades) for (const y of anos)
    L.push([c.id, '"' + c.nome + '"', c.uf, k, y, String(S[k][c.id][y]), '"Ministério da Saúde, SINASC, TabNet do DATASUS, ' + SINASC[k] + '"'].join(';'));
  fs.writeFileSync('dados/sinasc.csv', '\ufeffcodigo_ibge;municipio;uf;indicador;ano;valor;fonte\r\n' + L.join('\r\n') + '\r\n');
  out.push('certo: ' + L.length + ' linhas, anos ' + anos[0] + ' a ' + anos[anos.length - 1] + ', origem ' + origem);
} catch (e) { out.push('ERRO ' + String(e.message || e).slice(0, 400)); }
for (const uf in notas) for (const n of notas[uf]) out.push(uf + ' nota: ' + n.slice(0, 460));
out.push(passos.slice(-12).join(' ; '));
fs.writeFileSync('dados/sonda.txt', out.join('\n') + '\n');
console.log(out.join('\n'));
