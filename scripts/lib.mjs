// Funções da rotina que leem as fontes e devolvem séries.
// Não tocam em arquivos: recebem `get`, uma função que busca um endereço e devolve o texto.
// Assim o mesmo código roda no Node (rotina mensal) e no navegador (teste).

export const NUM = /^-?\d+(\.\d+)?$/;
const IBGE = 'https://servicodados.ibge.gov.br/api/';
const BCB = 'https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/';
const pedacos = (a, n) => { const o = []; for (let i = 0; i < a.length; i += n) o.push(a.slice(i, i + n)); return o; };

// IBGE Cidades (pesquisas). inds = [[chave, id do indicador], ...]. Devolve {chave: {codigo7: {ano: valor}}}.
export async function ibgePesquisas(get, ids, inds) {
  const c6 = {}; for (const id of ids) c6[id.slice(0, 6)] = id;
  const out = {};
  for (const parte of pedacos(inds, 4)) {
    const j = JSON.parse(await get(IBGE + 'v1/pesquisas/indicadores/' + parte.map(p => p[1]).join('|') + '/resultados/' + ids.map(i => i.slice(0, 6)).join('|')));
    for (const it of j) {
      const p = parte.find(q => q[1] === it.id); if (!p) continue;
      const o = out[p[0]] = out[p[0]] || {};
      for (const x of it.res || []) {
        const id = c6[String(x.localidade).slice(0, 6)]; if (!id) continue;
        // Mesma leitura da página: a API traz alguns anos com vírgula decimal.
        const s = {}; for (const y in x.res || {}) { const f = parseFloat(String(x.res[y]).replace(',', '.')); if (isFinite(f)) s[y] = f; }
        if (Object.keys(s).length) o[id] = s;
      }
    }
  }
  return out;
}

// IBGE, tabelas do SIDRA (agregados). As mesmas consultas que a página faz ao abrir.
export const AGREGADOS = {
  boi: { t: 3939, v: 105, c: '79[2670]', de: 2004 },
  leite: { t: 74, v: 106, c: '80[2682]', de: 2010, zero: 1 },
  mel: { t: 74, v: 106, c: '80[2687]', de: 2010, zero: 1 },
  mand: { t: 1612, v: 214, c: '81[2708]', de: 2010, zero: 1 },
  peixe: { t: 3940, v: 4146, c: '654[32861,32865,32866,32867,32868,32869,32870,32871,32872,32873,32874,32875,32876,32877,32878,32879,32880,32881]', de: 2013, soma: 1 },
};
// Devolve {codigo7: {ano: valor}}. Traço do IBGE vale zero onde a página também lê assim.
export async function ibgeAgregado(get, ids, k, ate) {
  const a = AGREGADOS[k], anos = []; for (let y = a.de; y <= ate; y++) anos.push(y);
  const j = JSON.parse(await get(IBGE + 'v3/agregados/' + a.t + '/periodos/' + anos.join('|') + '/variaveis/' + a.v + '?localidades=N6[' + ids.join(',') + ']&classificacao=' + a.c));
  const R = j[0].resultados, out = {};
  if (a.soma) {
    const F = {}, n = R.length;
    for (const rs of R) for (const s of rs.series) {
      const f = F[s.localidade.id] = F[s.localidade.id] || {};
      for (const y in s.serie) { const v = s.serie[y], o = f[y] = f[y] || [0, 0, 0]; if (/^\d+(\.\d+)?$/.test(v)) { o[0] += +v; o[1]++; } else if (v === '-') o[2]++; }
    }
    for (const id in F) { const o = {}; for (const y in F[id]) { const q = F[id][y]; if (q[1]) o[y] = q[0]; else if (q[2] === n) o[y] = 0; } if (Object.keys(o).length) out[id] = o; }
  } else {
    for (const s of R[0].series) {
      const o = {}; for (const y in s.serie) { const v = s.serie[y]; if (a.zero && v === '-') o[y] = 0; else if (NUM.test(v)) o[y] = +v; }
      if (Object.keys(o).length) out[s.localidade.id] = o;
    }
  }
  return out;
}

// IPCA: média anual do número-índice mensal (tabela 1737, variável 2266). Só anos com os 12 meses.
export async function ipcaMedias(get) {
  const j = JSON.parse(await get(IBGE + 'v3/agregados/1737/periodos/-400/variaveis/2266?localidades=N1[all]'));
  const s = j[0].resultados[0].series[0].serie, m = {};
  for (const p in s) { if (!NUM.test(s[p])) continue; const y = p.slice(0, 4); (m[y] = m[y] || []).push(+s[p]); }
  const out = {}; for (const y in m) if (m[y].length === 12 && +y >= 2010) out[y] = Math.round(m[y].reduce((a, b) => a + b, 0) / 12 * 100) / 100;
  return out;
}

// Banco Central, SICOR: crédito do Pronaf (programa 0001) de um município, custeio mais investimento.
// Devolve {ano: reais correntes}, ou null se o município não aparece no custeio.
export async function pronafMunicipio(get, id) {
  const f = s => encodeURIComponent(s);
  const C = JSON.parse(await get(BCB + 'CusteioMunicipioProduto?$format=json&$filter=' + f("codIbge eq '" + id + "'"))).value;
  if (!C.length) return null;
  const cad = C[0].codCadMu, nome = C[0].Municipio + '|' + C[0].cdEstado;
  const I = JSON.parse(await get(BCB + 'InvestMunicipioProduto?$format=json&$filter=' + f("cdMunicipio eq '" + cad + "'"))).value;
  if (I.some(v => v.Municipio + '|' + v.cdEstado !== nome)) throw new Error('o município do investimento não confere com o do custeio: ' + id);
  const o = {};
  for (const v of C) if (v.cdPrograma === '0001') o[v.AnoEmissao] = (o[v.AnoEmissao] || 0) + v.VlCusteio;
  for (const v of I) if (v.cdPrograma === '0001') o[v.AnoEmissao] = (o[v.AnoEmissao] || 0) + v.VlInvest;
  return o;
}

