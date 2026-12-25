# Monta amb.txt: focos de calor e desmatamento dos 94 municipios, so das series em que a media caiu.
# Uso: python3 -I build_amb.py PASTA_DRIVE PASTA_ATLAS   (rodar dentro da pasta do projeto)
# Entradas:
#   PASTA_DRIVE/focos_bruto.json   contagem por municipio dos arquivos anuais focos_br_ref_AAAA do INPE, 2003-2023 e 2025
#   PASTA_DRIVE/d4_queimadas.csv   tabela do projeto D4 do autor, usada so para 2024 nos municipios de MT
#   PASTA_DRIVE/focos2024_ms.json  contagem de 2024 nos municipios de MS, consultada no WFS do INPE (camada bdqueimadas:focos, satelite de referencia)
#   prodes/all.txt                 incrementos anuais por municipio dos arquivos do painel PRODES do INPE (TerraBrasilis), atualizados em 16 out 2026
import csv,json,sys,collections
D,A=sys.argv[1],sys.argv[2]
m=open(A+'/mapa.js',encoding='utf-8').read()
cid=json.loads(m[m.index('['):m.rindex(']')+1])
raw=json.load(open(D+'/focos_bruto.json'))
d4=collections.defaultdict(dict)
for r in csv.DictReader(open(D+'/d4_queimadas.csv',encoding='utf-8')): d4[r['id_municipio']][int(r['ano'])]=int(r['n_focos'])
ms24=json.load(open(D+'/focos2024_ms.json'))
P={}
for ln in open('prodes/all.txt',encoding='utf-8').read().split('\n'):
    if not ln: continue
    i,tag,s=ln.split(' ');P[i]={2000+int(q.split(':')[0]):float(q.split(':')[1]) for q in s.split(',')}
mean=lambda d,a,b:sum(d[y] for y in range(a,b+1))/(b-a+1)
out=[];ng=nd=0;byuf=collections.Counter()
for c in sorted(cid,key=lambda c:c['id']):
    i=c['id'];parts=[]
    g={y:raw[str(y)].get(i,0) for y in list(range(2003,2024))+[2025]}   # ano sem foco no arquivo anual = zero
    g[2024]=d4[i].get(2024,0) if c['uf']=='MT' else ms24.get(i,0)
    if c['uf']=='MT': assert i in d4
    b,a=mean(g,2016,2020),mean(g,2021,2025)
    if b>=5 and a<b: parts.append('g'+','.join('%02d:%d'%(y-2000,g[y]) for y in range(2003,2026)));ng+=1;byuf['g'+c['uf']]+=1
    d=P[i];assert all(y in d for y in range(2019,2026)),i
    b,a=mean(d,2020,2022),mean(d,2023,2025)
    if b>=1 and a<b: parts.append('d'+','.join('%02d:%s'%(y-2000,('%.2f'%d[y]).rstrip('0').rstrip('.')) for y in sorted(d)));nd+=1;byuf['d'+c['uf']]+=1
    if parts: out.append(i+' '+' '.join(parts))
open('amb.txt','w').write('\n'.join(out))
print('municipios',len(cid),'| fogo caiu',ng,'| desmatamento caiu',nd,dict(byuf),'| linhas',len(out),'| bytes',len('\n'.join(out)))
