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
    ("Quanto custa o Método Essência®?",
     "O investimento é informado pelo WhatsApp, junto com as datas disponíveis e o formato (online ou presencial). Os três encontros, o relatório e o plano de skincare estão incluídos."),
    ("Como faço para agendar?",
     "Pelo WhatsApp. A equipe explica as etapas e combina com você o melhor formato e horário."),
]

DIMENSOES = ["Proporções e harmonia", "Camadas profundas da face", "Formato do rosto", "Olhos, nariz, boca e queixo",
             "Traços e comportamento", "Perfil facial", "Traços femininos e masculinos", "Assimetrias",
             "O sorriso em movimento", "Como a face envelhece"]

MAPS_AVALIACOES = "https://www.google.com/maps/place/?q=place_id:ChIJAaA36D_amwARS6eO77fLBK0"

# Trechos reais de avaliações públicas (Google e Doctoralia), os mesmos da home.
DEPOIMENTOS_LISTA = [
    ("Ela é muito atenciosa, acolhedora e enxerga nossa beleza e nos faz nos enxergamos e valorizamos cada traço! "
     "Uma consulta diferenciada pois acaba sendo terapêutica.", "Avaliação no Google"),
    ("Mãos leves que nos deixam mais bonitas de forma suave e, o mais importante, sem exageros! "
     "Que sorte a minha ter você como dermato para me ajudar a envelhecer bem!", "Avaliação no Google"),
    ("Atendimento impecável, atenciosa, explica com muita clareza e os resultados foram maravilhosos. "
     "O mais importante é que ficou natural.", "Consulta verificada no Doctoralia"),
]
DEPOIMENTOS = ('<div style="display:grid;gap:16px;margin:8px 0 16px">' + "".join(
    f'<figure style="margin:0;background:var(--bg2);border-radius:22px;padding:24px 28px">'
    f'<blockquote style="margin:0 0 10px;font-family:\'Cormorant Garamond\',serif;font-size:22px;line-height:1.35">“{gb.e(t)}”</blockquote>'
    f'<figcaption style="font-size:13px;letter-spacing:1px;color:var(--soft)">Paciente · {f}</figcaption></figure>'
    for t, f in DEPOIMENTOS_LISTA) + '</div>')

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

<h2>O que você leva</h2>
<ul>
<li><strong>Um relatório da sua face:</strong> as proporções, os terços e o ponto de maior expressão do seu rosto, explicados de um jeito que você entende.</li>
<li><strong>Um plano de skincare personalizado:</strong> o que usar de manhã e à noite, sem excessos e sem produtos desnecessários.</li>
<li><strong>Um mapa para o futuro:</strong> o que preservar, o que pode ser suavizado e em que ordem, para que qualquer procedimento, se um dia você quiser, siga o seu rosto e não uma tendência.</li>
<li><strong>Clareza para decidir:</strong> você sai sabendo o que faz sentido para você, sem pressão e no seu tempo.</li>
</ul>

<h2>Onde fazer</h2>
<p><strong>Online</strong>, de qualquer cidade. <strong>Presencial</strong> no Rio de Janeiro, na Clínica Anima, Barra da Tijuca, e <a href="../dermatologista-sao-jose-dos-campos/" style="color:var(--acc);border-bottom:1px solid var(--acc)">em São José dos Campos a partir de fevereiro de 2027</a>.</p>

<h2>Como agendar</h2>
<ol>
<li><strong>Chame no WhatsApp</strong> e conte, em poucas palavras, o que você busca.</li>
<li><strong>Escolha o formato:</strong> online ou presencial, e os horários dos três encontros.</li>
<li><strong>Receba o formulário</strong> e as orientações para as fotos antes do primeiro encontro.</li>
</ol>
<p><a href="{WA_ANALISE}" target="_blank" rel="noopener" style="color:var(--acc);border-bottom:1px solid var(--acc)">Quero agendar o Método Essência® pelo WhatsApp</a></p>

