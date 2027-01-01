/* Aviso de cookies e etiqueta do Google Ads. A etiqueta SÓ carrega depois do "Aceitar". */
(function () {
  if (window.top !== window) return; // prévia dentro de outra página: sem aviso repetido
  var ID = 'AW-16561388500', CHAVE = 'dsl-cookies', aviso;
  function ler() { try { return localStorage.getItem(CHAVE); } catch (e) { return null; } }
  function gravar(v) { try { localStorage.setItem(CHAVE, v); } catch (e) {} }

  function ligar() {
    if (window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'denied' });
    window.gtag('js', new Date());
    window.gtag('config', ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  }

  function apagar() { // cookies do Google Ads criados neste site
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!/^_gc(l|_)|^_gac/.test(n)) return;
      var partes = location.hostname.split('.');
      var dominios = [''];
      for (var i = 0; i < partes.length - 1; i++) dominios.push('; domain=.' + partes.slice(i).join('.'));
      dominios.forEach(function (d) { document.cookie = n + '=; Max-Age=0; path=/' + d; });
    });
  }

  function escolher(v) {
    var antes = ler();
    gravar(v);
    aviso.remove(); aviso = null;
    if (v === 'sim') ligar();
    else { apagar(); if (antes === 'sim') location.reload(); }
  }

  function mostrar() {
    if (aviso) return;
    var css = document.createElement('style');
    css.textContent = '#ck{position:fixed;z-index:2147483000;left:12px;right:12px;bottom:12px;max-width:520px;margin:0 auto;background:#fff;color:#2a0f3d;border:2px solid #2a0f3d;border-radius:18px;padding:16px;box-shadow:0 12px 40px rgba(42,15,61,.28);font:15px/1.5 Archivo,system-ui,sans-serif;text-align:left}#ck p{margin:0 0 12px}#ck a{color:#2a0f3d;text-decoration:underline}#ck div{display:flex;gap:10px}#ck button{flex:1;min-height:44px;border-radius:999px;border:2px solid #2a0f3d;background:#fff;color:#2a0f3d;font:700 15px Archivo,system-ui,sans-serif;cursor:pointer}#ck button[data-v=sim]{background:#2a0f3d;color:#fff}#ck :focus-visible{outline:3px solid #ffd91a;outline-offset:2px}';
    aviso = document.createElement('section');
    aviso.id = 'ck';
    aviso.setAttribute('aria-label', 'Aviso de cookies');
    aviso.innerHTML = '<p>Usamos cookies do Google Ads para medir nossos anúncios e mostrar anúncios da DSL a você. <a href="/politica-de-cookies-br/">Política de Cookies</a></p><div><button type="button" data-v="nao">Recusar</button><button type="button" data-v="sim">Aceitar</button></div>';
    aviso.appendChild(css);
    aviso.addEventListener('click', function (e) { var v = e.target.getAttribute('data-v'); if (v) escolher(v); });
    document.body.appendChild(aviso);
  }

  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('[data-cookies]')) { e.preventDefault(); mostrar(); }
  });
  var escolha = ler();
  if (escolha === 'sim') ligar(); else if (escolha !== 'nao') mostrar();
})();
