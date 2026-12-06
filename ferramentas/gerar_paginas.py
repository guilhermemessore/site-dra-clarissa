#!/usr/bin/env python3
"""Páginas fixas do site (fora do blog), no mesmo visual do blog.

Uso:  python3 ferramentas/gerar_paginas.py site
Gera:
  site/dermatologista-sao-jose-dos-campos/index.html
  site/analise-facial/index.html
Para mudar um texto, edite aqui e rode de novo. O sitemap é montado pelo gerar_blog.py (lista PAGINAS).
"""
import os, sys, json, datetime
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_blog as gb

SITE = gb.SITE
MEDICA = {"@id": SITE + "/#medica"}


def whats(texto):
    return "https://wa.me/5521971431271?text=" + quote(texto, safe="")


def zap(link):
    return gb.ZAP.replace(gb.WHATS, link)


def cta(link, chamada, botao):
    return f'''<section class="cta"><div class="wrap">
<span class="eyebrow">Rio de Janeiro · São José dos Campos a partir de fev/2027 · Online</span>
<h2>{chamada}</h2>
{gb.SELO}
<a class="btn" href="{link}" target="_blank" rel="noopener">{botao}</a>
</div></section>'''


def faq_html(faq):
    return ('<section class="faq"><h2 style="font-size:34px;margin-bottom:8px">Perguntas frequentes</h2>'
            + "".join(f'<details><summary>{gb.e(p)}</summary><p>{gb.e(r)}</p></details>' for p, r in faq)
            + "</section>")


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in faq]}


def breadcrumb(nome, url):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": nome, "item": url}]}


AUTORA_BOX = '''<aside class="autora">
<img src="../img/clarissa-retrato.jpg" alt="Dra. Clarissa Caramez" loading="lazy">
<div><span class="tag">Quem atende</span><h3>Dra. Clarissa Caramez</h3>
<p><strong>Médica dermatologista com título de especialista (RQE 21480)</strong> e <strong>Membro Titular da Sociedade Brasileira de Dermatologia (SBD)</strong>. CRM-RJ 5281757-0. Há mais de 15 anos cuida da saúde da pele, dos cabelos e das unhas, da prevenção do câncer de pele à estética com naturalidade.</p></div>
</aside>'''


def pagina(slug, titulo, descricao, h1, eyebrow, intro, imagem, alt, corpo, faq, ld_extra, wa, chamada, botao, nome_breadcrumb):
    url = f"{SITE}/{slug}/"
    ld = [ld_extra, breadcrumb(nome_breadcrumb, url), faq_ld(faq)]
    return (gb.head(titulo, descricao, url, imagem, ld, "../", "website") + gb.topo("../") + f'''
<main><article>
<header class="rise">
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p style="font-size:19px;color:var(--soft)">{intro}</p>
{gb.SELO}
</header>
<img class="capa" src="../img/{imagem}" alt="{gb.e(alt)}" width="935" height="1400" fetchpriority="high">
<div class="corpo">{corpo}</div>
{faq_html(faq)}
{AUTORA_BOX}
<p class="aviso">As informações desta página não substituem a consulta. Cada pele precisa de avaliação individual.</p>
</article></main>
{cta(wa, chamada, botao)}
{gb.footer("../", str(datetime.date.today().year))}{zap(wa)}</body></html>
''')


# ---------------------------------------------------------------- São José dos Campos
WA_SJC = whats("Olá, Dra. Clarissa! Vim pela página de São José dos Campos e gostaria de entrar na lista de espera.")

SJC_FAQ = [
    ("Quando a Dra. Clarissa começa a atender em São José dos Campos?",
     "A partir de fevereiro de 2027, na região do Jardim Aquarius. Quem entra na lista de espera pelo WhatsApp é avisada primeiro quando a agenda abrir."),
    ("Qual vai ser o endereço em São José dos Campos?",
     "O consultório fica na região do Jardim Aquarius. O endereço completo será publicado aqui e no Google assim que a agenda de São José dos Campos abrir."),
    ("Posso me consultar antes de fevereiro?",
     "Sim. A Dra. Clarissa atende no Rio de Janeiro, na Barra da Tijuca. A análise facial do Método Essência® também pode ser feita online, de qualquer cidade."),
    ("Ela atende moradores de Jacareí, Taubaté e outras cidades do Vale?",
     "Sim. O consultório no Jardim Aquarius tem fácil acesso para quem vem de Jacareí, Caçapava, Taubaté e de todo o Vale do Paraíba."),
    ("Como saber se um dermatologista tem título de especialista?",
     "Procure o nome do médico na busca de médicos do Conselho Federal de Medicina (portal.cfm.org.br). Quem tem título de especialista aparece com o RQE em Dermatologia. O RQE da Dra. Clarissa é 21480."),
    ("A Dra. Clarissa atende crianças?",
     "Sim. Ela atende todas as idades: crianças, adolescentes, adultos, idosos, gestantes e mulheres na menopausa."),
]

