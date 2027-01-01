# Site da DSL no Cloudflare (via GitHub)

**Estado em 01/01/2027:** preparado no repositório. Nada publicado, nenhum DNS alterado. O site atual (WordPress na HostGator) continua no ar.

## O ponto de atenção
Para o domínio apontar para o Cloudflare, os **servidores de nome (nameservers)** precisam passar para o Cloudflare. O e-mail continua onde está, mas os registros dele passam a ser cadastrados no Cloudflare. Se faltar um registro, o e-mail para de chegar. Há também pelo menos um subdomínio em uso (`paulosalles.dslmarketingdigital.com.br`), que precisa ser copiado.

## Endereços que não podem quebrar
Levantado no site atual em 01/01/2027 (mapa do site e lista de páginas do WordPress).

| Endereço atual | No site novo |
|---|---|
| `/` | mesma página |
| `/politica-de-privacidade/` | mesmo endereço |
| `/politica-de-cookies-br/` | mesmo endereço (texto novo, em rascunho) |
| `/elementor-41/` ("Em construção") | redireciona para o início |
| `/elementor-landing-page-18/` | já dá "não encontrada" hoje |
| `paulosalles.dslmarketingdigital.com.br` | não muda: manter o registro DNS como está |

`/termos-de-uso/` e `/exclusao-de-dados/` não existem no site atual; passam a existir no novo. Conferir ainda as URLs finais usadas nas campanhas.

## Google Ads e cookies
A etiqueta `AW-16561388500` do site atual foi mantida (decisão do dono, 01/01/2027) e só carrega depois do "Aceitar" (`public/cookies.js`). **A Política de Cookies é um rascunho:** ler antes de publicar (`fonte/legal/politica-de-cookies-br.html`). Depois de publicado, conferir no Google Ads se a etiqueta aparece como ativa.

## Passo a passo (só o dono faz)

### 1. Antes
1. Preencher o endereço da empresa nos Termos de Uso (hoje aparece `[PREENCHER: endereço]`). Não publicar sem isso.
2. Fazer backup do WordPress na HostGator.
3. Na HostGator, abrir a zona de DNS do domínio e **tirar foto de todos os registros**.

### 2. Criar o projeto (não mexe no site atual)
1. Cloudflare > Workers e Pages > Criar > Importar repositório > `dsldigitaladm-debug/dsl-site`.
2. Nome: `dsl-site`. Comando de build: vazio. Comando de deploy: `npx wrangler deploy`. Ramo de produção: `main`.
3. Mesclar o PR no `main`. O Cloudflare publica em um endereço `dsl-site.<sua-conta>.workers.dev`.
4. Abrir esse endereço no celular e testar WhatsApp, Ligar e formulário.

### 3. Levar o DNS para o Cloudflare
1. Cloudflare > Adicionar domínio > `dslmarketingdigital.com.br` > plano Free.
2. Comparar a lista importada com a foto da HostGator, **linha por linha**. A importação automática pode deixar registros de fora. Conferir principalmente: `MX`, `TXT` (SPF, DKIM, DMARC, verificações do Google e da Meta), `CNAME`/`A` de e-mail (`mail`, `webmail`, `autodiscover`) e os subdomínios.
3. Deixar em **"Somente DNS" (nuvem cinza)** tudo que não for o site: e-mail, webmail, painel e subdomínios. Neste momento, deixar também a raiz e o `www` apontando para a HostGator.
4. Se o DNSSEC estiver ligado no Registro.br, desligar antes.
5. Onde o domínio está registrado (Registro.br ou HostGator), trocar os nameservers pelos dois que o Cloudflare mostrar.
6. Esperar o domínio ficar **Ativo**. Enviar e receber um e-mail de teste.

### 4. Apontar o site
1. Anotar os valores atuais da raiz e do `www` (é a volta atrás).
2. Apagar **só** os registros `A`/`CNAME` da raiz e do `www`.
3. Em Workers > `dsl-site` > Domínios, adicionar `www.dslmarketingdigital.com.br` e `dslmarketingdigital.com.br`.
4. Criar uma regra de redirecionamento 301 da raiz para o `www`, mantendo o caminho.
5. Testar as páginas da tabela e o e-mail de novo.

### Volta atrás
Remover os domínios do Worker e recriar os registros da raiz e do `www` com os valores anotados. Manter a HostGator contratada (o WordPress por pelo menos 30 dias; o e-mail sempre que depender dela).

## Depois de publicado
Toda mudança entra por ramo e PR. O ramo ganha uma prévia; o que entra no `main` publica sozinho.

Fontes: documentação do Cloudflare sobre [domínios próprios em Workers](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) e [arquivos estáticos](https://developers.cloudflare.com/workers/static-assets/).