<h2>O que dizem as pacientes</h2>
{DEPOIMENTOS}
<p style="font-size:15px"><a href="{MAPS_AVALIACOES}" target="_blank" rel="noopener" style="color:var(--acc);border-bottom:1px solid var(--acc)">Ver todas as avaliações no Google</a> · <a href="https://www.doctoralia.com.br/perfil/clarissa-caramez" target="_blank" rel="noopener" style="color:var(--acc);border-bottom:1px solid var(--acc)">Avaliações no Doctoralia</a></p>

<div class="destaque"><p><strong>Quer começar se observando?</strong> Leia o guia <a href="../leitura-facial/" style="color:var(--acc);border-bottom:1px solid var(--acc)">Leitura facial: as 10 dimensões do seu rosto</a>, com uma pergunta simples para cada dimensão, para fazer em frente ao espelho.</p></div>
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


# ---------------------------------------------------------------- Leitura facial (guia das 10 dimensões)
WA_GUIA = whats("Olá, Dra. Clarissa! Li o guia das 10 dimensões do rosto no site e gostaria de saber mais sobre o Método Essência.")

GUIA_DIMENSOES = [
    ("Proporções e harmonia",
     "Como as partes do rosto se relacionam entre si. Não existe proporção “certa”: existe o equilíbrio que é seu.",
     "Quando você se olha de frente, algum ponto parece “pesar” mais que os outros?"),
    ("Camadas profundas da face",
     "Osso, gordura, músculo e pele. Com o tempo, cada camada muda de um jeito, e é isso que muda o desenho do rosto.",
     "Comparando com uma foto de dez anos atrás, o que mudou primeiro: o contorno, as maçãs do rosto ou a pele?"),
    ("Formato do rosto",
     "Mais oval, mais quadrado, mais longo ou mais curto. O formato orienta o que valorizar e o que deixar como está.",
     "Que palavra descreve o contorno do seu rosto: suave, marcado, alongado ou arredondado?"),
    ("Olhos, nariz, boca e queixo",
     "Os traços que mais chamam a atenção na conversa e como eles conversam entre si.",
     "Qual traço as pessoas costumam elogiar em você? E qual você gostaria que aparecesse mais?"),
    ("Traços e comportamento",
     "As mensagens que o rosto passa sem querer: cansaço, tristeza ou braveza que não correspondem a como você se sente.",
     "Já perguntaram se você estava cansada ou chateada num dia em que estava bem?"),
    ("Perfil facial",
     "O rosto visto de lado: testa, nariz, lábios, queixo e a linha da mandíbula.",
     "Você evita fotos de perfil? Se sim, o que incomoda?"),
    ("Traços femininos e masculinos",
     "Todo rosto mistura características mais delicadas e mais marcantes. Entender essa mistura evita resultados que não combinam com você.",
     "Você se sente mais à vontade quando parece mais delicada ou mais marcante?"),
    ("Assimetrias",
     "Nenhum rosto é simétrico, e isso faz parte da beleza. Algumas assimetrias contam sua história; outras só chamam atenção.",
     "Você tem um “lado bom” nas fotos? O que muda do outro lado?"),
    ("O sorriso em movimento",
     "Como o rosto se transforma quando você sorri e fala. Um rosto bonito parado precisa continuar sendo você em movimento.",
     "Você gosta do seu sorriso em vídeo tanto quanto nas fotos?"),
    ("Como a face envelhece",
     "Cada rosto envelhece de um jeito, conforme a genética, o sol e os hábitos. Saber o seu padrão permite cuidar antes, e com menos.",
     "Nas mulheres da sua família, o que aparece primeiro com a idade?"),
]

