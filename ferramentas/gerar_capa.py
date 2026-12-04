#!/usr/bin/env python3
"""Gera a capa de um post do blog (1464x823 JPG) na identidade do site.

PLANO B: as capas oficiais são FOTOS sem texto (ferramentas/capa_foto.py).
Use este script só se não for possível baixar foto, e sempre com --sem-texto.

Uso: python3 ferramentas/gerar_capa.py "<titulo>" "<categoria>" site/img/blog-<slug>.jpg --sem-texto

Não depende de internet: usa as fontes de ferramentas/fontes-capa/.
A cor, o desenho e a composição variam com a categoria e o título,
então cada post ganha uma capa própria.
"""
import sys, os, math, hashlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1464, 823
AQUI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(AQUI, "fontes-capa")

PALETAS = {  # fundo claro, fundo quente, acento, texto
    "manchas":        ("#F6E9DF", "#E9C9B4", "#A9674E", "#4E3A31"),
    "cabelos":        ("#F4E7DC", "#DDBBA0", "#8C5B47", "#4E3A31"),
    "estética":       ("#F8EDE6", "#E8C3B5", "#B0705F", "#4E3A31"),
    "acne":           ("#F5ECE4", "#E6CDBB", "#9E6A55", "#4E3A31"),
    "pele da mulher": ("#F8EAE4", "#EAC0B2", "#A85F57", "#4E3A31"),
    "prevenção":      ("#F7EEDF", "#EBCFA6", "#B07A3E", "#4E3A31"),
    "envelhecer bem": ("#F3E8DF", "#D9B9A3", "#7E5546", "#4E3A31"),
    "saúde da pele":  ("#F5EBE3", "#E3C6B3", "#9A6650", "#4E3A31"),
    "cuidados diários":("#F7EFE7", "#E5D0BF", "#94705B", "#4E3A31"),
    "unhas":          ("#F7ECE6", "#E7C7BC", "#A5675F", "#4E3A31"),
    "câncer de pele": ("#F8ECE0", "#EDC9A4", "#B86A3C", "#4E3A31"),
    "análise facial": ("#F4EAE2", "#DCC1AE", "#8A5E4B", "#4E3A31"),
    "doenças da pele":("#F4EAE3", "#DFC2B2", "#8F5F52", "#4E3A31"),
}
PADRAO = ("#F5EBE3", "#E3C6B3", "#9A6650", "#4E3A31")

MOTIVOS = {"prevenção": "sol", "câncer de pele": "sol", "manchas": "pontos", "cabelos": "fios",
           "cuidados diários": "gota", "acne": "pontos", "estética": "arcos", "envelhecer bem": "arcos",
           "pele da mulher": "folha", "unhas": "folha", "análise facial": "rosto",
           "saúde da pele": "gota", "doenças da pele": "folha"}

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def fonte(nome, tam, peso=None):
    f = ImageFont.truetype(os.path.join(F, nome), tam)
    if peso:
        try: f.set_variation_by_axes([peso])
        except Exception: pass
    return f

def quebra(txt, f, larg, d):
    linhas, atual = [], ""
    for p in txt.split():
        t = (atual + " " + p).strip()
        if d.textlength(t, font=f) <= larg: atual = t
        else: linhas.append(atual); atual = p
    if atual: linhas.append(atual)
    return linhas

def motivo(d, tipo, cx, cy, r, cor, rnd, S=1):
    w = 3 * S
    if tipo == "sol":
        d.ellipse([cx-r*.42, cy-r*.42, cx+r*.42, cy+r*.42], outline=cor, width=w)
        for i in range(16):
            a = i * math.pi / 8
            d.line([cx+math.cos(a)*r*.55, cy+math.sin(a)*r*.55, cx+math.cos(a)*r*.8, cy+math.sin(a)*r*.8], fill=cor, width=w)
    elif tipo == "gota":
        pts = []
        for i in range(181):
            t = i / 180 * 2 * math.pi
            x = math.sin(t) * (1 - math.cos(t)) * .5
            y = -math.cos(t)
            pts.append((cx + x*r*.75, cy - y*r*.8))
        d.line(pts + [pts[0]], fill=cor, width=w)
        d.arc([cx-r*.18, cy+r*.05, cx+r*.18, cy+r*.45], 120, 200, fill=cor, width=w)
    elif tipo == "folha":
        d.arc([cx-r*.9, cy-r*.9, cx+r*.3, cy+r*.9], -60, 60, fill=cor, width=w)
        d.arc([cx-r*.3, cy-r*.9, cx+r*.9, cy+r*.9], 120, 240, fill=cor, width=w)
        d.line([cx, cy-r*.78, cx, cy+r*.95], fill=cor, width=w)
        for k in range(1, 5):
            y = cy - r*.6 + k*r*.28
            d.line([cx, y, cx-r*.22, y-r*.18], fill=cor, width=2*S); d.line([cx, y, cx+r*.22, y-r*.18], fill=cor, width=2*S)
    elif tipo == "fios":
        for k in range(7):
            off = (k-3) * r*.16
            pts = [(cx+off+math.sin(i/12+k*.6)*r*.12, cy-r+i*(2*r/48)) for i in range(49)]
            d.line(pts, fill=cor, width=2*S)
    elif tipo == "pontos":
        d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=cor, width=w)
        for _ in range(14):
            a, rr = rnd.random()*2*math.pi, rnd.random()**.6*r*.75
            s = rnd.randint(5, 16) * S
            x, y = cx+math.cos(a)*rr, cy+math.sin(a)*rr
            d.ellipse([x-s, y-s, x+s, y+s], fill=cor)
    elif tipo == "rosto":
        d.ellipse([cx-r*.62, cy-r*.88, cx+r*.62, cy+r*.88], outline=cor, width=w)
        for f in (-.3, .3):
            d.line([cx-r*.62, cy+f*r*.88*1.0, cx+r*.62, cy+f*r*.88*1.0], fill=cor, width=S)
        d.line([cx, cy-r*.88, cx, cy+r*.88], fill=cor, width=S)
    else:  # arcos
        for k in range(5):
            rr = r*(.35+k*.16)
            d.arc([cx-rr, cy-rr, cx+rr, cy+rr], 200+k*6, 340-k*6, fill=cor, width=w if k % 2 == 0 else 2*S)

