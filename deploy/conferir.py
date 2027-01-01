"""Confere o site antes de construir a imagem. Sai com erro (1) se algo impede a publicação.

Uso (na raiz do repositório): python3 -I deploy/conferir.py
Confere: marcadores [PREENCHER] nos HTML de public/ e links internos que não levam a nenhuma página.
"""
import os
import re
import sys

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
erros = []
paginas = []
for pasta, _, arquivos in os.walk(PUBLIC):
    for a in arquivos:
        if a.endswith('.html'):
            paginas.append(os.path.join(pasta, a))


# Endereços resolvidos por redirecionamento no Cloudflare (public/_redirects)
REDIRECIONADOS = set()
arq = os.path.join(PUBLIC, '_redirects')
if os.path.isfile(arq):
    for linha in open(arq, encoding='utf-8'):
        partes = linha.split()
        if partes and not partes[0].startswith('#'):
            REDIRECIONADOS.add(partes[0])


def existe(rota):
    rota = rota.split('#')[0].split('?')[0]
    if rota in REDIRECIONADOS:
        return True
    if not rota.startswith('/'):
        return True
    destino = os.path.join(PUBLIC, rota.lstrip('/'))
    return os.path.isfile(destino) or os.path.isfile(os.path.join(destino, 'index.html'))


for p in paginas:
    texto = open(p, encoding='utf-8').read()
    rel = os.path.relpath(p, PUBLIC)
    if '[PREENCHER' in texto:
        erros.append(f'{rel}: ainda tem marcador [PREENCHER ...]')
    for rota in set(re.findall(r'(?:href|src)="(/[^"]*)"', texto)):
        if not existe(rota):
            erros.append(f'{rel}: link interno sem página: {rota}')

if erros:
    print('NÃO PUBLICAR. Pendências:')
    for e in sorted(erros):
        print(' -', e)
    sys.exit(1)
print('ok: sem marcadores e sem link interno quebrado')
