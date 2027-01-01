# dsl-site

Site estático da DSL Marketing Digital (marca Farol), preparado para o Cloudflare (01/01/2027), sem WordPress. **Como publicar: [`docs/cloudflare.md`](docs/cloudflare.md).** A proposta anterior, na VPS (`deploy/` e o plano abaixo), fica guardada. **Rascunho: nada foi publicado, nenhum DNS foi alterado, nada foi aplicado na VPS.** Só o Bruno publica.

## O que tem aqui
| Pasta | O que é |
|---|---|
| `public/` | o que o servidor entrega: `index.html` (site completo), as páginas em pastas, `404.html`, `_headers`, `_redirects` e `video/` |
| `fonte/` | fonte editável: `site/pagina.html` + `gerar.py`, e `pagina-desentupidora/` |
| `marca/` | guia de marca aprovado em 28/12/2026, tokens, logos e fonte Archivo (OFL) |
| `deploy/` | `Dockerfile`, `nginx.conf` e `site.yml` (stack do Swarm com rótulos do Traefik), em rascunho |
| `docs/` | análise do site atual e plano; `pacote-de-origem.md` explica de onde veio (cérebro, `01-Fontes/Site DSL 2026-12-28/`) |

## Páginas e endereços
`/` (início), `/google/`, `/meta/`, `/sites/`, `/agente-ia/`, `/desentupidora-dedetizadora/` e as legais `/politica-de-privacidade/`, `/termos-de-uso/`, `/exclusao-de-dados/`. Cada página de anúncio tem endereço próprio, sem a barra do protótipo.

**Gerar e conferir** (na raiz): `python3 -I deploy/gerar-paginas.py`, `python3 -I deploy/gerar-legais.py` e `python3 -I deploy/conferir.py`. O `conferir.py` falha enquanto houver marcador `[PREENCHER ...]` ou link interno sem página; só construir a imagem com ele verde. Textos legais: `fonte/legal/` (aprovados em 28/12/2026). O protótipo-base fica em `fonte/prototipo/index.html`.

## Como refazer o HTML
`pip install fonttools brotli`, depois `python3 -I fonte/site/gerar.py` e copiar o resultado (`fonte/marca-e-site-dsl.html`) para `public/index.html`. Na página de desentupidora: `python3 -I fonte/pagina-desentupidora/gerar.py`. Não editar o HTML pronto; editar `pagina.html`.

## Proposta anterior: VPS (substituída pelo Cloudflare)
1. Backup do WordPress atual e da zona de DNS (HostGator, só leitura, login do Bruno).
2. Construir a imagem (`deploy/Dockerfile`, base por digest) e aplicar `deploy/site.yml` em um **subdomínio de teste** da VPS nova, atrás do Traefik, com `noindex`.
3. Testar no celular, medir o Lighthouse na VPS e conferir WhatsApp, Ligar e formulário.
4. Só depois, trocar os registros A da raiz e do `www` para a VPS (TTL baixo 24 h antes). **Não mexer em MX, SPF, DKIM nem NS**: o e-mail é do Titan e não depende do site.
5. Manter o WordPress no HostGator por 30 dias, sem DNS apontando.

**Volta atrás:** devolver o registro A da raiz e do `www` ao endereço do HostGator (TTL baixo). Antes da troca de DNS, `docker stack rm dsl-site` desfaz tudo; nada mais depende do site.

## O que falta antes de publicar
- Falta o endereço da empresa nos termos (`[PREENCHER: endereço]`). O foro (Taguatinga, DF) já está. Revisar o texto da Evolution com profissional.
- Política de Cookies (`/politica-de-cookies-br/`) e aviso de cookies: a página antiga do WordPress é de 2024, de gerador, e não cabe aqui. Escrever uma nova e o aviso **antes** de qualquer etiqueta de remarketing.
- Página de exclusão e política: o e-mail da encarregada é o do texto aprovado; conferir se é o desejado para o público.
- Destino do formulário: `GUARDAR` está vazio, então o formulário só abre o WhatsApp e **não guarda contatos**. Sem remarketing até haver destino, aviso de cookies e política cobrindo o uso.
- Three.js 0.170.0 vem do jsdelivr; servir pelo próprio site (precisa do OK do Bruno para a dependência) ou desligar o 3D. Depois, apertar o CSP em `deploy/nginx.conf`.
- Redirecionar as URLs que o Google Ads e o app da Meta já usam (`/politica-de-privacidade/` etc.).
- Preencher no `deploy/`: digest da imagem base e da imagem final, rede e resolvedor do Traefik.
- Páginas legais (política, termos, exclusão): estão como rascunho no WordPress; foro e endereço faltam; revisão profissional do texto sobre a Evolution.
- Selo Google Partner: já no topo do site (`public/partner/`, arquivos oficiais em `marca/google-partner/`, link para a página da agência); também na página de desentupidora (01/01/2027). Pesquisa no INPI (pedido "DSL" na classe 35).
- Backup da VPS nova antes de ela servir qualquer produção.

## Regras
Sem segredo, sem senha, sem dado de cliente final neste repositório. Telefones e WhatsApp do site são os contatos oficiais públicos da DSL. Mudanças entram por PR; o merge é do Bruno.