GUIA_CORPO = f'''
<p>Antes de pensar em qualquer tratamento, vale fazer uma pergunta mais simples: <strong>o que o seu rosto comunica hoje?</strong> A leitura facial é o primeiro passo do <a href="../analise-facial/" style="color:var(--acc);border-bottom:1px solid var(--acc)">Método Essência®</a>, a consulta de análise facial da Dra. Clarissa Caramez. Neste guia, você conhece as 10 dimensões que ela observa e encontra uma pergunta para fazer a si mesma em frente ao espelho.</p>

<div class="destaque"><p><strong>Como usar este guia:</strong> escolha um lugar com luz natural, prenda o cabelo e olhe para o seu rosto sem maquiagem, de frente e de lado. Anote as respostas. Elas não são um diagnóstico: são um jeito de começar a se conhecer.</p></div>

{"".join(f'<h2>{i}. {nome}</h2><p>{gb.e(oque)}</p><p><em>Para você observar:</em> {gb.e(pergunta)}</p>' for i, (nome, oque, pergunta) in enumerate(GUIA_DIMENSOES, 1))}

<h2>E depois das respostas?</h2>
<p>As suas anotações mostram como você se vê. A leitura feita por uma dermatologista com título de especialista mostra o restante: a qualidade da pele, as camadas profundas, as proporções medidas e o seu padrão de envelhecimento. No Método Essência®, essa leitura vira um relatório e um plano de cuidado para <strong>rejuvenescer sem deixar de ser você</strong>.</p>
'''

GUIA_FAQ = [
    ("O que é leitura facial?",
     "É a observação organizada do rosto: proporções, formato, traços, expressões, assimetrias e a forma como a face envelhece. Feita por uma dermatologista, serve para planejar cuidados que respeitem a identidade de cada pessoa."),
    ("Leitura facial e análise facial são a mesma coisa?",
     "A leitura facial é a etapa de observação. A análise facial do Método Essência® vai além: soma a avaliação da pele, a medida das proporções e dos terços da face e termina com um relatório e um plano personalizado."),
    ("Dá para fazer a leitura facial sozinha?",
     "Dá para começar, com as perguntas deste guia. Mas a avaliação das camadas profundas, da qualidade da pele e do padrão de envelhecimento precisa do olhar de uma médica especialista."),
    ("Preciso fazer procedimentos depois?",
     "Não. Muitas pacientes saem apenas com o plano de skincare. Se um dia você decidir fazer algum procedimento, ele será indicado para preservar os seus traços."),
]

GUIA_LD = {
    "@context": "https://schema.org", "@type": "Article",
    "@id": SITE + "/leitura-facial/#guia",
    "headline": "Leitura facial: as 10 dimensões do seu rosto",
    "url": SITE + "/leitura-facial/", "inLanguage": "pt-BR",
    "image": SITE + "/img/clarissa-olhar.jpg",
    "author": MEDICA, "publisher": MEDICA, "about": {"@id": SITE + "/analise-facial/#metodo-essencia"},
    "datePublished": "2026-12-09",
}


# ---------------------------------------------------------------- Página de links (bio do Instagram)
def whats_ig(texto):
    return whats("Olá, Dra. Clarissa! Vim pelo Instagram. " + texto)




