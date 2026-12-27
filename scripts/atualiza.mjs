// Rotina mensal: lê o IBGE, o Banco Central, o MapBiomas e o SINASC, grava as séries completas dos 94 municípios em dados/
// e atualiza os arquivos de fontes/ que a montagem da página usa. Roda com Node 20, sem dependências.
// Uma fonte que falha não derruba as outras: o arquivo antigo fica como está e o erro vai para dados/log.txt.
import fs from 'node:fs';
import { ibgePesquisas, ibgeAgregado, AGREGADOS, ipcaMedias, pronafMunicipio, linhasCreche, linhasPronaf, MAPBIOMAS, mapbTerritorio, mapbSerie } from './lib.mjs';
import { sinasc, SINASC, origem, passos } from './sinasc.mjs';

const F = 'fontes', D = 'dados';
const log = [], diz = t => { log.push(t); console.log(t); };
const espera = ms => new Promise(r => setTimeout(r, ms));
async function get(url, vezes = 5, extra = {}) {
  let erro;
  for (let k = 0; k < vezes; k++) {
    const c = new AbortController(), t = setTimeout(() => c.abort(), 180000);
    try {
      const r = await fetch(url, { signal: c.signal, headers: { 'user-agent': 'pantanal-que-deu-certo (rotina de dados abertos)', ...extra } });
      const x = await r.text(); clearTimeout(t);
      if (r.ok) return x;
      erro = new Error('HTTP ' + r.status + ' em ' + url.slice(0, 110));
    } catch (e) { clearTimeout(t); erro = new Error(String(e.message || e) + ' em ' + url.slice(0, 110)); }
    await espera(4000 * (k + 1));
  }
  throw erro;
}

