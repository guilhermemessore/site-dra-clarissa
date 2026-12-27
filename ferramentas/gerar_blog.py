#!/usr/bin/env python3
"""Gerador do blog da Dra. Clarissa Caramez.

Uso:  python3 gerar_blog.py posts.json PASTA_DO_SITE
Lê posts.json (lista de posts) e (re)escreve, dentro de PASTA_DO_SITE:
  blog/index.html, blog/<slug>.html, blog/blog.css, sitemap.xml e a seção de artigos do llms.txt
Cada post em posts.json:
  {"slug","titulo","descricao","data":"AAAA-MM-DD","categoria","imagem":"clarissa-xxx.jpg",
   "leitura_min", "palavras_chave":[...], "corpo_html", "faq":[{"p","r"}]}
"""
import json, sys, os, re, html, datetime

SITE = "https://www.draclarissacaramez.com"
WHATS = "https://wa.me/5521971431271?text=Ol%C3%A1%2C%20Dra.%20Clarissa%21%20Li%20um%20artigo%20do%20blog%20e%20gostaria%20de%20agendar%20uma%20consulta."
AUTORA = {
    "@type": "Physician", "name": "Dra. Clarissa Caramez",
    "medicalSpecialty": "Dermatology", "url": SITE + "/",
    "identifier": [{"@type": "PropertyValue", "propertyID": "CRM-RJ", "value": "5281757-0"},
                   {"@type": "PropertyValue", "propertyID": "RQE", "value": "21480"}],
    "memberOf": {"@type": "MedicalOrganization", "name": "Sociedade Brasileira de Dermatologia (SBD)"},
    "sameAs": ["https://www.instagram.com/dra.clarissacaramez/"],
}
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]