// Linhas da cópia de segurança das creches, no formato que build_packs.py lê: só séries que subiram, com até seis anos.
export function linhasCreche(series) {
  const out = [];
  for (const id of Object.keys(series).sort()) {
    const s = Object.entries(series[id]).map(e => [+e[0], e[1]]).sort((a, b) => a[0] - b[0]), n = s.length;
    if (n < 3 || s[n - 1][0] < 2018 || !(s[n - 1][1] > s[0][1])) continue;
    const idx = [...new Set([0, Math.round((n - 2) / 3), Math.round(2 * (n - 2) / 3), n - 2, n - 1].concat(n >= 6 ? [Math.round((n - 2) / 2)] : []))].sort((a, b) => a - b);
    out.push('m' + id + ' c' + idx.map(j => String(s[j][0]).slice(2) + ':' + s[j][1]).join(','));
  }
  return out;
}

// Linhas do Pronaf, em R$ mil correntes, de 2013 até o último ano completo.
export function linhasPronaf(series, ate) {
  const out = [];
  for (const id of Object.keys(series).sort()) {
    const ps = []; for (let y = 2013; y <= ate; y++) if (series[id][y] !== undefined) ps.push(String(y).slice(2) + ':' + Math.round(series[id][y] / 1000));
    if (ps.length) out.push('m' + id + ' f' + ps.join(','));
  }
  return out;
}

// MapBiomas, API da plataforma: área queimada, superfície de água e vegetação secundária em hectares, e MP2,5 em média anual.
// Os municípios são a categoria 230 de territories. A consulta pede um parâmetro year para cada ano.
const MB = 'https://prd.plataforma.mapbiomas.org/api/v1/brazil/', MBH = { 'tenant-id': 'mapbiomas' };
export const MAPBIOMAS = {
  queim: { rota: 'statistics/area', sub: 'fogo-copia-1h7mac_annual-t5v51p', leg: 'total-burned-2yo2gt', px: 1, zero: 1, nome: 'MapBiomas Fogo, área queimada anual, hectares' },
  pm: { rota: 'statistics/subtheme', sub: 'atmosfera-copia-pv0jeu_annual-fine-particulate-matter-pm2-5-59as8a', leg: 'annual-fine-particulate-matter-pm2-5-9uj0g6', media: 1, nome: 'MapBiomas Atmosfera, MP2,5 médio anual, microgramas por metro cúbico' },
  asup: { rota: 'statistics/area', sub: 'water_water_surface', leg: 'water_water_surface_mapbiomas_water_surface', px: 1, nome: 'MapBiomas Água, superfície de água, hectares' },
  vsec: { rota: 'statistics/area', sub: 'secondary-vegetation-copy-t41ydh_consolidada-hy4k1a', leg: 'secondary-vegetation-wqxz3s', px: 3, nome: 'MapBiomas, vegetação secundária, hectares' },
};
const semAcento = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
// Acha o território pelo nome com a UF. Devolve o identificador, ou null.
export async function mapbTerritorio(get, nome, uf) {
  const alvo = semAcento(nome + ' - ' + uf);
  for (const busca of [nome + ' - ' + uf, nome]) for (let pg = 1; pg <= 6; pg++) {
    const j = JSON.parse(await get(MB + 'territories?categoryId=230&page=' + pg + '&search=' + encodeURIComponent(busca), 5, MBH));
    const m = (j.territories || []).filter(t => semAcento(t.name) === alvo);
    if (m.length === 1) return m[0].id;
    if (m.length > 1) throw new Error('mais de um território para ' + nome + ' - ' + uf);
    if (pg >= (j.numberOfPages || 1)) break;
  }
  return null;
}
// Série anual de um território. Devolve {ano: valor}. Consulta lenta vira tarefa: espera a tarefa e repete.
export async function mapbSerie(get, espera, tid, k, de, ate) {
  const a = MAPBIOMAS[k]; let anos = ''; for (let y = de; y <= ate; y++) anos += '&year=' + y;
  const url = MB + a.rota + '?territoryId=' + tid + '&subthemeKey=' + a.sub + '&legendKey=' + a.leg + (a.px ? '&pixelValue=' + a.px : '') + (a.media ? '&statMethod=mean' : '') + anos;
  for (let vez = 0; vez < 10; vez++) {
    const j = JSON.parse(await get(url, 5, MBH));
    if (Array.isArray(j.statistic)) {
      const o = {};
      for (const s of j.statistic) {
        const y = Array.isArray(s.year) ? s.year[0] : s.year; let v;
        if (a.px) { const it = (s.items || []).find(i => i.pixelValue === a.px); v = it ? it.value : undefined; }
        else v = s.items && s.items.length ? s.items[0].value : s.total;
        if (typeof v === 'number' && isFinite(v) && y >= de && y <= ate) o[y] = v;
      }
      return o;
    }
    const tarefa = j.taskID || j.taskId || j.task_id || (j.task && j.task.id);
    if (!tarefa) throw new Error('resposta sem estatística e sem tarefa: ' + JSON.stringify(j).slice(0, 120));
    for (let w = 0; w < 36; w++) { await espera(5000); const r = await get(MB + 'statistics/task/' + tarefa, 3, MBH); if (/success/i.test(r)) break; if (/fail|error/i.test(r)) throw new Error('a tarefa do MapBiomas falhou'); }
  }
  throw new Error('a tarefa do MapBiomas não terminou');
}
