// Sonda temporária: testa a leitura do SINASC no TabNet e compara com a cópia salva. Grava dados/sonda.txt.
import fs from 'node:fs';
import { sinascEstado } from './sinasc.mjs';
const out = []; const diz = s => { out.push(s); console.log(s); };
const anos = []; for (let y = 2011; y <= 2025; y++) anos.push(y);
const salvo = {};
for (const l of fs.readFileSync('fontes/sinasc/all.txt', 'utf8').trim().split('\n')) {
  const p = l.split(' '); for (const s of p.slice(1)) (salvo[p[0].slice(1)] = salvo[p[0].slice(1)] || {})[s[0]] = Object.fromEntries(s.slice(1).split(',').map(q => [2000 + +q.split(':')[0], +q.split(':')[1]]));
}
// Diagnóstico de rede: o que responde a partir do GitHub
for (const u of ['https://tabnet.datasus.gov.br/cgi/deftohtm.exe?sinasc/cnv/nvmt.def', 'http://tabnet.datasus.gov.br/cgi/deftohtm.exe?sinasc/cnv/nvmt.def', 'https://datasus.saude.gov.br/', 'https://terrabrasilis.dpi.inpe.br/app/prodes/dashboard/deforestation/files/config/loinames/prodes_pantanal.json']) {
  const t0 = Date.now();
  try { const r = await fetch(u, { signal: AbortSignal.timeout(40000), headers: { 'user-agent': 'Mozilla/5.0' } }); const b = await r.arrayBuffer(); diz('rede ' + u.slice(0, 60) + ' -> ' + r.status + ' ' + b.byteLength + ' bytes em ' + (Date.now() - t0) + ' ms'); }
  catch (e) { diz('rede ' + u.slice(0, 60) + ' -> ERRO ' + String(e.message || e) + (e.cause ? ' | ' + (e.cause.code || '') + ' ' + String(e.cause.message || e.cause).slice(0, 140) : '') + ' em ' + (Date.now() - t0) + ' ms'); }
}
for (const uf of ['MT', 'MS']) {
  try {
    const r = await sinascEstado(uf, anos);
    diz(uf + ' campos ' + r.escolhas.campos + ' consultas ' + r.escolhas.cCons + ' = ' + r.escolhas.v7 + ' | idade ' + r.escolhas.cIdade + ' = ' + r.escolhas.vAd);
    diz(uf + ' municípios: total ' + Object.keys(r.total).length + ', cons7 ' + Object.keys(r.cons7).length + ', adol ' + Object.keys(r.adol).length + ' | anos ' + Object.keys(Object.values(r.total)[0]).join(','));
    let ig = 0, dif = 0, pior = '', mx = 0;
    for (const id in salvo) {
      const c = id.slice(0, 6); if (!r.total[c]) continue;
      for (const [letra, tab] of [['p', r.cons7], ['a', r.adol]]) {
        const s = salvo[id][letra]; if (!s) continue;
        for (const fim of Object.keys(s).map(Number)) {
          let n = 0, d = 0; for (let y = fim - 2; y <= fim; y++) { n += (tab[c] || {})[y] || 0; d += r.total[c][y] || 0; }
          const v = d ? Math.round(n / d * 10000) / 100 : null;
          if (v === s[fim]) ig++; else { dif++; const e = Math.abs((v ?? 0) - s[fim]); if (e > mx) { mx = e; pior = id + ' ' + letra + fim + ' salvo ' + s[fim] + ' agora ' + v; } }
        }
      }
    }
    diz(uf + ' comparação com a cópia salva: iguais ' + ig + ', diferentes ' + dif + (dif ? ', maior diferença ' + mx.toFixed(2) + ' (' + pior + ')' : ''));
  } catch (e) { diz(uf + ' ERRO ' + String(e.message || e).slice(0, 900)); }
}
fs.writeFileSync('dados/sonda.txt', out.join('\n') + '\n');