SJC_CORPO = f'''
<p>A Dra. Clarissa Caramez é médica dermatologista com <strong>título de especialista pela Sociedade Brasileira de Dermatologia (RQE 21480)</strong> e Membro Titular da SBD. Há mais de 15 anos cuida da pele de pacientes e de famílias inteiras no Rio de Janeiro e, <strong>a partir de fevereiro de 2027, passa a atender também em São José dos Campos</strong>, na região do Jardim Aquarius.</p>

<div class="destaque"><p><strong>Lista de espera aberta.</strong> A agenda de São José dos Campos abre em fevereiro de 2027. Quem entra na lista pelo WhatsApp é avisada primeiro. <a href="{WA_SJC}" target="_blank" rel="noopener" style="color:var(--acc);border-bottom:1px solid var(--acc)">Quero entrar na lista de espera</a></p></div>

<h2>Dermatologia completa, da saúde da pele à estética</h2>
<p>Uma só especialista para a pele inteira, com diagnóstico, tratamento e acompanhamento:</p>
<ul>
<li><strong>Dermatologia clínica:</strong> acne, rosácea, dermatite atópica e seborreica, psoríase, vitiligo, melasma e manchas, micoses, urticária e verrugas.</li>
<li><strong>Câncer de pele e pintas:</strong> check-up completo da pele, dermatoscopia e acompanhamento de pintas. No Vale do Paraíba, o sol forte o ano todo torna esse cuidado ainda mais importante.</li>
<li><strong>Cirurgia dermatológica:</strong> biópsias e remoção de pintas, cistos e lesões no consultório.</li>
<li><strong>Cabelos e unhas:</strong> queda de cabelo, alopecias, couro cabeludo e doenças das unhas.</li>
<li><strong>Estética e envelhecer bem:</strong> toxina botulínica, preenchimento com ácido hialurônico, skinboosters, bioestimuladores de colágeno e tratamento de manchas e cicatrizes, sempre com naturalidade.</li>
<li><strong>Pele da família:</strong> crianças, adolescentes, adultos, idosos, gestação e menopausa.</li>
</ul>

<h2>Por que procurar uma dermatologista com título de especialista</h2>
<p>Qualquer médico pode atender queixas de pele, mas só quem tem <strong>título de especialista em Dermatologia</strong> passou pela formação e pela prova da Sociedade Brasileira de Dermatologia. Esse título aparece como <strong>RQE</strong> no cadastro do Conselho Federal de Medicina. Antes de marcar uma consulta ou um procedimento estético, vale conferir: a busca é rápida no portal do CFM.</p>

<h2>Método Essência®: análise facial com dermatologista</h2>
<p>Além da consulta dermatológica, a Dra. Clarissa oferece o <a href="../analise-facial/" style="color:var(--acc);border-bottom:1px solid var(--acc)">Método Essência®</a>, uma leitura facial em 10 dimensões que termina em um plano personalizado para rejuvenescer sem deixar de ser você. A análise já pode ser feita online, de São José dos Campos ou de qualquer cidade, antes mesmo da abertura do consultório.</p>

<h2>Como é a consulta</h2>
<ul>
<li><strong>Sem pressa:</strong> tempo para ouvir sua história, suas queixas e sua rotina.</li>
<li><strong>A pele por inteiro:</strong> exame do couro cabeludo aos pés, inclusive das pintas que você nem lembrou de mostrar.</li>
<li><strong>Sem pressão:</strong> cada indicação é explicada, e você decide no seu tempo.</li>
</ul>

<h2>Para quem mora no Vale do Paraíba</h2>
<p>O consultório fica no Jardim Aquarius, com acesso fácil para quem vem de Jacareí, Caçapava, Taubaté e do restante do Vale. Enquanto a agenda não abre, os artigos do blog trazem cuidados pensados para o clima da região:</p>
<ul>
<li><a href="../blog/protetor-solar-no-vale-do-paraiba-como-proteger-a-pele.html" style="color:var(--acc)">Sol no Vale do Paraíba: como proteger a pele no dia a dia</a></li>
<li><a href="../blog/pintas-quando-se-preocupar-regra-abcde-dezembro-laranja.html" style="color:var(--acc)">Pintas: quando se preocupar? A regra do ABCDE</a></li>
<li><a href="../blog/carnaval-no-vale-do-paraiba-sol-glitter-maquiagem-sem-irritar-a-pele.html" style="color:var(--acc)">Carnaval no Vale do Paraíba: sol, glitter e maquiagem sem irritar a pele</a></li>
<li><a href="../blog/quando-procurar-um-dermatologista-sinais.html" style="color:var(--acc)">Quando procurar um dermatologista? 8 sinais</a></li>
</ul>
'''