def pagina_links():
    links = [
        ("Método Essência® · análise facial", "Conheça o método e como funciona", "../analise-facial/", True),
        ("Agendar o Método Essência®", "Online ou presencial, pelo WhatsApp",
         whats_ig("Quero saber sobre o Método Essência (análise facial)."), True),
        ("Consulta no Rio de Janeiro", "Barra da Tijuca, pelo WhatsApp",
         whats_ig("Gostaria de agendar uma consulta no Rio de Janeiro (Barra da Tijuca)."), False),
        ("São José dos Campos: lista de espera", "Atendimento a partir de fevereiro de 2027",
         whats_ig("Gostaria de entrar na lista de espera de São José dos Campos."), False),
        ("Guia: as 10 dimensões do seu rosto", "Leitura facial para fazer em frente ao espelho", "../leitura-facial/", False),
        ("Avaliações das pacientes", "No Google", MAPS_AVALIACOES, False),
        ("Blog", "Pele, cabelos e envelhecer bem", "../blog/", False),
    ]
    botoes = "".join(
        f'<a class="lk{" lk-pri" if pri else ""}" href="{href}"'
        + (' target="_blank" rel="noopener"' if href.startswith("http") else "")
        + f'><b>{gb.e(t)}</b><small>{gb.e(s)}</small></a>'
        for t, s, href, pri in links)
    url = f"{SITE}/links/"
    estilo = ('<style>.links{max-width:520px;margin:0 auto;padding:48px 22px 64px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}'
              '.links img.foto{width:112px;height:112px;border-radius:50%;object-fit:cover;object-position:center 20%;border:3px solid var(--bg2)}'
              '.links h1{font-size:34px}.links .lema{color:var(--soft);font-size:15px;margin-bottom:10px}'
              '.lk{width:100%;display:flex;flex-direction:column;gap:2px;padding:16px 22px;border:1px solid var(--ink);border-radius:999px;transition:transform .25s,box-shadow .25s}'
              '.lk:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(78,58,49,.14);color:var(--ink)}'
              '.lk b{font-weight:500;font-size:16px}.lk small{font-size:12.5px;color:var(--soft)}'
              '.lk-pri{background:var(--ink);color:var(--bg)!important}.lk-pri small{color:#E8D4C6}.lk-pri:hover{color:var(--bg)!important}'
              '.links .rod{font-size:12.5px;color:var(--soft);margin-top:14px}</style>')
    h = gb.head("Dra. Clarissa Caramez | Links", "Método Essência®, agendamento no Rio de Janeiro, lista de espera de São José dos Campos, guia de leitura facial e blog da Dra. Clarissa Caramez, dermatologista (RQE 21480).",
                url, "clarissa-retrato.jpg", [breadcrumb("Links", url)], "../", "website")
    h = h.replace('content="index, follow, max-image-preview:large, max-snippet:-1"', 'content="noindex, follow"')
    h = h.replace("</head>", estilo + "</head>")
    return h + f'''
<main class="links">
<img class="foto" src="../img/clarissa-retrato.jpg" alt="Dra. Clarissa Caramez" width="112" height="112">
<h1>Dra. Clarissa Caramez</h1>
<p class="lema">Dermatologista · RQE 21480<br>Membro Titular da SBD<br>Beleza, identidade e naturalidade</p>
{botoes}
<p class="rod"><a href="../">draclarissacaramez.com</a> · CRM-RJ 5281757-0</p>
</main>
</body></html>
'''


# ---------------------------------------------------------------- Rio de Janeiro (Barra da Tijuca)
WA_BARRA = whats("Olá, Dra. Clarissa! Vim pela página da Barra da Tijuca e gostaria de agendar uma consulta no Rio de Janeiro.")
WA_RIO = whats("Olá, Dra. Clarissa! Vim pela página do Rio de Janeiro e gostaria de agendar uma consulta.")
MAPA = ('<iframe title="Mapa: Clínica Anima, Av. das Américas 2480, Bloco 3, Barra da Tijuca" '
        'src="https://www.google.com/maps?q=Av.+das+Am%C3%A9ricas,+2480,+Bloco+3,+Barra+da+Tijuca,+Rio+de+Janeiro&amp;output=embed" '
        'loading="lazy" referrerpolicy="no-referrer-when-downgrade" style="width:100%;height:300px;border:0;border-radius:22px;margin:8px 0 20px"></iframe>')
MAPS_LINK = "https://www.google.com/maps/place/?q=place_id:ChIJAaA36D_amwARS6eO77fLBK0"
LK = 'style="color:var(--acc);border-bottom:1px solid var(--acc)"'

