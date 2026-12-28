"""Gera logo/*.svg, tokens.json e tokens.css. Uso: python3 marca.py (usa ../../2026-12-25-marca-e-site/fonte/gerar.py)"""
import json, os, runpy
A=os.path.dirname(os.path.abspath(__file__));M=os.path.dirname(A)
v=runpy.run_path(os.path.join(M,'..','2026-12-25-marca-e-site','fonte','gerar.py'))
S,curva,ARC=v['S0'],v['curva'],v['ARC'];Y,U,W,K='#ffd91a','#2a0f3d','#ffffff','#000000'
nome=f'<path fill="currentColor" d="{v["c"]}{v["d"]}"/>';lw=round(v['w2'])
P=S.split('<path class')[0]
e1,x1=curva(ARC,{'wght':850,'wdth':125},'DSL',45,0,0);e2,x2=curva(ARC,{'wght':600,'wdth':110},'Marketing Digital',14.5,0,0)
def sv(n,vb,corpo,cor,rot='DSL Marketing Digital'):
    w,h=vb.split()[2:];corpo=corpo.replace('class="raio" ','').replace('currentColor',cor)
    open(os.path.join(M,'logo',n+'.svg'),'w',encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-label="{rot}">{corpo}</svg>\n')
C=150;emp=(f'<g transform="translate({C/2-52:.1f} 0) scale(1.3)">{S}</g><path fill="currentColor" transform="translate({(C-x1)/2:.1f} 126)" d="{e1}"/><path fill="currentColor" transform="translate({(C-x2)/2:.1f} 145)" d="{e2}"/>')
for n,c in [('cor',U),('negativo',Y),('mono-preto',K),('mono-branco',W)]:
    sv('horizontal-'+n,f'0 0 {lw} 64',S+nome,c);sv('empilhado-'+n,f'0 0 {C} 152',emp,c);sv('simbolo-'+n,'0 0 80 64',S,c)
sv('simbolo-simples','4 4 52 56',P,U)
app=lambda r:f'<rect width="128" height="128" rx="{r}" fill="{Y}"/><g transform="translate(16 25.6) scale(1.2)">{S}</g>'
sv('icone-app','0 0 128 128',app(28),U);sv('icone-app-quadrado','0 0 128 128',app(0),U)
sv('favicon','0 0 32 32',f'<rect width="32" height="32" rx="7" fill="{Y}"/><g transform="translate(2.6 2.4) scale(.425)">{P}</g>',U)
T={'cor':{'amarelo':(Y,'marca, fundos de destaque'),'uva':(U,'texto, botões, fundo escuro'),'apoio':('#64517a','texto menor'),'fundo':(W,'fundo'),'fundo-suave':('#f3eef7','faixas e cartões'),'linha':('#ddd2e6','divisória decorativa'),'borda':('#8a779c','borda de campo'),'sucesso':('#13704a','deu certo'),'sucesso-fundo':('#dcf3e8','fundo de sucesso'),'alerta':('#855200','cuidado, sempre com palavra'),'alerta-fundo':('#fff1d6','fundo de alerta'),'erro':('#b3261e','falhou'),'erro-fundo':('#fde4e1','fundo de erro')},
 'fonte':{'titulo':('Archivo, Arial, sans-serif','peso 850, largura 118%'),'texto':('Archivo, Arial, sans-serif','peso 400 e 600, largura 100%')},
 'tamanho':{'pequeno':('0.875rem',''),'texto':('1.0625rem',''),'destaque':('1.25rem',''),'titulo-3':('clamp(1.7rem,3.2vw,2.5rem)',''),'titulo-2':('clamp(1.8rem,4vw,2.875rem)',''),'titulo-1':('clamp(2.2rem,4.9vw,4rem)','')},
 'espaco':{str(i+1):(x,'') for i,x in enumerate(['4px','8px','12px','16px','24px','36px','56px','104px'])},'raio':{'padrao':('18px','botões e campos grandes'),'campo':('11px','campos'),'cartao':('27px','cartões'),'total':('999px','abas')},'toque':{'minimo':('44px','altura mínima de botão e link')}}
json.dump({g:{k:{'valor':a,**({'uso':b} if b else {})} for k,(a,b) in d.items()} for g,d in T.items()},open(os.path.join(M,'tokens.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
open(os.path.join(M,'tokens.css'),'w',encoding='utf-8').write('/* DSL Marketing Digital. Gerado por fonte/marca.py. Mudança só com aprovação. */\n:root{\n'+''.join(f'  --{g}-{k}:{a};'+(f' /* {b} */' if b else '')+'\n' for g,d in T.items() for k,(a,b) in d.items())+'}\n')
lum=lambda h:sum(p*(c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for p,c in zip((.2126,.7152,.0722),[int(h[i:i+2],16)/255 for i in(1,3,5)]))
ct=lambda a,b:(max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05)
c={k:x[0] for k,x in T['cor'].items()}
for a,b in [('uva','amarelo'),('uva','fundo'),('uva','fundo-suave'),('apoio','fundo'),('apoio','fundo-suave'),('apoio','amarelo'),('amarelo','fundo'),('borda','fundo'),('sucesso','sucesso-fundo'),('alerta','alerta-fundo'),('erro','erro-fundo'),('erro','amarelo')]:print(a,b,round(ct(c[a],c[b]),1))