CSS = """
:root{--bg:#FAF2EA;--bg2:#F2DCCB;--ph:#E8D4C6;--line:#DFC8B8;--ink:#4E3A31;--soft:#76604F;--acc:#8C5B47;--gold:#D6A866}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Jost',sans-serif;font-weight:300;line-height:1.7}
a{color:var(--ink);text-decoration:none}a:hover{color:var(--acc)}
h1,h2,h3{font-family:'Cormorant Garamond',serif;font-weight:400;line-height:1.15;margin:0}
p{margin:0}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px}
.top{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:16px;padding-bottom:16px;flex-wrap:wrap}
.logo{display:flex;flex-direction:column;line-height:1.1}
.logo b{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:26px}
.logo small{font-size:11px;letter-spacing:4px;text-transform:uppercase;color:var(--acc)}
.nav{display:flex;gap:22px;font-size:12.5px;letter-spacing:1px;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;border-radius:999px;background:var(--ink);color:var(--bg)!important;padding:12px 26px;font-size:12.5px;letter-spacing:2px;text-transform:uppercase;transition:transform .3s,box-shadow .3s}
.btn:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(78,58,49,.18)}
.btn.out{background:transparent;color:var(--ink)!important;border:1px solid var(--ink)}
.eyebrow{font-size:12.5px;letter-spacing:4px;text-transform:uppercase;color:var(--acc)}
.selo{display:inline-flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:13px}
.selo{align-self:flex-start}.cta .selo{align-self:center}
.selo strong{font-weight:500}
.hero-blog{padding:80px 0 40px;display:flex;flex-direction:column;gap:18px;max-width:780px}
.hero-blog h1{font-size:clamp(40px,5.5vw,64px)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:28px;padding:24px 0 100px}
.card{background:#fff6f0;border-radius:24px;overflow:hidden;display:flex;flex-direction:column;transition:transform .45s,box-shadow .45s}
.card:hover{transform:translateY(-6px);box-shadow:0 20px 44px rgba(78,58,49,.14)}
.card img{width:100%;height:230px;object-fit:cover;object-position:center 25%}
.card div{padding:26px;display:flex;flex-direction:column;gap:10px}
.card h2{font-size:27px}.card p{font-size:15px;color:var(--soft)}
.meta{font-size:12.5px;letter-spacing:2px;text-transform:uppercase;color:var(--acc)}
article{max-width:760px;margin:0 auto;padding:64px 32px 40px}
article header{display:flex;flex-direction:column;gap:18px;padding-bottom:28px}
article h1{font-size:clamp(36px,5vw,56px)}
.capa{width:100%;height:clamp(260px,45vw,460px);object-fit:cover;object-position:center 25%;border-radius:28px 28px 200px 200px;margin:8px 0 32px}
.corpo{font-size:18px}
.corpo p,.corpo ul,.corpo ol{margin:0 0 20px}
.corpo h2{font-size:34px;margin:40px 0 14px}.corpo h3{font-size:26px;margin:28px 0 10px}
.corpo li{margin-bottom:8px}.corpo strong{font-weight:500}
.corpo ol.referencias{font-size:14px;line-height:1.5;color:#7a6358;padding-left:20px}.corpo ol.referencias li{margin-bottom:6px;overflow-wrap:anywhere}
.destaque{background:var(--bg2);border-radius:22px;padding:24px 28px;margin:28px 0}
.faq{margin:40px 0}.faq details{border-bottom:1px solid var(--line);padding:18px 0}
.faq summary{cursor:pointer;font-family:'Cormorant Garamond',serif;font-size:23px;list-style:none}
.faq summary::after{content:'+';float:right;color:var(--acc)}.faq details[open] summary::after{content:'–'}
.faq details p{padding-top:10px;font-size:17px}
.autora{display:flex;gap:22px;align-items:center;flex-wrap:wrap;background:#6B3F31;color:var(--bg);border-radius:28px;padding:30px;margin:48px 0 24px}
.autora img{width:110px;height:110px;border-radius:50%;object-fit:cover;object-position:center 20%}
.autora div{flex:1 1 300px;display:flex;flex-direction:column;gap:6px}
.autora h3{font-size:28px;color:#fff6f0}.autora .tag{color:var(--gold);font-size:12.5px;letter-spacing:3px;text-transform:uppercase}
.autora p{font-size:15px;color:#F4E8E0}
.aviso{font-size:13.5px;color:var(--soft);border-top:1px solid var(--line);padding-top:16px}
.cta{background:#E8C3A6;padding:72px 0;text-align:center}
.cta .wrap{display:flex;flex-direction:column;align-items:center;gap:18px}
.cta h2{font-size:clamp(32px,4vw,46px);max-width:760px}
.rel{padding:56px 0 80px}
footer{background:var(--ink);color:#F4E8E0;padding:44px 0;font-size:14px}
footer .wrap{display:flex;flex-wrap:wrap;gap:24px;justify-content:space-between}
footer a{color:#F4E8E0}
.zap{position:fixed;right:22px;bottom:22px;z-index:20;width:60px;height:60px;border-radius:50%;background:var(--ink);display:flex;align-items:center;justify-content:center;box-shadow:0 10px 28px rgba(78,58,49,.3)}
@keyframes rise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}
@media (max-width:900px){.nav{display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
          '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400'
          '&amp;family=Jost:wght@300;400;500&amp;display=swap" rel="stylesheet">')

SELO = ('<span class="selo"><strong>Especialista em Dermatologia · RQE 21480</strong>'
        '<span>·</span><span>Membro Titular da SBD</span></span>')

ZAP = (f'<a class="zap" href="{WHATS}" aria-label="Falar com a Dra. Clarissa no WhatsApp" target="_blank" rel="noopener">'
       '<svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#F8F0EA" stroke-width="1.6">'
       '<path d="M4 20l1.3-3.8A8 8 0 1 1 8 19.2z"></path>'
       '<path d="M9 9.5c.3 1.8 1.7 3.6 3.6 4.4l1.2-1.1 1.7.8-.3 1.6c-3 .3-6.6-3-6.9-6l1.5-.4.8 1.6z"></path></svg></a>')


def e(t):
    return html.escape(t, quote=True)


def data_br(d):
    y, m, dd = map(int, d.split("-"))
    return f"{dd} de {MESES[m-1]} de {y}"


W_RODAPE='https://wa.me/5521971431271?text=Ol%C3%A1%2C%20Dra.%20Clarissa%21%20Vim%20pelo%20site%20e%20gostaria%20de%20agendar%20uma%20consulta.'
def footer(prefix, ano='2026'):
    eb='font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#D49A72;padding-bottom:14px;margin-bottom:16px;border-bottom:1px solid #6E5448'
    col='display:flex;flex-direction:column;gap:6px;font-size:15px;line-height:1.6'
    return f'''<footer id="contato" style="background:#4E3A31;color:#F4E8E0;padding:0;font-size:15px">
<div style="max-width:1200px;margin:0 auto;padding:72px 32px 0">
<div style="display:flex;align-items:center;gap:20px;padding-bottom:48px">
<img src="{prefix}img/logo-c.png" alt="Logo Dra. Clarissa Caramez" width="64" height="64" style="width:64px;height:64px;border-radius:50%;flex-shrink:0">
<div style="display:flex;flex-direction:column;gap:4px">
<span style="font-family:'Cormorant Garamond',serif;font-size:32px;line-height:1.1;color:#FAF2EA">Clarissa Caramez</span>
<span style="font-size:11px;letter-spacing:4px;text-transform:uppercase;color:#D49A72">Dermatologia</span>
</div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:40px 56px">
<div style="{col}">
<span style="{eb}">Responsável técnica</span>
<span>Dra. Clarissa Caramez</span>
<span>CRM-RJ 5281757-0 · RQE 21480</span>
<span>Membro Titular da Sociedade Brasileira de Dermatologia</span>
</div>
<div style="{col}">
<span style="{eb}">Rio de Janeiro</span>
<span>Clínica Anima · LEAD Américas</span>
<span>Av. das Américas, 2480, Bl. 3, sala 244</span>
<span>Barra da Tijuca</span>
<a href="{W_RODAPE}" style="color:#F4E8E0" target="_blank" rel="noopener">(21) 97143-1271</a>
</div>
<div style="{col}">
<span style="{eb}">São José dos Campos</span>
<span>Em breve</span>
<span>A partir de fevereiro de 2027</span>
</div>
</div>
</div>
<div style="max-width:1136px;margin:56px auto 0;padding:24px 0 40px;width:calc(100% - 64px);border-top:1px solid #6E5448;display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 24px;font-size:13px;color:#DCC8BA">
<span>© {ano} Dra. Clarissa Caramez. Todos os direitos reservados.</span>
<span style="display:flex;flex-wrap:wrap;gap:24px"><a href="https://www.instagram.com/dra.clarissacaramez/" style="color:#DCC8BA" target="_blank" rel="noopener">Instagram @dra.clarissacaramez</a><a href="{prefix}politica-de-privacidade.html" style="color:#DCC8BA">Política de privacidade</a><a href="#" data-cookie-prefs style="color:#DCC8BA">Preferências de cookies</a></span>
</div>
</footer>'''

def topo(prefix):
    return f'''<header class="top"><div class="wrap">
<a class="logo" href="{prefix}" style="flex-direction:row;align-items:center;gap:12px"><img src="{prefix}img/logo-c.png" alt="" width="46" height="46" style="border-radius:50%"><span style="display:flex;flex-direction:column"><b>Clarissa Caramez</b><small style="letter-spacing:2px">Dermatologista Especialista pela SBD</small></span></a>
<nav class="nav" aria-label="Menu"><a href="{prefix}#sobre">A médica</a><a href="{prefix}#dermatologia">Dermatologia</a><a href="{prefix}#metodo">Método Essência®</a><a href="{prefix}blog/">Blog</a><a href="{prefix}#agendar">Onde atendo</a></nav>
</div></header>'''


def rodape(prefix):
    ano = str(__import__('datetime').date.today().year)
    RODAPE_HTML = footer(prefix, ano)
    ano = datetime.date.today().year
    return f'''<section class="cta"><div class="wrap">
<span class="eyebrow">Rio de Janeiro · São José dos Campos a partir de fev/2027</span>
<h2>Sua pele merece o olhar de uma especialista</h2>
{SELO}
<a class="btn" href="{WHATS}" target="_blank" rel="noopener">Agendar pelo WhatsApp</a>
</div></section>
{RODAPE_HTML}{ZAP}'''


def head(titulo, descricao, url, imagem, extra_ld, prefix, tipo="article"):
    return f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descricao)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo}"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(descricao)}">
<meta property="og:image" content="{SITE}/img/{imagem}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="Dra. Clarissa Caramez — Dermatologista">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(titulo)}"><meta name="twitter:description" content="{e(descricao)}"><meta name="twitter:image" content="{SITE}/img/{imagem}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="Dra. Clarissa Caramez">
<meta name="theme-color" content="#FAF2EA">
<link rel="icon" href="{prefix}favicon-48.png" type="image/png"><link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
{FONTES}
<link rel="stylesheet" href="{prefix}blog/blog.css">
<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>
<script src="/js/consent.js?v=4"></script>
</head><body>'''


PAGINA_SJC = "../dermatologista-sao-jose-dos-campos/"

# Bloco fixo no fim de todo post: leva o leitor (e o Google) às páginas de serviço.
CONHECA = f'''<aside class="destaque">
<p style="margin:0 0 10px"><strong>Para continuar o cuidado</strong></p>
<p style="margin:0 0 8px"><a href="{PAGINA_SJC}" style="text-decoration:underline">Dermatologista em São José dos Campos</a>: atendimento a partir de fevereiro de 2027, com lista de espera aberta.</p>
<p style="margin:0"><a href="../analise-facial/" style="text-decoration:underline">Análise facial com dermatologista (Método Essência®)</a>: online, de qualquer cidade, ou presencial no Rio de Janeiro.</p>
</aside>'''


def corrigir_links(corpo, slugs, origem):
    """Garante links internos válidos: põe o .html que faltar nos links entre posts,
    manda a "lista de espera" para a página de São José dos Campos e para a geração
    se algum link apontar para um post que não existe."""
    def troca(m):
        href, texto = m.group(2), m.group(4)
        if re.match(r"(https?:|mailto:|tel:|#|\.\./|\./|/)", href):
            if href == "../#agendar" and "lista de espera" in texto:
                href = PAGINA_SJC
        else:
            slug, _, ancora = href.partition("#")
            slug = slug.removesuffix(".html")
            if slug not in slugs:
                raise SystemExit(f"Link quebrado em {origem}: {href} (não existe post com esse slug)")
            href = f"{slug}.html" + (f"#{ancora}" if ancora else "")
        return m.group(1) + href + m.group(3) + texto + "</a>"
    return re.sub(r'(<a\b[^>]*?href=")([^"]*)("[^>]*>)(.*?)</a>', troca, corpo, flags=re.S)


def pagina_post(p, todos):
    url = f"{SITE}/blog/{p['slug']}.html"
    ld = [{
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p["titulo"], "description": p["descricao"], "image": {"@type": "ImageObject", "url": f"{SITE}/img/{p['imagem']}", "width": 1464, "height": 823},
        "datePublished": p["data"], "dateModified": p.get("atualizado", p["data"]),
        "inLanguage": "pt-BR", "mainEntityOfPage": url, "keywords": ", ".join(p.get("palavras_chave", [])),
        "author": AUTORA, "publisher": AUTORA, "reviewedBy": AUTORA, "about": p["categoria"], "audience": {"@type": "PeopleAudience", "geographicArea": ["São José dos Campos", "Vale do Paraíba", "Rio de Janeiro"]},
    }]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": p["titulo"], "item": url}]})
    if p.get("faq"):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["p"], "acceptedAnswer": {"@type": "Answer", "text": f["r"]}}
            for f in p["faq"]]})
    faq = ""
    if p.get("faq"):
        faq = '<section class="faq"><h2 style="font-size:34px;margin-bottom:8px">Perguntas frequentes</h2>' + "".join(
            f'<details><summary>{e(f["p"])}</summary><p>{e(f["r"])}</p></details>' for f in p["faq"]) + "</section>"
    outros = [o for o in todos if o["slug"] != p["slug"]][:3]
    rel = ""
    if outros:
        rel = '<section class="rel"><div class="wrap"><span class="eyebrow">Continue lendo</span><div class="grid" style="padding-bottom:0">' + "".join(card(o, "") for o in outros) + "</div></div></section>"
    return head(f"{p['titulo']} | Dra. Clarissa Caramez, dermatologista", p["descricao"], url, p["imagem"], ld, "../") + topo("../") + f'''
<main><article>
<header class="rise">
<a class="meta" href="./">← Blog · {e(p["categoria"])}</a>
<h1>{e(p["titulo"])}</h1>
<p style="font-size:19px;color:var(--soft)">{e(p["descricao"])}</p>
<p class="meta">Por Dra. Clarissa Caramez · {data_br(p["data"])} · {p.get("leitura_min", 5)} min de leitura</p>
{SELO}
</header>
<img class="capa" src="../img/{p["imagem"]}" alt="{e(p.get("imagem_alt","Dra. Clarissa Caramez, dermatologista"))}" width="1464" height="823" fetchpriority="high">
<div class="corpo">{corrigir_links(p["corpo_html"], {o["slug"] for o in todos}, p["slug"])}</div>
{faq}
{CONHECA}
<aside class="autora">
<img src="../img/clarissa-retrato.jpg" alt="Dra. Clarissa Caramez" loading="lazy">
<div><span class="tag">Quem escreve</span><h3>Dra. Clarissa Caramez</h3>
<p><strong>Médica dermatologista com título de especialista (RQE 21480)</strong> e <strong>Membro Titular da Sociedade Brasileira de Dermatologia (SBD)</strong>. CRM-RJ 5281757-0. Há mais de 15 anos cuida da saúde da pele, dos cabelos e das unhas — da prevenção do câncer de pele à estética com naturalidade.</p></div>
</aside>
<p class="aviso">Conteúdo informativo, escrito por médica dermatologista. Não substitui a consulta: cada pele precisa de avaliação individual.</p>
</article></main>{rel}''' + rodape("../") + "</body></html>\n"


def card(p, prefix):
    return f'''<a class="card" href="{prefix}{p["slug"]}.html"><img src="../img/{p["imagem"]}" alt="{e(p.get("imagem_alt",""))}" loading="lazy" decoding="async" width="1464" height="823"><div>
<span class="meta">{e(p["categoria"])} · {p.get("leitura_min", 5)} min</span><h2>{e(p["titulo"])}</h2><p>{e(p["descricao"])}</p></div></a>'''


def pagina_indice(posts):
    url = f"{SITE}/blog/"
    desc = ("Blog da Dra. Clarissa Caramez, dermatologista (RQE 21480, Membro Titular da SBD): saúde da pele, "
            "câncer de pele, manchas, acne, cabelos e envelhecer bem — para quem vive em São José dos Campos, "
            "no Vale do Paraíba e no Rio de Janeiro.")
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Blog da Dra. Clarissa Caramez",
          "url": url, "description": desc, "inLanguage": "pt-BR", "author": AUTORA,
          "blogPost": [{"@type": "BlogPosting", "headline": p["titulo"], "url": f"{SITE}/blog/{p['slug']}.html",
                        "datePublished": p["data"]} for p in posts]}
    return head("Blog de Dermatologia | Dra. Clarissa Caramez — São José dos Campos e Vale do Paraíba", desc, url,
                "clarissa-janela.jpg", ld, "../", "website") + topo("../") + f'''
<main class="wrap">
<section class="hero-blog rise">
<span class="eyebrow">Blog · Pele, saúde e identidade</span>
<h1>Dermatologia explicada por uma especialista</h1>
<p style="font-size:19px;color:var(--soft)">Conteúdo para quem vive em São José dos Campos, Taubaté, Jacareí e em todo o Vale do Paraíba — e também no Rio de Janeiro. Informação clara sobre doenças da pele, prevenção e cuidados com naturalidade.</p>
{SELO}
</section>
<section class="grid">{"".join(card(p, "") for p in posts)}</section>
</main>''' + rodape("../") + "</body></html>\n"


# Páginas fixas geradas por gerar_paginas.py: (pasta, data da última mudança, imagem principal)
PAGINAS = [
    ("dermatologista-sao-jose-dos-campos", "2026-12-06", "clarissa-janela.jpg"),
    ("analise-facial", "2026-12-09", "clarissa-notebook.jpg"),
    ("dermatologista-barra-da-tijuca", "2026-12-06", "clarissa-mesa.jpg"),
    ("dermatologista-rio-de-janeiro", "2026-12-06", "clarissa-sorriso-mesa.jpg"),
    ("leitura-facial", "2026-12-09", "clarissa-olhar.jpg"),
]


def sitemap(posts):
    hoje = datetime.date.today().isoformat()
    urls = [(f"{SITE}/", hoje), (f"{SITE}/blog/", posts[0]["data"] if posts else hoje)]
    urls += [(f"{SITE}/{slug}/", data) for slug, data, _ in PAGINAS]
    urls += [(f"{SITE}/blog/{p['slug']}.html", p.get("atualizado", p["data"])) for p in posts]
    imgs = {f"{SITE}/": "clarissa-janela.jpg"}
    imgs.update({f"{SITE}/{slug}/": img for slug, _, img in PAGINAS})
    imgs.update({f"{SITE}/blog/{p['slug']}.html": p["imagem"] for p in posts})
    def linha(u, d):
        im = f"<image:image><image:loc>{SITE}/img/{imgs[u]}</image:loc></image:image>" if u in imgs else ""
        return f"  <url><loc>{u}</loc><lastmod>{d}</lastmod>{im}</url>"
    linhas = "\n".join(linha(u, d) for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{linhas}\n</urlset>\n'


def llms(raiz, posts):
    """Reescreve só a seção '## Artigos do blog' do llms.txt, mantendo o resto do arquivo."""
    caminho = os.path.join(raiz, "llms.txt")
    if not os.path.exists(caminho):
        return
    texto = open(caminho, encoding="utf-8").read()
    marca = "## Artigos do blog"
    base = texto.split(marca)[0].rstrip() + "\n\n"
    itens = "\n".join(f"- [{p['titulo']}]({SITE}/blog/{p['slug']}.html): {p['descricao']}" for p in posts)
    open(caminho, "w", encoding="utf-8").write(base + marca + "\n" + itens + "\n")


def main():
    posts = json.load(open(sys.argv[1], encoding="utf-8"))
    raiz = sys.argv[2]
    posts.sort(key=lambda p: p["data"], reverse=True)
    os.makedirs(os.path.join(raiz, "blog"), exist_ok=True)
    open(os.path.join(raiz, "blog", "blog.css"), "w", encoding="utf-8").write(CSS.strip() + "\n")
    for p in posts:
        open(os.path.join(raiz, "blog", p["slug"] + ".html"), "w", encoding="utf-8").write(pagina_post(p, posts))
    open(os.path.join(raiz, "blog", "index.html"), "w", encoding="utf-8").write(pagina_indice(posts))
    open(os.path.join(raiz, "sitemap.xml"), "w", encoding="utf-8").write(sitemap(posts))
    llms(raiz, posts)
    print(f"{len(posts)} posts gerados em {raiz}/blog")


if __name__ == "__main__":
    main()