ENDERECO_LD = {"@type": "Place", "name": "Clínica Anima Saúde Integrada — LEAD Américas",
               "address": {"@type": "PostalAddress", "streetAddress": "Av. das Américas, 2480, Bloco 3, sala 244",
                           "addressLocality": "Rio de Janeiro", "addressRegion": "RJ", "postalCode": "22640-101",
                           "addressCountry": "BR"},
               "geo": {"@type": "GeoCoordinates", "latitude": -22.9981232, "longitude": -43.3372362},
               "hasMap": MAPS_LINK}

BARRA_FAQ = [
    ("Onde fica o consultório da Dra. Clarissa na Barra da Tijuca?",
     "Na Clínica Anima Saúde Integrada, no LEAD Américas: Av. das Américas, 2480, Bloco 3, sala 244, Barra da Tijuca, Rio de Janeiro, CEP 22640-101."),
    ("Qual o horário de atendimento?",
     "De segunda a sexta, das 9h às 18h, com hora marcada. O agendamento é feito pelo WhatsApp (21) 97143-1271."),
    ("Preciso de encaminhamento para marcar?",
     "Não. Você pode agendar diretamente pelo WhatsApp, seja para tratar um problema de pele, fazer o check-up das pintas ou um cuidado estético."),
    ("A Dra. Clarissa atende crianças e idosos?",
     "Sim. Ela atende todas as idades, de crianças a idosos, incluindo gestantes e mulheres na menopausa."),
    ("Dá para fazer a análise facial na Barra?",
     "Sim. O Método Essência® pode ser feito presencialmente no consultório da Barra da Tijuca ou online."),
    ("A Dra. Clarissa tem título de especialista?",
     "Sim. Ela tem título de especialista em Dermatologia (RQE 21480) e é Membro Titular da Sociedade Brasileira de Dermatologia. Você pode conferir na busca de médicos do CFM (portal.cfm.org.br)."),
]

BARRA_CORPO = f'''
<p>A Dra. Clarissa Caramez atende na <strong>Barra da Tijuca</strong>, na <strong>Clínica Anima Saúde Integrada</strong>, dentro do LEAD Américas. É médica dermatologista com <strong>título de especialista (RQE 21480)</strong>, Membro Titular da Sociedade Brasileira de Dermatologia, e há mais de 15 anos cuida da pele de pacientes e famílias inteiras no Rio.</p>

<div class="destaque">
<p><strong>Endereço:</strong> Av. das Américas, 2480, Bloco 3, sala 244 (LEAD Américas), Barra da Tijuca, Rio de Janeiro, RJ, 22640-101</p>
<p style="margin-top:10px"><strong>Horário:</strong> segunda a sexta, das 9h às 18h, com hora marcada</p>
<p style="margin-top:10px"><strong>Agendamento:</strong> <a href="{WA_BARRA}" target="_blank" rel="noopener" {LK}>WhatsApp (21) 97143-1271</a></p>
</div>
{MAPA}
<p><a href="{MAPS_LINK}" target="_blank" rel="noopener" {LK}>Abrir no Google Maps</a></p>

<h2>O que você encontra no consultório</h2>
<ul>
<li><strong>Doenças da pele:</strong> acne, rosácea, dermatites, psoríase, vitiligo, melasma, micoses, urticária e verrugas.</li>
<li><strong>Check-up da pele e das pintas:</strong> exame completo com dermatoscopia e acompanhamento de pintas, essencial para quem vive perto da praia.</li>
<li><strong>Pequenas cirurgias:</strong> biópsias e retirada de pintas, cistos e lesões no próprio consultório.</li>
<li><strong>Cabelos e unhas:</strong> queda de cabelo, alopecias, couro cabeludo e unhas.</li>
<li><strong>Estética com naturalidade:</strong> toxina botulínica, preenchimento com ácido hialurônico, skinboosters, bioestimuladores de colágeno, ultrassom microfocado e tratamento de manchas e cicatrizes.</li>
<li><strong>Análise facial:</strong> o <a href="../analise-facial/" {LK}>Método Essência®</a>, leitura facial em 10 dimensões para rejuvenescer sem deixar de ser você.</li>
</ul>

<h2>Pele de quem vive na Barra</h2>
<p>Sol forte o ano inteiro, praia, piscina, calor e umidade deixam marcas na pele: manchas e melasma que escurecem no verão, acne e oleosidade, micoses, envelhecimento precoce e, com o tempo, maior risco de câncer de pele. Por isso a consulta inclui sempre um olhar para a prevenção, e não só para a queixa do dia.</p>
<ul>
<li><a href="../blog/protetor-solar-na-praia-litoral-norte-e-barra-sem-manchas.html" style="color:var(--acc)">Protetor solar na praia: como curtir a Barra sem manchas</a></li>
<li><a href="../blog/melasma-tem-cura-o-que-ajuda-a-controlar-as-manchas-no-verao.html" style="color:var(--acc)">Melasma tem cura? O que ajuda a controlar as manchas no verão</a></li>
<li><a href="../blog/pintas-quando-se-preocupar-regra-abcde-dezembro-laranja.html" style="color:var(--acc)">Pintas: quando se preocupar? A regra do ABCDE</a></li>
</ul>

<h2>Como é a consulta</h2>
<p>Consulta sem pressa, com tempo para ouvir sua história. O exame vai do couro cabeludo aos pés, inclusive as pintas que você nem lembrou de mostrar. Cada indicação é explicada com calma, e você decide no seu tempo, sem pressão por procedimentos.</p>
<p>Também atende pacientes de toda a <a href="../dermatologista-rio-de-janeiro/" {LK}>cidade do Rio de Janeiro</a>, especialmente da Zona Oeste.</p>
'''

