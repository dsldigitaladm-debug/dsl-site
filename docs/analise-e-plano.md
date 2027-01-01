# DSL: marca e site novo

**ATUALIZAÇÃO, 25/12/2026:** o DSL escolheu a direção **2 · Farol, sem cruz**. Guia e arquivos em `design/dsl/marca/`. As duas direções e as versões com cruz ficaram em `estudo-duas-direcoes-e-cruz.html`; o que está abaixo sobre elas é histórico.

**Data:** 25/12/2026 · **Estado:** marca escolhida pelo DSL. Falta o ok do Bruno, que também é quem publica o site (WordPress).
**Para ver:** `marca-e-site-dsl.html`. A barra do topo troca direção, site/marca e página de anúncio.

## Briefing
- **Pedido do DSL:** site moderno, dinâmico, voltado para serviços e para tráfego pago.
- **Público:** dono de negócio de serviço local. [Provável]
- **Ação principal:** pedir orçamento no WhatsApp.
- **Métrica:** pedidos de orçamento por visita, separados por anúncio.

## Site atual (lido em 25/12/2026)
| Onde | Problema | Evidência | Impacto | Sugestão | Prioridade |
|---|---|---|---|---|---|
| Serviços | 3 botões "Solicitar Orçamento" não abrem nada | link `#` | perde pedido | ligar ao WhatsApp | urgente |
| Ligar | número (85) 3300-1838 é diferente do (61) 3550-6838 do WhatsApp | link `tel:` | ligação pode ir para o lugar errado | **28/12: os certos são (61) 3550-6838 e (61) 99633-6945** | urgente |
| Profissionais | nomes e fotos do modelo: Baen James, Carly Neith, Trent Jeo | seção da equipe | tira a confiança | remover ou pôr a equipe real | urgente |
| Contadores | "Satisfied Clients 0", "Projects Completed 0" | seção Sobre | tira a confiança | remover | urgente |
| Facebook do rodapé | leva a facebook.com, sem a página da DSL | link | link inútil | corrigir ou remover | alta |
| Textos | "agora meso", "Seus correntes" (concorrentes), "Get Started" | página inicial | descuido | corrigir | alta |
| Google | sem título principal (H1) e sem descrição da página | código da página | pior na busca | incluir | alta |
| Topo no computador | logotipo ocupa a primeira tela inteira; a oferta fica embaixo | captura em 1024 px | visitante não entende o que é | novo topo | alta |
| "94% das empresas" | número sem fonte | topo | promessa frágil | retirar | média |

## As duas direções
| | 1 · Lâmpada | 2 · Farol (recomendada) |
|---|---|---|
| Ideia | a lâmpada de hoje, mais limpa | a lâmpada deitada vira o D de DSL e aponta para o cliente |
| Cores | `#f7b92c`, `#2a2822` | `#ffd91a`, `#2a0f3d` |
| Fontes (OFL 1.1) | Outfit + Instrument Sans | Archivo |
| Forte | continuidade | só da DSL; boa em anúncio |
| Fraco | lâmpada é comum em agências | exige trocar tudo de uma vez |

As duas ficam longe do azul do Guardian Ads e do petróleo do DSL One, seguindo a regra de marcas separadas.

**Cruz (pedido do DSL, 25/12):** discreta, dentro do símbolo. Na Lâmpada é o fio aceso; no Farol, os vãos entre as peças, como no DSL One. Em 32 px ou menos, a versão simples sai sem a cruz.

## Agente com IA e produtos (pedido do DSL, 25/12)
- **Agente de atendimento com IA:** quarto serviço, com página de anúncio própria. O texto diz que é assistente virtual e que passa para uma pessoa. Confirmar o que a DSL já entrega hoje.
- **DSL One e DSL Guardian Ads:** seção própria, com as cores de cada marca, etiqueta "Em breve" e botão "Quero ser avisado". Os dois ainda não estão prontos para cliente.
- **Antes de publicar:** ok do Bruno. O guia do DSL One pede evitar uso público amplo até a consulta no INPI, e o visual do Guardian também depende do Bruno.
- **INPI:** a triagem de 24/12 achou um pedido "DSL" de outra empresa em exame na classe 35, a de publicidade (941612031). Vale um profissional de marcas.

## Páginas para tráfego pago
Uma página por serviço (Google, redes sociais, sites, agente com IA). O título repete a promessa do anúncio, o menu some, o serviço vem primeiro e o formulário já chega preenchido com ele.
- **Eventos a medir (Bruno configura):** `clique_whatsapp` (topo, serviço, fixo, final), `envio_formulario`, `rolagem_50`, `rolagem_90`, sempre com a página de origem.
- **Teste A/B:** "Apareça no Google na hora em que procuram o seu serviço" contra "Seu próximo cliente está pesquisando agora". Métrica: clique no WhatsApp por visita.

## Para confirmar com o DSL e o Bruno
1. Telefone e WhatsApp certos.
2. Textos de "Como funciona", dos itens de cada serviço e das dúvidas (escrevi uma proposta; preço e prazo não foram inventados).
3. Autorização dos clientes para logotipos e depoimentos. No protótipo há só espaços de exemplo.
4. Página da DSL no Instagram e no Facebook.

