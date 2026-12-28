# Guia de marca: DSL Marketing Digital

Escolhido em 25/12/2026 (Farol, sem cruz) e **aprovado em 28/12/2026**. Para olhar: `../2026-12-25-marca-e-site/marca-e-site-dsl.html`, botão "Marca". Vale só para a agência: DSL One e DSL Guardian Ads têm guias próprios.

## A marca
- **Nome:** DSL Marketing Digital. Pode ser só "DSL" depois da primeira vez.
- **Frase:** Sua empresa em destaque.
- **Ideia:** a lâmpada de antes, deitada, vira um farol e forma o D de DSL. A luz aponta para quem deve aparecer: a empresa do cliente.

**Contatos oficiais (28/12/2026):** (61) 3550-6838 e (61) 99633-6945, os dois com WhatsApp.

## Logo (`logo/`, SVG; PNG em `logo/png/`)
| Arquivo | Quando usar |
|---|---|
| `horizontal-cor` | padrão, em fundo branco, claro ou amarelo |
| `horizontal-negativo` | fundo uva |
| `empilhado-*` | espaço quadrado |
| `simbolo-*` | símbolo sozinho, de 40 px para cima |
| `simbolo-simples` | abaixo de 40 px, sem os raios |
| `icone-app`, `icone-app-quadrado` | foto de perfil e aplicativo |
| `favicon` | aba do navegador (16, 32 e 48 px) |
| `*-mono-preto`, `*-mono-branco` | uma cor: carimbo, bordado, nota |

- Espaço livre em volta: a largura da rosca (as duas barras).
- Altura mínima da logo completa: 28 px.
- Não girar, esticar, inclinar, pôr sombra, trocar cores ou separar os raios. No site, a logo é sempre plana, sem 3D.
- As letras já estão em curvas: não precisa instalar fonte.

## Cores
| Nome | Cor | Uso |
|---|---|---|
| Amarelo farol | `#ffd91a` | marca, fundos grandes |
| Uva | `#2a0f3d` | texto, botões, fundo escuro |
| Apoio | `#64517a` | texto menor |
| Fundo suave | `#f3eef7` | faixas e cartões |
| Borda | `#8a779c` | borda de campo |
| Sucesso / alerta / erro | `#13704a` / `#855200` / `#b3261e` | sempre com palavra |

Contraste calculado: uva no amarelo 12,3; uva no branco 17,0; apoio no branco 7,0. **Proibido amarelo sobre branco (1,4) e branco sobre amarelo.**

## Letras
Archivo, licença livre OFL 1.1 (`fontes/`). Títulos: peso 850, largura 118%. Textos: peso 400 e 600, largura normal. Reserva: Arial. Servir do próprio site.

## Cantos
Arredondados, a pedido do DSL (25/12): 18 px em botões, 11 px em campos, 27 px em cartões. O desenho da logo não muda.

## Imagens e movimento
Ilustrações em amarelo, uva e branco. Foto só com licença livre ou autorização. Movimento ajuda a entender o serviço e para quando a pessoa pede menos movimento.

## Voz
Frase curta e concreta, como conversa de balcão. Sem promessa de resultado nem número sem fonte.
| Assim | Em vez de |
|---|---|
| Sua empresa aparece quando a pessoa procura | Maximizamos seu retorno sobre o investimento |
| Quem decide a posição é o leilão do Google | Garantimos o primeiro lugar |

## Páginas
Todas no mesmo protótipo (`../2026-12-28-marca-e-site-com-segmento/marca-e-site-dsl.html`, campo "Página").

| Página | Endereço no protótipo |
|---|---|
| Site completo | `#farol` |
| Anúncio: Google Ads | `#farol-google` |
| Anúncio: Meta Ads | `#farol-redes` |
| Anúncio: sites para Google Ads | `#farol-sites` |
| Anúncio: agente com IA | `#farol-ia` |
| Anúncio: desentupidora e dedetizadora (proposta, 28/12/2026) | `#farol-segmento` |

### Em todas as páginas
- Botão flutuante de WhatsApp, verde `#13704a`, com pulso e balanço leve. Para quando a pessoa pede menos movimento.
- "WhatsApp" e "Ligar" fixos no rodapé, no celular e no computador.
- Formulário que abre o WhatsApp, com caixa de aceite desmarcada para novidades e anúncios.

### Página por segmento
- É da DSL, vendendo Google Ads, Meta Ads e o agente a empresas do segmento.
- Conversa de exemplo: cada mensagem do agente começa com a assinatura "Bia · Agente de IA". Primeiro explica o serviço, depois pede o endereço. Dados sempre inventados.
- Dedetização: a propaganda da empresa precisa do número da licença e não usa "seguro" ou "atóxico" (RDC 622/2022, art. 22).

## Para quem implementa
`tokens.css` e `tokens.json` têm os mesmos valores. Para gerar de novo: `fonte/marca.py` e `fonte/png.js`.

## Não conferido
INPI: a triagem de 24/12 achou um pedido "DSL" de outra empresa em exame na classe 35, a de publicidade (941612031). O desenho do símbolo não foi pesquisado. Consultar um profissional de marcas. Impressão e bordado também não foram testados.