BARRA_LD = {
    "@context": "https://schema.org", "@type": "WebPage",
    "@id": SITE + "/dermatologista-barra-da-tijuca/#pagina",
    "url": SITE + "/dermatologista-barra-da-tijuca/",
    "name": "Dermatologista na Barra da Tijuca — Dra. Clarissa Caramez",
    "inLanguage": "pt-BR", "isPartOf": {"@id": SITE + "/#site"},
    "about": MEDICA, "mainEntity": MEDICA, "contentLocation": ENDERECO_LD,
}

RIO_FAQ = [
    ("Em que bairro a Dra. Clarissa atende no Rio de Janeiro?",
     "Na Barra da Tijuca, na Clínica Anima Saúde Integrada (LEAD Américas, Av. das Américas, 2480, Bloco 3, sala 244)."),
    ("Ela atende moradores do Recreio, Jacarepaguá e outros bairros?",
     "Sim. O consultório fica na Av. das Américas e recebe pacientes de toda a cidade, especialmente da Zona Oeste: Barra, Recreio, Jacarepaguá, Itanhangá, Vargens e região."),
    ("Por que escolher uma dermatologista com RQE?",
     "O RQE mostra que o médico tem título de especialista em Dermatologia registrado no Conselho de Medicina. A Dra. Clarissa tem RQE 21480 e é Membro Titular da SBD. Dá para conferir na busca de médicos do CFM."),
    ("Ela trata doenças de pele ou só faz estética?",
     "As duas coisas. A Dra. Clarissa é dermatologista completa: trata doenças da pele, cabelos e unhas, faz prevenção do câncer de pele e pequenas cirurgias, e também cuida da estética com naturalidade."),
    ("Posso me consultar online?",
     "A análise facial do Método Essência® pode ser feita online. Algumas avaliações, como o exame das pintas, precisam ser presenciais. A equipe orienta pelo WhatsApp."),
    ("Como agendar?",
     "Pelo WhatsApp (21) 97143-1271. A equipe confirma o melhor dia e horário, de segunda a sexta, das 9h às 18h."),
]

