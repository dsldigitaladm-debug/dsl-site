"""Gera as páginas do site em public/ a partir do protótipo aprovado (fonte/prototipo/index.html).

Uso (na raiz do repositório): python3 -I deploy/gerar-paginas.py
Cada página de anúncio ganha um endereço próprio (/google/, /meta/, /sites/, /agente-ia/), sem a barra de troca
de telas do protótipo. O protótipo escolhe a página pelo trecho depois do # do endereço; aqui ele é fixado por página.
"""
import os
import re

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MODELO = os.path.join(RAIZ, 'fonte', 'prototipo', 'index.html')
PUBLIC = os.path.join(RAIZ, 'public')

# endereço -> (trecho do protótipo, título da página)
PAGINAS = {
    '': ('farol', 'DSL Marketing Digital | Sua empresa em destaque'),
    'google': ('farol-google', 'Google Ads para a sua empresa | DSL Marketing Digital'),
    'meta': ('farol-redes', 'Meta Ads: Instagram e Facebook | DSL Marketing Digital'),
    'sites': ('farol-sites', 'Sites otimizados para o Google Ads | DSL Marketing Digital'),
    'agente-ia': ('farol-ia', 'Agente de atendimento com IA | DSL Marketing Digital'),
}
LINKS_LEGAIS = ('<div class="w" style="padding:16px 0;display:flex;gap:8px 20px;flex-wrap:wrap;font-size:15px">'
                '<a href="/politica-de-privacidade/">Política de Privacidade</a><a href="/termos-de-uso/">Termos de Uso</a>'
                '<a href="/exclusao-de-dados/">Exclusão de dados</a><a href="/politica-de-cookies-br/">Política de Cookies</a><a href="#" data-cookies>Preferências de cookies</a></div>')
AVISO_COOKIES = '<script src="/cookies.js" defer></script>'
ESCONDE_BARRA = '<style>#barra{display:none!important}</style>'


def monta(html, trecho, titulo):
    # caminhos absolutos: as páginas ficam em pastas (/google/), onde o caminho relativo quebraria
    html = html.replace('src="partner/', 'src="/partner/').replace('data-src="desentupidora-dedetizadora.html"', 'data-src="/desentupidora-dedetizadora/"')
    html = re.sub(r'<title>.*?</title>', '<title>' + titulo + '</title>', html, count=1, flags=re.S)
    html = html.replace('</footer>', LINKS_LEGAIS + '</footer>', 1)
    html = html.replace('</head>', ESCONDE_BARRA + AVISO_COOKIES + '</head>', 1)
    fixa = "<script>if(!location.hash)history.replaceState(null,'','#" + trecho + "')</script>"
    return re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + fixa, html, count=1)


def main():
    with open(MODELO, encoding='utf-8') as f:
        modelo = f.read()
    for caminho, (trecho, titulo) in PAGINAS.items():
        pasta = os.path.join(PUBLIC, caminho)
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(monta(modelo, trecho, titulo))
    # Página de segmento (proposta): já é um arquivo próprio; ganha endereço em pasta.
    seg = os.path.join(PUBLIC, 'desentupidora-dedetizadora')
    os.makedirs(seg, exist_ok=True)
    with open(os.path.join(RAIZ, 'fonte', 'pagina-desentupidora', 'pronta.html'), encoding='utf-8') as f:
        html = f.read()
    html = html.replace('</footer>', LINKS_LEGAIS + '</footer>', 1) if '</footer>' in html else html.replace('</body>', LINKS_LEGAIS + '</body>', 1)
    html = html.replace('</head>', AVISO_COOKIES + '</head>', 1)
    with open(os.path.join(seg, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('páginas geradas:', ', '.join('/' + c for c in PAGINAS), '/desentupidora-dedetizadora')


if __name__ == '__main__':
    main()