## Conferido
360, 375, 768 e 1440 px sem rolagem lateral; contraste das cores principais acima de 4,5; validação, envio e falha do formulário; movimento desligado para quem pede menos movimento.
**Não conferido:** Lighthouse, leitor de tela, INPI, páginas internas do site atual, se o formulário atual chega a alguém. Foi testado no navegador do ambiente, não em aparelho real.

## Depois da escolha
Guia de marca oficial (`design/dsl/marca/`), tokens, logotipos em SVG e PNG, e páginas prontas para o Bruno montar no WordPress.

## Demo 3D (pedido do DSL, 25/12)
- **Onde:** os quatro serviços e a malha de cliques do Guardian Ads. A logo fica no desenho normal, a pedido do DSL. Só o que está na tela é desenhado.
- Three.js 0.170.0 (licença MIT), cerca de 170 KB comprimido, carregado só depois da página pronta.
- Liga sozinho apenas no site completo e em tela de computador. Nas páginas de anúncio e no celular começa desligado, para abrir rápido.
- Sem WebGL, sem rede ou com movimento reduzido, aparece o desenho simples. A animação para fora da tela.
- **Dependência nova: precisa do ok do Bruno** antes de ir para o WordPress. Lá, servir o arquivo do próprio site.
- Não medido: Lighthouse e fluidez em aparelho real.

## Movimento na rolagem (pedido do DSL, 25/12)
Faixa de serviços que corre, cartões de serviço que se empilham (computador), etapas que acendem, produtos que entram pelos lados, títulos que se revelam e barra de progresso. Feito sem biblioteca. No celular os cartões não se empilham; com movimento reduzido, tudo fica parado.

## Vídeo do agente e carregamento (pedidos do DSL, 25/12)
- **No site:** seção "Veja o agente atendendo um cliente". A conversa é animada pelo próprio código, sem baixar vídeo, com pausa, barra de tempo e a conversa em texto.
- **Para anúncio e redes:** `video/agente-ia-vertical.mp4`, 1080x1920, 33 s, 1,4 MB, sem som. Conversa e empresa fictícias.
- **Peso:** página com cerca de 136 KB comprimida. O Three.js só baixa quando os serviços se aproximam da tela.
- **Lighthouse (celular simulado, servidor local):** performance 100, acessibilidade 100, SEO 100. No WordPress o resultado pode cair; medir de novo lá. Isto substitui os "não medido" acima.

## Ajustes pedidos pelo DSL em 25/12, 22h25 (valem sobre o que está acima)
- **Fora por enquanto:** produtos da DSL, clientes e depoimento. Guardados em `fonte/pagina-com-produtos-e-clientes.html`. Quando os produtos ficarem prontos, o título será "Conheça nossas soluções".
- **Logos** do Google, Google Ads, Meta, Facebook e Instagram nos serviços de anúncio, com aviso de marcas no rodapé. Não dizer "parceiro oficial" sem ter o selo. Conferir as regras de uso de cada marca antes de publicar.
- **Agente com IA:** personalizado, com nome, atende como alguém do time; quadro comparando com o robô de menu. O site não promete que o cliente será enganado, e a regra recomendada é: se perguntarem, o agente não nega que é IA. O vídeo foi refeito.

## Ajustes de 25/12, 23h (pedidos do DSL)
Conversa do agente com aparência de WhatsApp, no site e no vídeo; "Instagram" no lugar de "Redes"; nomes Google Ads e Meta Ads; serviço de sites virou "Sites otimizados para o Google Ads"; cantos arredondados.

**Google Partner (informado pelo DSL em 25/12):** entrou em texto na primeira tela e no serviço de Google Ads. O selo oficial precisa vir da conta Google Partners da DSL; não foi desenhado nem imitado.

## 28/12: aprovado
Guia e site aprovados pelo DSL Arruda. Os dois WhatsApps entraram no contato e no rodapé; os botões abrem o (61) 3550-6838.

## 28/12, 9h: botões fixos e formulário (pedidos do DSL)
- Celular: "Ligar" e "WhatsApp" fixos embaixo, os dois no (61) 3550-6838, que é o WhatsApp principal.
- Formulário: abre o WhatsApp com nome e serviço já escritos. E-mail opcional. Caixa de autorização para novidades e anúncios, desmarcada por padrão.
- Evento `envio_formulario` no `dataLayer` (serviço e autorização, sem nome, telefone ou e-mail).
- Para guardar contatos: preencher `GUARDAR` em `fonte/pagina.html` com o endereço que recebe os dados (nome, telefone, e-mail, serviço, autorização, texto do aceite, página e hora). Vazio hoje: nada é guardado. Endereço público e LGPD são decisão e execução do Bruno.
- Só quem marcou a caixa entra em lista de anúncio.
- Falta na versão final: aviso de cookies antes da etiqueta de remarketing e Política de Privacidade com esse uso.
