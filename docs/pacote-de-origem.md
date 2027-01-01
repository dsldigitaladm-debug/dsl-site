# Site da DSL: pacote completo (28/12/2026)

Versão mais nova do site, do guia e dos logos. Não depende de links `claude.ai` nem da pasta do projeto. Nada publicado. Página: [[Design - Marca DSL]].

## O que tem aqui
| Pasta | O que é |
|---|---|
| `site/marca-e-site-dsl.html` | protótipo pronto (site, marca e páginas); abre direto no navegador |
| `site/desentupidora-dedetizadora.html` | página para desentupidoras e dedetizadoras (proposta) |
| `site/fonte/` | fonte do protótipo: `pagina.html` (onde se edita), `gerar.py`, `video.js`, fontes e logos dos produtos |
| `pagina-desentupidora/` | fonte da página por segmento (`fonte/pagina.html` e `gerar.py`) |
| `marca/` | guia aprovado, tokens, fontes, logos SVG e PNG, gerador |
| `video/` | vídeo do agente de IA |
| `ANALISE-E-PLANO.md` | análise do site atual e plano |

## Como retomar na outra conta
1. Ligar o repositório `dsldigitaladm-debug/meu-cerebro` e ler [[Design DSL]] e [[Design - Marca DSL]].
2. **Fazer cópia** desta pasta para `01-Fontes/Site DSL AAAA-MM-DD/`. Não editar a original.
3. Na cópia, editar `site/fonte/pagina.html` (não editar o HTML pronto).
4. Gerar: `pip install fonttools brotli` e `python3 -I site/fonte/gerar.py`. Para a página por segmento: `python3 -I pagina-desentupidora/fonte/gerar.py`, e copiar o `index.html` gerado para `site/desentupidora-dedetizadora.html`.
5. Abrir no navegador, conferir celular e computador, e anotar no cérebro.

## Antes de publicar (só o Bruno)
- O site atual é WordPress com Elementor; este pacote é um protótipo em HTML. Falta decidir onde hospedar.
- O protótipo tem a barra de troca de tela no topo, que sai na versão final.
- O formulário abre o WhatsApp e **não guarda contatos**. Faltam destino, aviso de cookies e Política de Privacidade.
- Selo oficial do Google Partner.

Testado em 28/12/2026: os dois geradores refazem os HTML idênticos.
