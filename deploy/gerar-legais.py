"""Gera as páginas legais em public/ a partir dos textos em fonte/legal/.

Uso (na raiz do repositório): python3 -I deploy/gerar-legais.py
Cada arquivo fonte/legal/<endereço>.html vira public/<endereço>/index.html. O texto é o aprovado pelo Bruno (rascunhos do
WordPress de 28/12/2026). Marcadores [PREENCHER ...] impedem a publicação: rode deploy/conferir.py antes de construir a imagem.
"""
import html
import os
import re

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FONTE = os.path.join(RAIZ, 'fonte', 'legal')
PUBLIC = os.path.join(RAIZ, 'public')

TITULOS = {
    'politica-de-privacidade': 'Política de Privacidade',
    'termos-de-uso': 'Termos de Uso',
    'exclusao-de-dados': 'Exclusão de dados',
    'politica-de-cookies-br': 'Política de Cookies',
}
RODAPE = ''.join(f'<a href="/{k}/">{v}</a>' for k, v in TITULOS.items() if k != 'politica-de-cookies-br')

PAGINA = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo} | DSL Marketing Digital</title>
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<style>
@font-face{{font-family:Archivo;src:url(/fonts/archivo-latin-wdth-normal.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%;font-display:swap}}
:root{{--uva:#2a0f3d;--amarelo:#ffd91a;--fundo:#fff;--suave:#f3eef7;--mudo:#64517a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--fundo);color:var(--uva);font:17px/1.65 Archivo,system-ui,sans-serif}}
header{{background:var(--uva);padding:14px 20px}}
header a{{display:inline-block}}
header img{{height:40px;width:auto;display:block}}
main{{max-width:760px;margin:0 auto;padding:32px 20px 56px}}
h1{{font-size:clamp(28px,5vw,40px);line-height:1.15;margin:0 0 20px}}
h2{{font-size:22px;margin:32px 0 8px}}h3{{font-size:18px;margin:20px 0 6px}}
a{{color:var(--uva);text-decoration:underline;text-underline-offset:3px}}
a:focus-visible{{outline:3px solid var(--uva);outline-offset:3px}}
mark{{background:var(--amarelo);color:var(--uva);padding:0 4px;border-radius:4px}}
footer{{background:var(--suave);padding:24px 20px;text-align:center;font-size:15px}}
footer a{{margin:0 10px;display:inline-block;padding:8px 0}}
</style>
</head>
<body>
<header><a href="/" aria-label="DSL Marketing Digital, página inicial"><img src="/img/logo-negativo.svg" alt="DSL Marketing Digital"></a></header>
<main>
<h1>{titulo}</h1>
{conteudo}
</main>
<footer>{rodape}<a href="/politica-de-cookies-br/">Política de Cookies</a><a href="#" data-cookies>Preferências de cookies</a></footer>
<script src="/cookies.js" defer></script>
</body>
</html>
"""


def main():
    for nome in sorted(os.listdir(FONTE)):
        if not nome.endswith('.html'):
            continue
        chave = nome[:-5]
        titulo = TITULOS.get(chave, chave)
        with open(os.path.join(FONTE, nome), encoding='utf-8') as f:
            conteudo = f.read()
        pasta = os.path.join(PUBLIC, chave)
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(PAGINA.format(titulo=html.escape(titulo), conteudo=conteudo, rodape=RODAPE))
        print('gerada /' + chave + '/')


if __name__ == '__main__':
    main()
