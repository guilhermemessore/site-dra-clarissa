#!/usr/bin/env python3
"""Prepara a FOTO de capa de um post do blog (1464x823 JPG, sem texto).

Uso:
  python3 ferramentas/capa_foto.py <url-ou-arquivo-da-foto> site/img/blog-<slug>.jpg [foco_vertical]

- Aceita uma URL (ex.: images.unsplash.com, images.pexels.com) ou um arquivo local.
- Recorta no formato 16:9 (1464x823) centralizado; foco_vertical de 0 (topo) a 1 (base),
  padrão 0.4 (ligeiramente acima do centro, bom para rostos).
- Aplica um leve ajuste quente para combinar com a paleta nude do site. Nunca escreve texto.
"""
import sys, io, os, urllib.request
from PIL import Image, ImageEnhance, ImageOps

W, H = 1464, 823

def abrir(origem):
    if origem.startswith("http"):
        req = urllib.request.Request(origem, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return Image.open(io.BytesIO(r.read()))
    return Image.open(origem)

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    origem, destino = sys.argv[1], sys.argv[2]
    foco = float(sys.argv[3]) if len(sys.argv) > 3 else 0.4
    im = ImageOps.exif_transpose(abrir(origem)).convert("RGB")
    w, h = im.size
    if w < 1000:
        print(f"AVISO: foto pequena ({w}x{h}); prefira uma com pelo menos 1464 px de largura.")
    alvo = W / H
    if w / h > alvo:  # larga demais: corta laterais
        nw = int(h * alvo); x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:             # alta demais: corta em cima/embaixo conforme o foco
        nh = int(w / alvo); y = int((h - nh) * foco)
        im = im.crop((0, y, w, y + nh))
    im = im.resize((W, H), Image.LANCZOS)
    # toque quente e suave, discreto
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.02 + 2)))
    b = b.point(lambda v: int(v * 0.97))
    im = Image.merge("RGB", (r, g, b))
    im = ImageEnhance.Contrast(im).enhance(0.97)
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    im.save(destino, "JPEG", quality=86, optimize=True, progressive=True)
    print(destino)

if __name__ == "__main__":
    main()
