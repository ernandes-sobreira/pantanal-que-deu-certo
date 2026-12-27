// SINASC pelo TabNet do DATASUS: nascidos vivos por município de residência da mãe e ano do nascimento.
// Três tabelas por estado: total, mães com sete consultas de pré-natal ou mais, e mães de 10 a 19 anos.
// O formulário é lido da própria página, para os nomes dos campos não ficarem fixos aqui.
const UA = { 'user-agent': 'Mozilla/5.0 (compatible; pantanal-que-deu-certo; rotina de dados abertos)' };
const DEF = { MT: 'sinasc/cnv/nvmt.def', MS: 'sinasc/cnv/nvms.def' };
// O TabNet recusa boa parte das conexões que partem do GitHub. A rotina insiste, alternando https e http.
// Os dados são públicos, e a leitura é conferida contra a cópia anterior e pelos testes.
const BASES = ['https://tabnet.datasus.gov.br/cgi/', 'http://tabnet.datasus.gov.br/cgi/'];
export let origem = null;
// Notas da página do TabNet que falam de dado preliminar ou de revisão. A rotina grava no registro.
export const notas = {};
const achaNotas = html => { const x = limpa(html.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;/gi, c => ({ '&aacute;': 'á', '&atilde;': 'ã', '&ccedil;': 'ç', '&eacute;': 'é', '&ecirc;': 'ê', '&iacute;': 'í', '&oacute;': 'ó', '&otilde;': 'õ', '&uacute;': 'ú', '&nbsp;': ' ' })[c.toLowerCase()] || c)); const o = []; for (const m of x.matchAll(/[^.]{0,220}(prelimin|sujeit|revis|atualizad)[^.]{0,220}\./gi)) o.push(m[0].trim()); return [...new Set(o)].slice(0, 8); };
const latin1 = buf => new TextDecoder('latin1').decode(buf);
const enc = s => [...String(s)].map(c => /[A-Za-z0-9_.\-*]/.test(c) ? c : c === ' ' ? '+' : '%' + (c.charCodeAt(0) < 256 ? c.charCodeAt(0) : 63).toString(16).toUpperCase().padStart(2, '0')).join('');
const limpa = s => s.replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
export const passos = [];
async function pede(caminho, opt = {}, vezes = 8) {
  let erro;
  for (let i = 0; i < vezes; i++) {
    for (const base of (origem === BASES[1] ? [BASES[1], BASES[0]] : BASES)) {
      const rot = (opt.method || 'GET') + ' ' + base.split(':')[0] + ' ' + caminho.split('?')[0], t0 = Date.now();
      try {
        const h = { ...UA, ...(opt.headers || {}) }; if (opt.method === 'POST') h.referer = base + 'deftohtm.exe?' + caminho.split('?')[1];
        const r = await fetch(base + caminho, { ...opt, headers: h, redirect: 'manual', signal: AbortSignal.timeout(180000) });
        if (r.status >= 300 && r.status < 400) throw new Error('redireciona para ' + String(r.headers.get('location')).slice(0, 80));
        if (!r.ok) throw new Error('HTTP ' + r.status);
        const t = latin1(await r.arrayBuffer()); origem = base; passos.push(rot + ' certo ' + t.length + ' em ' + (Date.now() - t0) + ' ms'); return t;
      } catch (e) { erro = new Error(String(e.message || e) + (e.cause ? ' | causa: ' + (e.cause.code || '') + ' ' + String(e.cause.message || e.cause).slice(0, 120) : '')); passos.push(rot + ' falhou em ' + (Date.now() - t0) + ' ms: ' + erro.message.slice(0, 150)); }
    }
    await new Promise(r => setTimeout(r, 1500));
  }
  throw erro;
}
// Lê os campos do formulário: {nome: {multiplo, opcoes: [[valor, texto]]}}
export function formulario(html) {
  const S = {};
  for (const m of html.matchAll(/<select([^>]*)>([\s\S]*?)<\/select>/gi)) {
    const nome = (/name\s*=\s*"?([^"\s>]+)/i.exec(m[1]) || [])[1]; if (!nome) continue;
    const ops = [];
    for (const o of m[2].matchAll(/<option([^>]*)>([^<]*)/gi)) {
      const v = /value\s*=\s*"([^"]*)"/i.exec(o[1]) || /value\s*=\s*([^\s>]+)/i.exec(o[1]);
      ops.push([v ? v[1] : limpa(o[2]), limpa(o[2])]);
    }
    S[nome] = { multiplo: /multiple/i.test(m[1]), opcoes: ops };
  }
  return S;
}
const acha = (F, campo, re) => { const o = (F[campo] || { opcoes: [] }).opcoes.find(x => re.test(x[1]) || re.test(x[0])); if (!o) throw new Error('opção não achada em ' + campo + ': ' + re); return o[0]; };
// Monta o corpo do pedido. filtros: {campo: [valores]}
export function corpo(F, anos, filtros = {}) {
  const p = [];
  p.push('Linha=' + enc(acha(F, 'Linha', /^Munic[ií]pio$/i)));
  p.push('Coluna=' + enc(acha(F, 'Coluna', /^Ano do nascimento$/i)));
  p.push('Incremento=' + enc(acha(F, 'Incremento', /resid/i)));
  const arq = F.Arquivos.opcoes.filter(o => anos.some(a => new RegExp('(^|\\D)' + String(a).slice(2) + '\\.dbf$', 'i').test(o[0]) || o[1].trim() === String(a)));
  if (arq.length !== anos.length) throw new Error('achei ' + arq.length + ' arquivos para ' + anos.length + ' anos');
  for (const o of arq) p.push('Arquivos=' + enc(o[0]));
  for (const nome of Object.keys(F)) {
    if (!/^S/.test(nome)) continue;
    for (const v of (filtros[nome] || ['TODAS_AS_CATEGORIAS__'])) p.push(enc(nome) + '=' + enc(v));
  }
  p.push('formato=prn', 'mostre=Mostra');
  return p.join('&');
}
// Lê a tabela do formato prn: devolve {codigo de 6 dígitos: {ano: valor}}
export function tabela(html) {
  const pre = /<pre[^>]*>([\s\S]*?)<\/pre>/i.exec(html);
  if (!pre) throw new Error('resposta sem tabela: ' + limpa(html.replace(/<[^>]+>/g, ' ')).slice(0, 200));
  // As entidades do HTML, como &iacute;, trazem ponto e vírgula, que é o separador da tabela. Saem antes da leitura.
  const L = pre[1].replace(/&#?[a-z0-9]+;/gi, '_').split(/\r?\n/).map(l => l.trim()).filter(Boolean);
  const cab = L.findIndex(l => /^"?Munic/i.test(l)); if (cab < 0) throw new Error('tabela sem cabeçalho: ' + L.slice(0, 3).join(' | ').slice(0, 200));
  const col = L[cab].split(';').map(c => c.replace(/"/g, '').trim()); const T = {};
  for (const l of L.slice(cab + 1)) {
    const c = l.split(';'); const m = /^"?(\d{6})\s/.exec(c[0]); if (!m) continue;
    const o = T[m[1]] = {};
    col.forEach((y, j) => { if (j && /^\d{4}$/.test(y)) { const v = (c[j] || '').replace(/"/g, '').trim(); o[y] = v === '-' || v === '' ? 0 : parseFloat(v.replace(',', '.')); } });
  }
  return T;
}
// Lê as três tabelas de um estado, de um ano inicial até o último ano que o formulário oferece.
// Devolve {total, cons7, adol, anos, escolhas}
export async function sinascEstado(uf, de) {
  const html = await pede('deftohtm.exe?' + DEF[uf]);
  const F = formulario(html); notas[uf] = achaNotas(html);
  const cCons = Object.keys(F).find(n => /^S.*Cons/i.test(n)), cIdade = Object.keys(F).find(n => /^SIdade_da_m/i.test(n));
  if (!cCons || !cIdade || !F.Arquivos) throw new Error('campos de consultas, de idade da mãe ou de anos não achados: ' + Object.keys(F).join(' ').slice(0, 300));
  const v7 = F[cCons].opcoes.filter(o => /7\s*(ou|e)\s*mais|sete/i.test(o[1])).map(o => o[0]);
  const vAd = F[cIdade].opcoes.filter(o => /^(10 a 14|15 a 19)/i.test(o[1])).map(o => o[0]);
  if (v7.length !== 1 || vAd.length !== 2) throw new Error('opções inesperadas: consultas ' + JSON.stringify(F[cCons].opcoes) + ' idade ' + JSON.stringify(F[cIdade].opcoes.slice(0, 8)));
  const tem = F.Arquivos.opcoes.map(o => +o[1].trim()).filter(y => y >= de && y < 2100).sort((a, b) => a - b);
  const anos = []; for (let y = de; tem.includes(y); y++) anos.push(y);
  if (anos.length < 15) throw new Error('o formulário oferece poucos anos a partir de ' + de + ': ' + tem.join(' '));
  const h = { 'content-type': 'application/x-www-form-urlencoded' };
  const manda = async filtros => { const x = await pede('tabcgi.exe?' + DEF[uf], { method: 'POST', headers: h, body: corpo(F, anos, filtros) }); for (const n of achaNotas(x)) if (!notas[uf].includes(n)) notas[uf].push(n); return tabela(x); };
  const total = await manda({});
  const cons7 = await manda({ [cCons]: v7 });
  const adol = await manda({ [cIdade]: vAd });
  return { total, cons7, adol, anos, escolhas: { cCons, v7, cIdade, vAd, campos: Object.keys(F).length } };
}
// Lê os dois estados e devolve as contagens anuais dos municípios pedidos.
// S = {nasc, nasc_pn7, nasc_adol}, cada uma {código de 7 dígitos: {ano: nascidos vivos}}. Ano sem nascimento na tabela vale zero.
export const SINASC = {
  nasc: 'nascidos vivos por município de residência da mãe',
  nasc_pn7: 'nascidos vivos de mães com sete consultas de pré-natal ou mais',
  nasc_adol: 'nascidos vivos de mães de 10 a 19 anos',
};
export async function sinasc(cidades, de = 2011) {
  const S = { nasc: {}, nasc_pn7: {}, nasc_adol: {} }; let anos = null;
  for (const uf of ['MT', 'MS']) {
    const r = await sinascEstado(uf, de);
    if (anos && anos.join() !== r.anos.join()) throw new Error('os dois estados não têm os mesmos anos: ' + anos.join(' ') + ' e ' + r.anos.join(' '));
    anos = r.anos;
    for (const c of cidades.filter(c => c.uf === uf)) {
      const k = c.id.slice(0, 6), t = r.total[k];
      if (!t) throw new Error('município sem linha na tabela de nascidos vivos: ' + c.id);
      for (const [nome, tab] of [['nasc', r.total], ['nasc_pn7', r.cons7], ['nasc_adol', r.adol]]) {
        const o = S[nome][c.id] = {};
        for (const y of anos) o[y] = (tab[k] || {})[y] ?? 0;
      }
      for (const y of anos) if (S.nasc_pn7[c.id][y] > t[y] || S.nasc_adol[c.id][y] > t[y]) throw new Error('parte maior que o total em ' + c.id + ' ' + y);
    }
  }
  return { S, anos };
}
