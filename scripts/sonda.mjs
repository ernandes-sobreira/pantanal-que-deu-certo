// Sonda temporária: testa a leitura do SINASC no TabNet e compara com a cópia salva. Grava dados/sonda.txt.
import fs from 'node:fs';
import { sinascEstado, origem, passos, tabela } from './sinasc.mjs';
const out = []; const diz = s => { out.push(s); console.log(s); };
const anos = []; for (let y = 2010; y <= 2025; y++) anos.push(y);
const salvo = {};
for (const l of fs.readFileSync('fontes/sinasc/all.txt', 'utf8').trim().split('\n')) {
  const p = l.split(' '); for (const s of p.slice(1)) (salvo[p[0].slice(1)] = salvo[p[0].slice(1)] || {})[s[0]] = Object.fromEntries(s.slice(1).split(',').map(q => [2000 + +q.split(':')[0], +q.split(':')[1]]));
}
for (const uf of ['MT', 'MS']) {
  try {
    const r = await sinascEstado(uf, anos);
    diz(uf + ' origem ' + origem);
    diz(uf + ' campos ' + r.escolhas.campos + ' consultas ' + r.escolhas.cCons + ' = ' + r.escolhas.v7 + ' | idade ' + r.escolhas.cIdade + ' = ' + r.escolhas.vAd);
    diz(uf + ' municípios: total ' + Object.keys(r.total).length + ', cons7 ' + Object.keys(r.cons7).length + ', adol ' + Object.keys(r.adol).length + ' | anos ' + Object.keys(Object.values(r.total)[0]).join(','));
    diz('   opções de consultas: ' + r.F[r.escolhas.cCons].opcoes.map(o => o[0] + '~' + o[1]).join(' ; ').slice(0, 400));
    diz('   opções de idade: ' + r.F[r.escolhas.cIdade].opcoes.slice(0, 9).map(o => o[0] + '~' + o[1]).join(' ; ').slice(0, 400));
    diz('   campos S: ' + Object.keys(r.F).filter(n => /^S/.test(n)).join(' ').slice(0, 700));
    { const c = uf === 'MT' ? '510250' : '500320'; const f = t => [2011, 2012, 2013, 2023, 2024, 2025].map(y => y + ':' + (t[c] || {})[y]).join(' ');
      diz('   ' + c + ' total ' + f(r.total) + ' | cons7 ' + f(r.cons7) + ' | adol ' + f(r.adol) + ' | salvo ' + JSON.stringify(salvo[Object.keys(salvo).find(i => i.startsWith(c))] || {})); }
    diz('   bruto: ' + tabela.bruto);
    for (const [nome, desl] of [['triênio termina no ano do rótulo', 0], ['triênio termina um ano antes do rótulo', 1]]) {
      let ig = 0, dif = 0, pior = '', mx = 0;
      for (const id in salvo) {
        const c = id.slice(0, 6); if (!r.total[c]) continue;
        for (const [letra, tab] of [['p', r.cons7], ['a', r.adol]]) {
          const s = salvo[id][letra]; if (!s) continue;
          for (const rot of Object.keys(s).map(Number)) {
            const fim = rot - desl; let n = 0, d = 0; for (let y = fim - 2; y <= fim; y++) { n += (tab[c] || {})[y] || 0; d += r.total[c][y] || 0; }
            const v = d ? Math.round(n / d * 10000) / 100 : null;
            if (v === s[rot]) ig++; else { dif++; const e = Math.abs((v ?? 0) - s[rot]); if (e > mx) { mx = e; pior = id + ' ' + letra + rot + ' salvo ' + s[rot] + ' agora ' + v; } }
          }
        }
      }
      diz(uf + ' ' + nome + ': iguais ' + ig + ', diferentes ' + dif + (dif ? ', maior diferença ' + mx.toFixed(2) + ' (' + pior + ')' : ''));
    }
  } catch (e) { diz(uf + ' ERRO ' + String(e.message || e).slice(0, 900)); }
  { const P = passos.splice(0); diz('   tentativas ' + P.length + ', certas ' + P.filter(p => / certo /.test(p)).length + ' | ' + P.filter(p => / certo /.test(p)).map(p => p.slice(0, 60)).join(' ; ')); }
}
fs.writeFileSync('dados/sonda.txt', out.join('\n') + '\n');