def main():
    sem_texto = "--sem-texto" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--sem-texto"]
    if len(args) < 3:
        sys.exit(__doc__)
    titulo, categoria, saida = args[0], args[1], args[2]
    cat = categoria.strip().lower()
    claro, quente, acento, texto = (hexrgb(c) for c in PALETAS.get(cat, PADRAO))
    rnd = random.Random(int(hashlib.md5(titulo.encode()).hexdigest()[:8], 16))

    # Fundo: degradê diagonal quente
    img = Image.new("RGB", (W, H), claro)
    px = img.load()
    ang = rnd.uniform(.2, .6)
    for y in range(H):
        for x in range(0, W):
            t = min(1, max(0, (x/W*(1-ang) + y/H*ang) * 1.05 - .1))
            px[x, y] = mix(claro, quente, t**1.4)
    # Formas orgânicas desfocadas (luz)
    luz = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(luz)
    for _ in range(5):
        r = rnd.randint(160, 380); x = rnd.randint(int(W*.45), W); y = rnd.randint(-100, H+100)
        c = mix(quente, (255, 250, 245), rnd.uniform(.2, .8))
        dl.ellipse([x-r, y-r, x+r, y+r], fill=c + (rnd.randint(70, 140),))
    luz = luz.filter(ImageFilter.GaussianBlur(70))
    img = Image.alpha_composite(img.convert("RGBA"), luz)

    # Desenho do tema, à direita
    S = 3  # desenha em escala maior e reduz, para traços suaves
    des = Image.new("RGBA", (W*S, H*S), (0, 0, 0, 0)); dd = ImageDraw.Draw(des)
    cx, cy, r = int(W*(.5 if sem_texto else .79))*S, int(H*.5)*S, 230*S
    dd.ellipse([cx-r-40*S, cy-r-40*S, cx+r+40*S, cy+r+40*S], fill=mix(claro, (255, 255, 255), .35) + (150,))
    motivo(dd, MOTIVOS.get(cat, "arcos"), cx, cy, r, acento + (235,), rnd, S)
    img = Image.alpha_composite(img, des.resize((W, H), Image.LANCZOS))

    if sem_texto:  # plano B: só o desenho, sem nenhuma letra
        os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
        img.convert("RGB").save(saida, "JPEG", quality=86, optimize=True, progressive=True)
        print(saida); return

    d = ImageDraw.Draw(img)
    x0, larg = 96, int(W*.52)
    fcat = fonte("Jost[wght].ttf", 22, 450)
    rotulo = categoria.upper()
    xx = x0
    for ch in rotulo:  # espaçamento entre letras
        d.text((xx, 150), ch, font=fcat, fill=acento); xx += d.textlength(ch, font=fcat) + 5
    d.line([x0, 196, x0+70, 196], fill=acento, width=2)

    tam = 76
    while True:
        ft = fonte("CormorantGaramond[wght].ttf", tam, 500)
        linhas = quebra(titulo, ft, larg, d)
        alt = len(linhas) * tam * 1.12
        if alt <= 430 or tam <= 46: break
        tam -= 4
    y = 228
    for ln in linhas:
        d.text((x0, y), ln, font=ft, fill=texto); y += tam * 1.12

    fass = fonte("CormorantGaramond-Italic[wght].ttf", 30, 450)
    d.text((x0, H-120), "Dra. Clarissa Caramez", font=fass, fill=texto)
    fsub = fonte("Jost[wght].ttf", 17, 400)
    sub = "DERMATOLOGISTA · RQE 21480"; xx = x0
    for ch in sub:
        d.text((xx, H-78), ch, font=fsub, fill=acento); xx += d.textlength(ch, font=fsub) + 3

    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    img.convert("RGB").save(saida, "JPEG", quality=86, optimize=True, progressive=True)
    print(saida)

if __name__ == "__main__":
    main()
