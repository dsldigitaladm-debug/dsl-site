"""Gera pronta.html (depois: deploy/gerar-paginas.py). Uso: python3 -I gerar.py"""
import base64, os
A = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(A, '..', '..', 'marca')
b = lambda *p: base64.b64encode(open(os.path.join(M, *p), 'rb').read()).decode()
h = open(os.path.join(A, 'pagina.html'), encoding='utf-8').read()
h = h.replace('%FONTE%', b('fontes', 'archivo-latin-wdth-normal.woff2')).replace('%LOGO%', b('logo', 'horizontal-cor.svg')).replace('%SELO%', b('google-partner', 'Partner-RGB.svg')).replace('%NEG%', b('logo', 'horizontal-negativo.svg'))
open(os.path.join(A, 'pronta.html'), 'w', encoding='utf-8').write(h)
