# dsl-site

Site estático da DSL Marketing Digital (marca Farol), para servir na VPS nova sem WordPress. **Rascunho: nada foi publicado, nenhum DNS foi alterado, nada foi aplicado na VPS.** Só o Bruno publica.

## O que tem aqui
| Pasta | O que é |
|---|---|
| `public/` | o que o servidor entrega: `index.html` (site completo), `desentupidora-dedetizadora.html` (página de anúncio, proposta) e `video/` |
| `fonte/` | fonte editável: `site/pagina.html` + `gerar.py`, e `pagina-desentupidora/` |
| `marca/` | guia de marca aprovado em 28/12/2026, tokens, logos e fonte Archivo (OFL) |
| `deploy/` | `Dockerfile`, `nginx.conf` e `site.yml` (stack do Swarm com rótulos do Traefik), em rascunho |
| `docs/` | análise do site atual e plano; `pacote-de-origem.md` explica de onde veio (cérebro, `01-Fontes/Site DSL 2026-12-28/`) |

## Como refazer o HTML
`pip install fonttools brotli`, depois `python3 -I fonte/site/gerar.py` e copiar o resultado (`fonte/marca-e-site-dsl.html`) para `public/index.html`. Na página de desentupidora: `python3 -I fonte/pagina-desentupidora/gerar.py`. Não editar o HTML pronto; editar `pagina.html`.

## Plano de publicação (cada passo só com OK do Bruno)
1. Backup do WordPress atual e da zona de DNS (HostGator, só leitura, login do Bruno).
2. Construir a imagem (`deploy/Dockerfile`, base por digest) e aplicar `deploy/site.yml` em um **subdomínio de teste** da VPS nova, atrás do Traefik, com `noindex`.
3. Testar no celular, medir o Lighthouse na VPS e conferir WhatsApp, Ligar e formulário.
4. Só depois, trocar os registros A da raiz e do `www` para a VPS (TTL baixo 24 h antes). **Não mexer em MX, SPF, DKIM nem NS**: o e-mail é do Titan e não depende do site.
5. Manter o WordPress no HostGator por 30 dias, sem DNS apontando.

**Volta atrás:** devolver o registro A da raiz e do `www` ao endereço do HostGator (TTL baixo). Antes da troca de DNS, `docker stack rm dsl-site` desfaz tudo; nada mais depende do site.

## O que falta antes de publicar
- Tirar a barra de troca de telas do topo (só existe no protótipo; edita em `fonte/site/pagina.html`).
- Destino do formulário: `GUARDAR` está vazio, então o formulário só abre o WhatsApp e **não guarda contatos**. Sem remarketing até haver destino, aviso de cookies e política cobrindo o uso.
- Three.js 0.170.0 vem do jsdelivr; servir pelo próprio site (precisa do OK do Bruno para a dependência) ou desligar o 3D. Depois, apertar o CSP em `deploy/nginx.conf`.
- Redirecionar as URLs que o Google Ads e o app da Meta já usam (`/politica-de-privacidade/` etc.).
- Preencher no `deploy/`: digest da imagem base e da imagem final, rede e resolvedor do Traefik.
- Páginas legais (política, termos, exclusão): estão como rascunho no WordPress; foro e endereço faltam; revisão profissional do texto sobre a Evolution.
- Selo Google Partner: já no topo do site (`public/partner/`, arquivos oficiais em `marca/google-partner/`, link para a página da agência); falta pôr também na página de desentupidora. Pesquisa no INPI (pedido "DSL" na classe 35).
- Backup da VPS nova antes de ela servir qualquer produção.

## Regras
Sem segredo, sem senha, sem dado de cliente final neste repositório. Telefones e WhatsApp do site são os contatos oficiais públicos da DSL. Mudanças entram por PR; o merge é do Bruno.