SJC_LD = {
    "@context": "https://schema.org", "@type": "WebPage",
    "@id": SITE + "/dermatologista-sao-jose-dos-campos/#pagina",
    "url": SITE + "/dermatologista-sao-jose-dos-campos/",
    "name": "Dermatologista em São José dos Campos — Dra. Clarissa Caramez",
    "inLanguage": "pt-BR", "isPartOf": {"@id": SITE + "/#site"},
    "about": MEDICA, "mainEntity": MEDICA,
    "spatialCoverage": [{"@type": "City", "name": "São José dos Campos"}, {"@type": "AdministrativeArea", "name": "Vale do Paraíba"}],
}

# ---------------------------------------------------------------- Análise facial
WA_ANALISE = whats("Olá, Dra. Clarissa! Vim pela página do Método Essência e gostaria de saber mais sobre a análise facial.")

ANALISE_FAQ = [
    ("A análise facial vai mudar o meu rosto?",
     "Não. O objetivo é o oposto: entender e preservar os traços que fazem você ser quem é, e indicar cuidados que valorizem o seu rosto com naturalidade."),
    ("Qual a diferença para uma consulta dermatológica comum?",
     "Além da avaliação da pele, o Método Essência® inclui a leitura da face em 10 dimensões, como proporções, terços e pontos de expressão, e termina com um relatório e um plano personalizado de cuidado."),
    ("Leitura facial é o mesmo que visagismo?",
     "Vai além. A leitura facial considera as estruturas profundas da face, as expressões e o envelhecimento e, nas mãos de uma dermatologista, se transforma em um plano de cuidado para a sua pele."),
    ("Posso fazer a análise facial online?",
     "Sim. Os três encontros podem ser online, de qualquer cidade. Também é possível fazer presencialmente no Rio de Janeiro e, a partir de fevereiro de 2027, em São José dos Campos."),
    ("Preciso fazer algum procedimento depois?",
     "Não. Você sai com o relatório e o plano de skincare. Se um dia decidir fazer algum procedimento, ele será indicado para preservar a sua essência, e a decisão é sempre sua."),
    ("Como faço para agendar?",
     "Pelo WhatsApp. A equipe explica as etapas e combina com você o melhor formato e horário."),
]

DIMENSOES = ["Proporções e harmonia", "Camadas profundas da face", "Formato do rosto", "Olhos, nariz, boca e queixo",
             "Traços e comportamento", "Perfil facial", "Traços femininos e masculinos", "Assimetrias",
             "O sorriso em movimento", "Como a face envelhece"]

ANALISE_CORPO = f'''
<p>A primeira impressão se forma em uma fração de segundo, e é o rosto que fala primeiro. O <strong>Método Essência®</strong> é a consulta de análise facial da Dra. Clarissa Caramez: une o olhar da dermatologista à leitura da face para entender o que o seu rosto comunica e construir um plano de cuidado que <strong>preserve a sua identidade, em vez de transformá-la</strong>.</p>

<div class="destaque"><p>Às vezes um único traço chama mais atenção do que deveria e ofusca o resto. É o que chamamos de <strong>ruído de imagem</strong>, e ele pode ser suavizado com sutileza, sem apagar quem você é.</p></div>

<h2>O que é analisado: as 10 dimensões da leitura facial</h2>
<ol>{"".join(f"<li>{d}</li>" for d in DIMENSOES)}</ol>
<p>A partir dessa leitura, medimos as proporções e os terços da face e identificamos o ponto de maior expressão do seu rosto, aquilo que mais conta quem você é.</p>

<h2>Como funciona</h2>
<p>Você é mais do que um rosto: é comportamento, hábitos, estilo de vida e temperamento. Por isso a análise olha também para a sua rotina de cuidados com a pele.</p>
<ul>
<li><strong>Antes:</strong> você preenche um formulário e envia fotos do rosto e do corpo em três posições: frente, lado direito e lado esquerdo.</li>
<li><strong>Os encontros:</strong> três encontros individuais de 1 hora, só você e a Dra. Clarissa, para escutar sua história e analisar a sua face.</li>
<li><strong>A entrega:</strong> um relatório com a sua análise facial e um plano de skincare personalizado. Cada procedimento futuro passa a ser direcionado para preservar a sua essência.</li>
</ul>

<h2>As cinco etapas do método</h2>
<ul>
<li><strong>Observar:</strong> escuta atenta da sua história, rotina e momento de vida.</li>
<li><strong>Compreender:</strong> leitura da face, das proporções e do que torna seu rosto único.</li>
<li><strong>Preservar:</strong> definir o que deve ser mantido, os traços que contam quem você é.</li>
<li><strong>Revelar:</strong> um plano personalizado para valorizar o seu melhor, com naturalidade.</li>
<li><strong>Permanecer:</strong> acompanhamento para envelhecer bem, com constância e segurança.</li>
</ul>

<h2>Para quem é</h2>
<p>Para a mulher que quer atravessar cada fase sem perder a própria essência: quem está pensando no primeiro procedimento estético e quer começar com segurança, quem já fez procedimentos e não se reconhece mais no espelho, ou quem simplesmente quer entender o próprio rosto e cuidar dele com intenção.</p>

<h2>Por que fazer com uma dermatologista</h2>
<p>A leitura facial ganha outro peso quando é feita por uma médica especialista em pele. A Dra. Clarissa tem <strong>título de especialista em Dermatologia (RQE 21480)</strong> e é Membro Titular da SBD. Ela avalia, junto com a face, a saúde e a qualidade da pele, e só indica o que faz sentido para você.</p>

<h2>Onde fazer</h2>
<p><strong>Online</strong>, de qualquer cidade. <strong>Presencial</strong> no Rio de Janeiro, na Clínica Anima, Barra da Tijuca, e <a href="../dermatologista-sao-jose-dos-campos/" style="color:var(--acc);border-bottom:1px solid var(--acc)">em São José dos Campos a partir de fevereiro de 2027</a>.</p>
'''

