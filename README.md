# Site Dra. Clarissa Caramez

- `site/` — arquivos publicados em https://www.draclarissacaramez.com (pasta `public_html` da HostGator).
- `ferramentas/` — gerador do blog (`gerar_blog.py`), posts (`posts.json`) e pauta de temas (`pauta.md`).

Gerar o blog: `python3 ferramentas/gerar_blog.py ferramentas/posts.json site`
Gerar as páginas fixas (SJC, Barra, Rio e Análise Facial): `python3 ferramentas/gerar_paginas.py site`

A HostGator busca a pasta `site/` deste repositório de hora em hora (rotina no cPanel).