const mapa = fs.readFileSync(F + '/atlas/mapa.js', 'utf8');
const cidades = JSON.parse(mapa.slice(mapa.indexOf('['), mapa.lastIndexOf(']') + 1));
const ids = cidades.map(c => c.id).sort(), CID = Object.fromEntries(cidades.map(c => [c.id, c]));
const modelo = fs.readFileSync(F + '/template3.html', 'utf8');
const inds = [...modelo.matchAll(/\{k:'(\w+)',id:(\d+),/g)].map(m => [m[1], +m[2]]);
if (ids.length !== 94 || inds.length < 8) throw new Error('lista de municípios ou de indicadores fora do esperado');

const hoje = new Date(), ano = hoje.getUTCFullYear(), iso = hoje.toISOString().slice(0, 10);
const MES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
const dia = hoje.getUTCDate() + ' ' + MES[hoje.getUTCMonth()] + ' ' + ano;
const le = (p, d) => { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch (e) { return d; } };
const lido = le(F + '/lido.json', {}), estado = le(D + '/estado.json', { fontes: {} });
const num = v => String(Math.round(v * 1e6) / 1e6).replace('.', ',');
const FONTE = { pesquisas: 'IBGE Cidades, API de pesquisas', agregados: 'IBGE, SIDRA, API de agregados', pronaf: 'Banco Central do Brasil, SICOR, programa 0001 (Pronaf), custeio mais investimento, reais correntes' };
const linhas = {}; // nome do arquivo -> linhas do CSV
function guarda(arq, chave, serie, fonte) {
  const L = linhas[arq] = linhas[arq] || [];
  for (const id of Object.keys(serie).sort()) for (const y of Object.keys(serie[id]).sort())
    L.push([id, '"' + CID[id].nome + '"', CID[id].uf, chave, y, num(serie[id][y]), '"' + fonte + '"'].join(';'));
}
let certas = 0;
async function fonte(nome, f) {
  try { const n = await f(); estado.fontes[nome] = { ok: true, lido_em: iso, series: n }; certas++; diz('certo  ' + nome + ': ' + n + ' séries'); }
  catch (e) { estado.fontes[nome] = { ...(estado.fontes[nome] || {}), ok: false, erro: String(e.message || e).slice(0, 300), tentativa_em: iso }; diz('ERRO   ' + nome + ': ' + String(e.message || e).slice(0, 300)); }
}

await fonte('ibge_pesquisas', async () => {
  const R = await ibgePesquisas(get, ids, inds); let n = 0;
  for (const [k] of inds) { if (!R[k] || Object.keys(R[k]).length < 60) throw new Error('poucos municípios em ' + k); guarda('ibge_pesquisas.csv', k, R[k], FONTE.pesquisas); n += Object.keys(R[k]).length; }
  if (R.creche) { const L = linhasCreche(R.creche); if (L.length < 60) throw new Error('poucas creches: ' + L.length); fs.writeFileSync(F + '/creche/all.txt', L.join('\n') + '\n'); lido['creche/all.txt'] = dia; }
  return n;
});
await fonte('ibge_agregados', async () => {
  let n = 0;
  for (const k of Object.keys(AGREGADOS)) { const R = await ibgeAgregado(get, ids, k, ano); if (Object.keys(R).length < 40) throw new Error('poucos municípios em ' + k); guarda('ibge_agregados.csv', k, R, FONTE.agregados); n += Object.keys(R).length; await espera(1500); }
  return n;
});
let ipca = null;
await fonte('ipca', async () => {
  const m = await ipcaMedias(get), antes = le(F + '/ipca/avg.json', {});
  for (const y in antes) if (m[y] === undefined || Math.abs(m[y] - antes[y]) > 0.02) throw new Error('IPCA de ' + y + ' não confere com o arquivo: ' + m[y] + ' contra ' + antes[y]);
  ipca = { ...antes }; for (const y in m) if (ipca[y] === undefined) ipca[y] = m[y];
  fs.writeFileSync(F + '/ipca/avg.json', JSON.stringify(ipca) + '\n'); return Object.keys(ipca).length;
});
await fonte('pronaf', async () => {
  const ate = Math.min(ano - 1, Math.max(...Object.keys(ipca || le(F + '/ipca/avg.json', {})).map(Number)) + 1);
  const S = {}; let falhas = 0;
  for (const id of ids) {
    try { const o = await pronafMunicipio(get, id); if (o) { const s = {}; for (const y in o) if (+y >= 2013 && +y <= ate) s[y] = o[y]; if (Object.keys(s).length) S[id] = s; } }
    catch (e) { falhas++; diz('       pronaf ' + id + ': ' + String(e.message || e).slice(0, 160)); if (falhas > 6) throw new Error('muitas falhas no Banco Central'); }
    await espera(400);
  }
  if (falhas || Object.keys(S).length < 85) throw new Error('Pronaf incompleto: ' + Object.keys(S).length + ' municípios, ' + falhas + ' falhas');
  guarda('pronaf.csv', 'pronaf', S, FONTE.pronaf);
  fs.writeFileSync(F + '/pronaf/all.txt', linhasPronaf(S, ate).join('\n') + '\n'); lido['pronaf/all.txt'] = dia;
  return Object.keys(S).length;
});

// MapBiomas: séries completas dos 94 municípios, de 2016 ao último ano publicado.
await fonte('mapbiomas', async () => {
  const arqT = F + '/mapb/territorios.json', T = le(arqT, {});
  for (const id of ids) if (!T[id]) { const t = await mapbTerritorio(get, CID[id].nome, CID[id].uf); if (t) T[id] = t; await espera(120); }
  const faltam = ids.filter(i => !T[i]);
  if (faltam.length) throw new Error('território do MapBiomas não achado: ' + faltam.join(' '));
  fs.writeFileSync(arqT, JSON.stringify(T) + '\n');
  const de = 2016, ate = ano - 1, S = {}; let n = 0;
  for (const k of Object.keys(MAPBIOMAS)) {
    S[k] = {}; let falhas = 0;
    for (let i = 0; i < ids.length; i += 4) {
      await Promise.all(ids.slice(i, i + 4).map(async id => {
        try { const o = await mapbSerie(get, espera, T[id], k, de, ate); if (Object.keys(o).length) S[k][id] = o; }
        catch (e) { falhas++; diz('       mapbiomas ' + k + ' ' + id + ': ' + String(e.message || e).slice(0, 160)); }
      }));
      if (falhas > 4) throw new Error('muitas falhas no MapBiomas em ' + k);
      await espera(150);
    }
    const cont = {}; for (const id in S[k]) for (const y in S[k][id]) cont[y] = (cont[y] || 0) + 1;
    const cheios = Object.keys(cont).filter(y => cont[y] >= 40).map(Number);
    if (!cheios.length) throw new Error('MapBiomas sem dado em ' + k);
    const ult = Math.max(...cheios);
    for (const id of ids) {
      const o = S[k][id] = S[k][id] || {};
      for (const y of Object.keys(o)) if (+y > ult) delete o[y];
      if (MAPBIOMAS[k].zero) for (let y = de; y <= ult; y++) if (o[y] === undefined) o[y] = 0;
      if (!Object.keys(o).length) delete S[k][id];
    }
    if (falhas || Object.keys(S[k]).length < 90) throw new Error('MapBiomas incompleto em ' + k + ': ' + Object.keys(S[k]).length + ' municípios, ' + falhas + ' falhas');
    n += Object.keys(S[k]).length;
  }
  for (const k of Object.keys(MAPBIOMAS)) guarda('mapbiomas.csv', k, S[k], MAPBIOMAS[k].nome + ', API da plataforma MapBiomas Brasil');
  for (const f of ['mapb/fogo.txt', 'mapb/pm.txt', 'mapb/agua.txt', 'mapb/vsec.txt']) lido[f] = dia;
  return n;
});

// SINASC: nascidos vivos por ano nos 94 municípios, de 2011 ao último ano fechado. O ano em curso fica de fora.
await fonte('sinasc', async () => {
  let r;
  try { r = await sinasc(cidades, 2011, ano - 1); }
  catch (e) { throw new Error(String(e.message || e).slice(0, 200) + ' | ' + passos.slice(-2).join(' ; ').slice(0, 260)); }
  for (const k of Object.keys(SINASC)) guarda('sinasc.csv', k, r.S[k], 'Ministério da Saúde, SINASC, TabNet do DATASUS, ' + SINASC[k]);
  lido['sinasc/all.txt'] = dia;
  diz('       sinasc: anos de ' + r.anos[0] + ' a ' + r.anos[r.anos.length - 1] + ', lidos por ' + origem);
  return 3 * ids.length;
});

fs.mkdirSync(D, { recursive: true });
for (const arq in linhas) fs.writeFileSync(D + '/' + arq, '\ufeffcodigo_ibge;municipio;uf;indicador;ano;valor;fonte\r\n' + linhas[arq].join('\r\n') + '\r\n');
fs.writeFileSync(F + '/lido.json', JSON.stringify(lido, null, 1) + '\n');
estado.conferido_em = iso;
fs.writeFileSync(D + '/estado.json', JSON.stringify(estado, null, 1) + '\n');
fs.writeFileSync(D + '/log.txt', 'Rotina de ' + iso + '\n' + log.join('\n') + '\n');
if (!certas) { console.error('nenhuma fonte respondeu'); process.exit(1); }