ANALISE_LD = {
    "@context": "https://schema.org", "@type": "MedicalProcedure",
    "@id": SITE + "/analise-facial/#metodo-essencia",
    "name": "Análise facial — Método Essência®",
    "alternateName": ["Leitura facial com dermatologista", "Análise facial dermatológica"],
    "url": SITE + "/analise-facial/",
    "description": "Consulta de análise facial com dermatologista: leitura da face em 10 dimensões, medida de proporções e terços, relatório e plano de skincare personalizado para rejuvenescer preservando a identidade. Presencial ou online.",
    "procedureType": "https://schema.org/NoninvasiveProcedure",
    "howPerformed": "Formulário e fotos em três posições, três encontros individuais de 1 hora e entrega de relatório com plano personalizado.",
    "relevantSpecialty": "Dermatology",
    "provider": MEDICA,
}


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "site"
    paginas = {
        "dermatologista-sao-jose-dos-campos": pagina(
            "dermatologista-sao-jose-dos-campos",
            "Dermatologista em São José dos Campos | Dra. Clarissa Caramez (RQE 21480)",
            "Dra. Clarissa Caramez, dermatologista com título de especialista (RQE 21480) e Membro Titular da SBD, atende em São José dos Campos a partir de fevereiro de 2027, no Jardim Aquarius. Entre na lista de espera.",
            "Dermatologista em São José dos Campos",
            "São José dos Campos · Vale do Paraíba",
            "Dermatologia completa com título de especialista: doenças da pele, câncer de pele e pintas, cabelos, unhas e estética com naturalidade. No Jardim Aquarius a partir de fevereiro de 2027.",
            "clarissa-janela.jpg", "Dra. Clarissa Caramez, dermatologista, sorrindo em seu consultório",
            SJC_CORPO, SJC_FAQ, SJC_LD, WA_SJC,
            "Seja avisada quando a agenda de São José dos Campos abrir", "Entrar na lista de espera",
            "Dermatologista em São José dos Campos"),
        "analise-facial": pagina(
            "analise-facial",
            "Análise Facial com Dermatologista | Método Essência® — Dra. Clarissa Caramez",
            "Análise facial com dermatologista especialista (RQE 21480): leitura da face em 10 dimensões, relatório e plano personalizado para rejuvenescer sem deixar de ser você. Online, no Rio e em São José dos Campos.",
            "Análise facial: rejuvenescer sem deixar de ser você",
            "Leitura facial · Método Essência®",
            "Uma consulta que une o olhar da dermatologista à leitura da face em 10 dimensões para cuidar do seu rosto com intenção, preservando a sua identidade.",
            "clarissa-notebook.jpg", "Dra. Clarissa Caramez preparando o relatório da análise facial",
            ANALISE_CORPO, ANALISE_FAQ, ANALISE_LD, WA_ANALISE,
            "Conheça o seu rosto antes de mudar qualquer coisa nele", "Quero fazer minha análise",
            "Análise facial — Método Essência®"),
    }
    for slug, conteudo in paginas.items():
        os.makedirs(os.path.join(raiz, slug), exist_ok=True)
        open(os.path.join(raiz, slug, "index.html"), "w", encoding="utf-8").write(conteudo)
    print(f"{len(paginas)} páginas geradas em {raiz}/")


if __name__ == "__main__":
    main()
