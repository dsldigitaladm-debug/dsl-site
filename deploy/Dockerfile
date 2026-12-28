# RASCUNHO. NÃO CONSTRUIR NEM APLICAR. Só o Bruno constrói a imagem e aplica na VPS.
# Site estático da DSL: só arquivos, sem banco, sem segredo, sem WordPress.
# Trocar PREENCHER pelo digest sha256 da imagem base oficial (nginxinc/nginx-unprivileged) conferido pelo Bruno.
FROM nginxinc/nginx-unprivileged@sha256:PREENCHER
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY public/ /usr/share/nginx/html/
EXPOSE 8080