RIO_CORPO = f'''
<p>Morar no Rio é conviver com sol intenso o ano inteiro, calor, umidade e praia. A pele sente: manchas que voltam todo verão, acne e oleosidade, micoses, queda de cabelo, envelhecimento antes da hora e mais risco de câncer de pele. A <strong>Dra. Clarissa Caramez</strong>, dermatologista com <strong>título de especialista (RQE 21480)</strong> e Membro Titular da SBD, cuida de tudo isso com o mesmo rigor, do diagnóstico à estética.</p>

<div class="destaque"><p><strong>Onde:</strong> <a href="../dermatologista-barra-da-tijuca/" {LK}>consultório na Barra da Tijuca</a>, na Clínica Anima Saúde Integrada (LEAD Américas, Av. das Américas, 2480). Segunda a sexta, das 9h às 18h. Agendamento pelo <a href="{WA_RIO}" target="_blank" rel="noopener" {LK}>WhatsApp (21) 97143-1271</a>.</p></div>

<h2>Uma dermatologista para a pele inteira</h2>
<p>Em vez de procurar um médico para cada queixa, você tem um só olhar para a pele, os cabelos e as unhas, em todas as idades:</p>
<ul>
<li><strong>Tratamento de doenças da pele:</strong> acne, rosácea, dermatite atópica e seborreica, psoríase, vitiligo, melasma, micoses, urticária e herpes.</li>
<li><strong>Prevenção do câncer de pele:</strong> check-up completo, dermatoscopia e acompanhamento de pintas.</li>
<li><strong>Cirurgia dermatológica:</strong> biópsias e retirada de pintas, cistos e lesões.</li>
<li><strong>Tricologia e unhas:</strong> queda de cabelo, alopecia androgenética e areata, unhas frágeis e micoses.</li>
<li><strong>Envelhecer bem:</strong> toxina botulínica, preenchimento, skinboosters, bioestimuladores e tratamento de manchas, sempre sem exageros.</li>
</ul>

<h2>Estética com identidade</h2>
<p>A Dra. Clarissa não acredita em rostos iguais. Antes de qualquer procedimento, ela busca entender o que o seu rosto comunica. Para quem quer ir além, o <a href="../analise-facial/" {LK}>Método Essência®</a> une a dermatologia à leitura facial em 10 dimensões e termina com um plano personalizado para rejuvenescer preservando quem você é.</p>

<h2>Como verificar se o dermatologista é especialista</h2>
<p>No Rio há muitas clínicas de estética, e nem todo profissional que trata a pele é dermatologista com título. Antes de marcar, procure o nome do médico na busca do Conselho Federal de Medicina: o especialista aparece com RQE em Dermatologia. É uma checagem de um minuto que faz diferença na sua segurança.</p>

<h2>Leituras para a pele carioca</h2>
<ul>
<li><a href="../blog/protetor-solar-na-praia-litoral-norte-e-barra-sem-manchas.html" style="color:var(--acc)">Protetor solar na praia: como curtir a Barra sem manchas</a></li>
<li><a href="../blog/acne-adulta-em-mulheres-por-que-aparece-depois-dos-25.html" style="color:var(--acc)">Acne adulta em mulheres: por que aparece depois dos 25</a></li>
<li><a href="../blog/queda-de-cabelo-feminina-quando-e-normal-e-quando-procurar-dermatologista.html" style="color:var(--acc)">Queda de cabelo feminina: quando é normal e quando procurar a dermatologista</a></li>
<li><a href="../blog/pele-na-menopausa-o-que-muda-e-como-cuidar.html" style="color:var(--acc)">Pele na menopausa: o que muda e como cuidar</a></li>
</ul>
'''

