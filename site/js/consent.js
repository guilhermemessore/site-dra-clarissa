/* Dra. Clarissa Caramez — cookies (LGPD), Google Analytics 4, Meta Pixel e clique no WhatsApp.
 *
 * COMO ATIVAR: preencha os dois IDs abaixo e publique.
 *   GA_ID    → Google Analytics > Administrador > Fluxos de dados > Web > "ID da métrica" (começa com G-)
 *   PIXEL_ID → Meta Gerenciador de Eventos > Fontes de dados > Pixel > ID (só números)
 * Enquanto um ID estiver vazio, aquela ferramenta simplesmente não carrega.
 *
 * Regras:
 *   - Nada de estatística ou marketing é carregado antes de a visitante escolher (modo básico do Consent Mode v2).
 *   - "Estatística" libera o Google Analytics. "Marketing" libera o Meta Pixel e os sinais de anúncio do Google.
 *   - A escolha vale 12 meses; depois o aviso aparece de novo.
 *   - Qualquer link com data-cookie-prefs reabre as preferências (está no rodapé).
 */
(function () {
  var GA_ID = 'G-18V0QSJPKV';     // ex.: 'G-ABC123DEF4'
  var PIXEL_ID = '3788012904672934';

  var KEY = 'cc_consentimento_v1';
  var VALIDADE = 365 * 24 * 60 * 60 * 1000;
  var POLITICA = '/politica-de-privacidade.html';

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;

  gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'denied',
    functionality_storage: 'granted',
    security_storage: 'granted'
  });
  gtag('set', 'ads_data_redaction', true);

  /* ---------- armazenamento da escolha ---------- */
  function ler() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (c && typeof c.t === 'number' && Date.now() - c.t < VALIDADE) return c;
    } catch (e) {}
    return null;
  }
  function salvar(c) {
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
  }

  /* ---------- carregamento das ferramentas ---------- */
  var gaCarregado = false, pixelCarregado = false;

  function carregarGA() {
    if (gaCarregado || !GA_ID) return;
    gaCarregado = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', GA_ID);
  }

  function carregarPixel() {
    if (pixelCarregado || !PIXEL_ID) return;
    pixelCarregado = true;
    /* código padrão da Meta */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', PIXEL_ID);
    window.fbq('track', 'PageView');
  }

  function aplicar(c) {
    gtag('consent', 'update', {
      analytics_storage: c.a ? 'granted' : 'denied',
      ad_storage: c.m ? 'granted' : 'denied',
      ad_user_data: c.m ? 'granted' : 'denied',
      ad_personalization: c.m ? 'granted' : 'denied'
    });
    if (c.a || c.m) carregarGA();
    if (c.m) carregarPixel();
    if (!c.m && pixelCarregado && window.fbq) window.fbq('consent', 'revoke');
  }

  function decidir(a, m) {
    var c = { a: !!a, m: !!m, t: Date.now() };
    salvar(c);
    aplicar(c);
    fechar();
  }

  /* ---------- clique no WhatsApp (conversão) ---------- */
  function cidadeDoLink(href) {
    var h = decodeURIComponent(href || '').toLowerCase();
    if (h.indexOf('são josé') > -1 || h.indexOf('sao jose') > -1 || h.indexOf('sjc') > -1) return 'sao-jose-dos-campos';
    if (h.indexOf('rio de janeiro') > -1 || h.indexOf('barra da tijuca') > -1) return 'rio-de-janeiro';
    return 'geral';
  }
  function origemDoLink(a) {
    if (a.closest('.links')) return 'instagram-bio';
    if (a.closest('footer')) return 'rodape';
    if (a.getAttribute('aria-label') && /whatsapp/i.test(a.getAttribute('aria-label'))) return 'botao-flutuante';
    if (a.closest('#agendar')) return 'onde-atendo';
    if (a.closest('#duvidas')) return 'duvidas';
    if (a.closest('.cta')) return 'chamada-final';
    if (a.closest('article')) return 'artigo';
    return 'pagina';
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href*="wa.me"], a[href*="api.whatsapp.com"]') : null;
    if (!a) return;
    var cidade = cidadeDoLink(a.getAttribute('href'));
    var origem = origemDoLink(a);
    if (gaCarregado) {
      gtag('event', 'clique_whatsapp', {
        cidade: cidade,
        origem: origem,
        pagina: location.pathname,
        transport_type: 'beacon'
      });
    }
    if (pixelCarregado && window.fbq) {
      window.fbq('track', 'Contact', { content_name: cidade, content_category: origem });
    }
  }, true);

  /* ---------- aviso de cookies ---------- */
  var CSS = '' +
    '#cc-aviso{position:fixed;left:16px;right:16px;bottom:16px;z-index:1000;max-width:560px;margin-left:auto;' +
    'background:#FAF2EA;color:#4E3A31;border:1px solid #DFC8B8;border-radius:20px;box-shadow:0 18px 48px rgba(78,58,49,.22);' +
    'padding:22px 24px;font-family:Jost,system-ui,sans-serif;font-weight:300;font-size:15px;line-height:1.55}' +
    '#cc-aviso h2{font-family:"Cormorant Garamond",Georgia,serif;font-weight:500;font-size:22px;margin:0 0 6px;line-height:1.2}' +
    '#cc-aviso p{margin:0 0 14px}' +
    '#cc-aviso a{color:#8C5B47;border-bottom:1px solid #8C5B47;text-decoration:none}' +
    '#cc-aviso .cc-botoes{display:flex;flex-wrap:wrap;gap:10px}' +
    '#cc-aviso button{font:inherit;font-size:12px;letter-spacing:1.6px;text-transform:uppercase;border-radius:999px;padding:12px 20px;cursor:pointer;border:1px solid #4E3A31}' +
    '#cc-aviso .cc-pri{background:#4E3A31;color:#FAF2EA}' +
    '#cc-aviso .cc-sec{background:transparent;color:#4E3A31}' +
    '#cc-aviso .cc-link{border:0;padding:12px 4px;background:none;color:#8C5B47;text-decoration:underline}' +
    '#cc-aviso .cc-opcoes{display:none;flex-direction:column;gap:12px;margin:4px 0 16px;padding:14px 0;border-top:1px solid #DFC8B8;border-bottom:1px solid #DFC8B8}' +
    '#cc-aviso.cc-abrir .cc-opcoes{display:flex}' +
    '#cc-aviso label{display:flex;gap:12px;align-items:flex-start;cursor:pointer}' +
    '#cc-aviso input{margin-top:5px;accent-color:#4E3A31;width:18px;height:18px;flex:none}' +
    '#cc-aviso small{display:block;color:#76604F;font-size:13px}' +
    '@media (max-width:600px){#cc-aviso{left:8px;right:8px;bottom:8px;padding:18px}#cc-aviso button{flex:1 1 auto}}';

  var el = null;

  function abrir(personalizar) {
    if (!el) montar();
    var atual = ler();
    el.querySelector('#cc-a').checked = atual ? !!atual.a : false;
    el.querySelector('#cc-m').checked = atual ? !!atual.m : false;
    el.classList.toggle('cc-abrir', !!personalizar);
    el.style.display = 'block';
  }
  function fechar() { if (el) el.style.display = 'none'; }

  function montar() {
    var st = document.createElement('style');
    st.textContent = CSS;
    document.head.appendChild(st);
    el = document.createElement('div');
    el.id = 'cc-aviso';
    el.setAttribute('role', 'dialog');
    el.setAttribute('aria-live', 'polite');
    el.setAttribute('aria-label', 'Preferências de cookies');
    el.innerHTML =
      '<h2>Sua privacidade</h2>' +
      '<p>Usamos cookies para entender como o site é usado e para mostrar nossos conteúdos a quem pode se interessar. ' +
      'Você escolhe. <a href="' + POLITICA + '">Política de privacidade</a></p>' +
      '<div class="cc-opcoes">' +
      '<label><input type="checkbox" checked disabled><span>Essenciais<small>Necessários para o site funcionar. Sempre ativos.</small></span></label>' +
      '<label><input type="checkbox" id="cc-a"><span>Estatística<small>Google Analytics: páginas visitadas e de onde vêm as visitas, sem identificar você.</small></span></label>' +
      '<label><input type="checkbox" id="cc-m"><span>Marketing<small>Meta (Instagram/Facebook) e Google: medir anúncios e mostrar conteúdos relevantes.</small></span></label>' +
      '</div>' +
      '<div class="cc-botoes">' +
      '<button type="button" class="cc-pri" data-cc="aceitar">Aceitar</button>' +
      '<button type="button" class="cc-sec" data-cc="recusar">Recusar</button>' +
      '<button type="button" class="cc-link" data-cc="personalizar">Personalizar</button>' +
      '<button type="button" class="cc-pri" data-cc="salvar" style="display:none">Salvar escolhas</button>' +
      '</div>';
    document.body.appendChild(el);

    function sincronizarBotoes() {
      var aberto = el.classList.contains('cc-abrir');
      el.querySelector('[data-cc="personalizar"]').style.display = aberto ? 'none' : '';
      el.querySelector('[data-cc="salvar"]').style.display = aberto ? '' : 'none';
    }
    el.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-cc]');
      if (!b) return;
      var acao = b.getAttribute('data-cc');
      if (acao === 'aceitar') decidir(true, true);
      else if (acao === 'recusar') decidir(false, false);
      else if (acao === 'personalizar') { el.classList.add('cc-abrir'); sincronizarBotoes(); }
      else if (acao === 'salvar') decidir(el.querySelector('#cc-a').checked, el.querySelector('#cc-m').checked);
    });
    var obs = new MutationObserver(sincronizarBotoes);
    obs.observe(el, { attributes: true, attributeFilter: ['class'] });
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('[data-cookie-prefs]') : null;
    if (!a) return;
    ev.preventDefault();
    abrir(true);
  });

  /* ---------- início ---------- */
  var escolha = ler();
  if (!GA_ID && !PIXEL_ID) {
    /* nenhuma ferramenta configurada ainda: não há o que consentir, o aviso fica oculto */
  } else if (escolha) {
    aplicar(escolha);
  } else {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { abrir(false); });
    else abrir(false);
  }
})();
