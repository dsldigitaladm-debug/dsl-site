"""Gera ../marca-e-site-dsl.html a partir de pagina.html, fontes e curvas. Uso: python3 -I gerar.py"""
import base64, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
A = os.path.dirname(os.path.abspath(__file__))
F = lambda n: os.path.join(A, 'fontes', n)
OUT, INS, ARC = F('outfit-latin-wght-normal.woff2'), F('instrument-sans-latin-wght-normal.woff2'), F('archivo-latin-wdth-normal.woff2')

def curva(fonte, eixos, txt, tam, x, y, esp=0):
    f = inst(TTFont(fonte), eixos); gs = f.getGlyphSet(); cm = f.getBestCmap(); k = tam / f['head'].unitsPerEm; d = ''
    for c in txt:
        p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); g = cm[ord(c)]
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y))); d += p.getCommands(); x += gs[g].width * k + esp
    return d, x

L = ('<g fill="none" stroke="currentColor" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">'
     '<path d="M25 45C25 38 17 35 17 25.500A15 15 0 0 1 47 25.500C47 35 39 38 39 45Z"/><path d="M26.500 25h11L34.500 31v13M26.500 25L29.500 31v13" stroke-width="3"/>'
     '<path d="M26 52h12M29.500 58.500h5"/><path class="raio" d="M10 25.500H4M54 25.500h6M14 8.500l-4-4M50 8.500l4-4M14 42l-4 4M50 42l4 4"/></g>')
LP = ('<path fill="currentColor" d="M22 46C22 38 12 36 12 23A20 20 0 0 1 52 23C52 36 42 38 42 46Z"/>'
      '<path d="M23 53h18M28 61h8" stroke="currentColor" stroke-width="5.500" stroke-linecap="round"/>')
S = ('<g fill="none" stroke="currentColor" stroke-width="9"><path d="M27 14h5a18 18 0 0 1 0 36h-5z"/>'
     '<path d="M15.500 15v34" stroke-width="5"/><path d="M7 21v22" stroke-width="5"/></g>'
     '<path class="raio" d="M60 32h13M55 16l10-7.500M55 48l10 7.500" fill="none" stroke="currentColor" stroke-width="6"/>')
# cruz discreta (pedido do DSL, 25/12): filamento na lampada, janela no farol. L0/S0 = sem cruz; LE/SE = evidente
L0, S0 = L, S
FIL = '<path d="M26.500 25h11L34.500 31v13M26.500 25L29.500 31v13" stroke-width="3"/>'
if FIL not in L0: FIL = L0[L0.index('<path d="M26.500 25h11'):L0.index('<path d="M26 52')]
L = L0.replace(FIL, '<path d="M32 19v25M26 27c1-3 5-3 6 0c1-3 5-3 6 0" stroke-width="3"/>')
LE = L0.replace(FIL, '<path d="M32 18v26M25.5 26h13" stroke-width="3.2"/>')
ANEL = '<path d="M27 14h5a18 18 0 0 1 0 36h-5z"/>'
JAN = ('<path fill="currentColor" stroke="none" d="M22.5 9.5H32A22.5 22.5 0 0 1 34.2 9.61V23.2H22.5ZM37.8 10.26A22.5 22.5 0 0 1 52.71 23.2H37.8Z'
       'M37.8 26.8H53.89A22.5 22.5 0 0 1 37.8 53.74ZM22.5 26.8H34.2V54.39A22.5 22.5 0 0 1 32 54.5H22.5Z"/>')
EVI = ('<path fill="currentColor" stroke="none" fill-rule="evenodd" d="M22.5 9.5H32A22.5 22.5 0 0 1 32 54.5H22.5Z'
       'M32.5 17V24H26V29H32.5V48H37.5V29H44V24H37.5V17Z"/>')
assert ANEL in S0 and L != L0
SE = S0.replace(ANEL, EVI)
L, S = L0, S0  # escolha do DSL em 25/12/2026: Farol sem cruz
a, xa = curva(OUT, {'wght': 700}, 'DSL', 44, 72, 38, 1)
b, xb = curva(OUT, {'wght': 500}, 'Marketing Digital', 16.5, 73, 58)
c, xc = curva(ARC, {'wght': 850, 'wdth': 125}, 'DSL', 45, 88, 40)
d, xd = curva(ARC, {'wght': 600, 'wdth': 110}, 'Marketing Digital', 14.5, 89, 59)
w1, w2 = max(xa, xb) + 2, max(xc, xd) + 2
sprite = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="s1" viewBox="0 0 64 64">{L}</symbol>'
  f'<symbol id="s1a" viewBox="0 0 64 64">{L0}</symbol><symbol id="s1e" viewBox="0 0 64 64">{LE}</symbol>'
  f'<symbol id="s2a" viewBox="0 0 80 64">{S0}</symbol><symbol id="s2e" viewBox="0 0 80 64">{SE}</symbol>'
  f'<symbol id="p1" viewBox="0 0 64 66">{LP}</symbol><symbol id="s2" viewBox="0 0 80 64">{S}</symbol>'
  f'<symbol id="p2" viewBox="4 0 54 64">{S0.split("<path class")[0]}</symbol>'
  f'<symbol id="l1" viewBox="0 0 {w1:.0f} 64">{L}<path fill="currentColor" d="{a}{b}"/></symbol>'
  f'<symbol id="l2" viewBox="0 0 {w2:.0f} 64">{S}<path fill="currentColor" d="{c}{d}"/></symbol></svg>')
f64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
face = ''.join(f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{f64(p)}) format('woff2');font-weight:{w};font-stretch:{s};font-display:swap}}"
  for n, p, w, s in [('Archivo', ARC, '100 900', '62% 125%')])
h = open(os.path.join(A, 'pagina.html'), encoding='utf-8').read()
sv = lambda n: 'data:image/svg+xml;base64,' + f64(os.path.join(A, 'logos', n))

h = h.replace('/*FONTES*/', face).replace('<!--SPRITE-->', sprite).replace('%W1%', f'{w1/64:.3f}').replace('%W2%', f'{w2/64:.3f}')
open(os.path.join(A, '..', 'marca-e-site-dsl.html'), 'w', encoding='utf-8').write(h)
print(len(h) // 1024, 'KB')