RIO_LD = {
    "@context": "https://schema.org", "@type": "WebPage",
    "@id": SITE + "/dermatologista-rio-de-janeiro/#pagina",
    "url": SITE + "/dermatologista-rio-de-janeiro/",
    "name": "Dermatologista no Rio de Janeiro — Dra. Clarissa Caramez",
    "inLanguage": "pt-BR", "isPartOf": {"@id": SITE + "/#site"},
    "about": MEDICA, "mainEntity": MEDICA, "contentLocation": ENDERECO_LD,
    "spatialCoverage": [{"@type": "City", "name": "Rio de Janeiro"}],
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
        "dermatologista-barra-da-tijuca": pagina(
            "dermatologista-barra-da-tijuca",
            "Dermatologista na Barra da Tijuca | Dra. Clarissa Caramez (RQE 21480)",
            "Dermatologista com título de especialista (RQE 21480) na Barra da Tijuca: Clínica Anima, LEAD Américas, Av. das Américas 2480. Doenças da pele, pintas, cabelos, estética e análise facial.",
            "Dermatologista na Barra da Tijuca",
            "Rio de Janeiro · Barra da Tijuca",
            "Consultório na Clínica Anima, no LEAD Américas. Dermatologia completa, da saúde da pele à estética com naturalidade, com uma especialista Membro Titular da SBD.",
            "clarissa-mesa.jpg", "Dra. Clarissa recebendo pacientes no consultório",
            BARRA_CORPO, BARRA_FAQ, BARRA_LD, WA_BARRA,
            "Agende sua consulta na Barra da Tijuca", "Agendar pelo WhatsApp",
            "Dermatologista na Barra da Tijuca"),
        "dermatologista-rio-de-janeiro": pagina(
            "dermatologista-rio-de-janeiro",
            "Dermatologista no Rio de Janeiro | Dra. Clarissa Caramez — Especialista SBD",
            "Dra. Clarissa Caramez, dermatologista especialista (RQE 21480) e Membro Titular da SBD no Rio de Janeiro. Acne, melasma, pintas, queda de cabelo e estética natural. Consultório na Barra da Tijuca.",
            "Dermatologista no Rio de Janeiro",
            "Rio de Janeiro · Zona Oeste",
            "Sol, calor e praia o ano inteiro pedem uma dermatologista atenta. Cuidado completo da pele, dos cabelos e das unhas, com título de especialista e sem exageros.",
            "clarissa-sorriso-mesa.jpg", "Dra. Clarissa Caramez sorrindo à mesa do consultório",
            RIO_CORPO, RIO_FAQ, RIO_LD, WA_RIO,
            "Sua pele merece o olhar de uma especialista", "Agendar pelo WhatsApp",
            "Dermatologista no Rio de Janeiro"),
        "leitura-facial": pagina(
            "leitura-facial",
            "Leitura Facial: as 10 Dimensões do Seu Rosto | Dra. Clarissa Caramez",
            "Guia de leitura facial da dermatologista Dra. Clarissa Caramez (RQE 21480): as 10 dimensões do rosto, com uma pergunta para você se observar em frente ao espelho.",
            "Leitura facial: as 10 dimensões do seu rosto",
            "Guia gratuito · Método Essência®",
            "O que o seu rosto comunica hoje? Conheça as 10 dimensões que a dermatologista observa e faça a sua primeira leitura em frente ao espelho.",
            "clarissa-olhar.jpg", "Dra. Clarissa Caramez observando com atenção",
            GUIA_CORPO, GUIA_FAQ, GUIA_LD, WA_GUIA,
            "Quer a leitura completa do seu rosto?", "Conhecer o Método Essência®",
            "Leitura facial: as 10 dimensões"),
        "links": pagina_links(),
    }
    for slug, conteudo in paginas.items():
        os.makedirs(os.path.join(raiz, slug), exist_ok=True)
        open(os.path.join(raiz, slug, "index.html"), "w", encoding="utf-8").write(conteudo)
    print(f"{len(paginas)} páginas geradas em {raiz}/")


if __name__ == "__main__":
    main()
